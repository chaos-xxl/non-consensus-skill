#!/usr/bin/env python3
"""Verify a source checkout. Optionally package the two self-contained skills."""

import argparse
import difflib
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

from bench import HERE, SUITES, load, require, suite

ROOT = HERE.parent
NAMES = ("non-consensus", "non-consensus-en")
RUNTIME = ROOT / "skills"


def text(path):
    return path.read_text(encoding="utf-8")


def manifests():
    folder = ROOT / ".claude-plugin"
    plugin = load(folder / "plugin.json")
    market = load(folder / "marketplace.json")
    version = re.search(r"^## (\d+\.\d+\.\d+) ", text(ROOT / "CHANGELOG.md"), re.M)
    require(version and version[1] == plugin["version"], "Changelog and plugin versions differ")
    require(plugin["name"] == NAMES[0] and market["name"] == "chaos-skills", "Plugin name changed")
    require(sorted(p["name"] for p in market["plugins"]) == list(NAMES), "Check language entries")
    for p in market["plugins"]:
        require(p["version"] == version[1], f"Stale version for {p['name']}")
        require(p["source"] == "./skills/" + p["name"] and p["skills"] == ["./"]
                and p["strict"] is False, "Marketplace must install only the selected directory")
        require(not (ROOT / p["source"] / ".claude-plugin/plugin.json").exists(),
                "Embedded plugin manifest would conflict with its entry")
    icon = (folder / "icon.png").read_bytes()
    w, h = struct.unpack(">II", icon[16:24])
    require(icon.startswith(b"\x89PNG\r\n\x1a\n") and 512 <= w == h <= 2048
            and len(icon) < 2_000_000, "Check square plugin icon")
    return version[1]


def links():
    pattern = r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"'
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        for match in re.finditer(pattern, text(md)):
            url = urlsplit(match[1] or match[2])
            if url.scheme or not url.path:
                continue
            target = (md.parent / unquote(url.path)).resolve()
            base = ROOT
            if RUNTIME in md.parents:
                base = RUNTIME / md.relative_to(RUNTIME).parts[0]
            require(base in target.parents and target.exists(),
                    f"Broken or nonportable link in {md.relative_to(ROOT)}: {url.path}")
    for suffix in ("", "-en"):
        for stem in ("hero", "lifecycle"):
            svg = ET.parse(ROOT / "assets" / f"{stem}{suffix}.svg").getroot()
            require(svg.get("viewBox") and svg.find("{*}title") is not None
                    and svg.find("{*}desc") is not None, f"Missing SVG label for {stem}")


def questions():
    all_rows = {}
    for name in SUITES:
        rows = suite(name)
        require(rows and not (rows.keys() & all_rows.keys()), f"Empty suite or duplicate IDs in {name}")
        for label, row in rows.items():
            require(row["question"].strip() and row["criteria"] and all(c.strip() for c in row["criteria"]),
                    f"Incomplete test {label}")
        all_rows.update(rows)
    triggers = load(HERE / "triggers.json")
    require({row["expect"] for row in triggers} == {None, *NAMES}, "Trigger labels missing")
    require(len({row["prompt"] for row in triggers}) == len(triggers), "Duplicate trigger prompt")
    print(f"Checked {len(all_rows)} behavior prompts and {len(triggers)} selection prompts")
    return all_rows


def check_skill(name, rows):
    root = RUNTIME / name
    entry = text(root / "SKILL.md")
    parts = entry.split("---\n", 2)
    require(len(parts) == 3 and not parts[0], f"Front matter missing in {name}")
    meta = yaml.safe_load(parts[1])
    require(meta["name"] == name and set(meta) == {"name", "description"}, f"Check metadata in {name}")
    desc = meta["description"]
    require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024
            and "<" not in desc and ">" not in desc, f"Invalid description in {name}")
    require((root / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), "License mismatch")
    paths = set()
    for f in root.rglob("*"):
        require(not f.is_symlink(), f"Nonportable link in {name}: {f.name}")
        if f.is_file() and f.name != ".DS_Store":
            rel = f.relative_to(root).as_posix()
            require(re.fullmatch(r"(?:references|lenses)/[a-z-]+\.md|SKILL\.md|LICENSE", rel),
                    f"Unexpected release file {rel}")
            if "/" in rel:
                require(f"({rel})" in entry, f"Unreachable {rel}")
            paths.add(rel)
    refs = root / "references"
    require(text(refs / "output-protocols.md").count("- [ ] ") == 16, f"Review list changed in {name}")
    examples = re.findall(r"^> (.+)$", text(refs / "examples.md"), flags=re.M)
    require(len(examples) >= 5, f"Examples missing in {name}")
    for example in examples:
        for label, case in rows.items():
            similarity = difflib.SequenceMatcher(None, example, case["question"], autojunk=False).ratio()
            require(similarity < 0.75, f"Possible example overlap with {label} in {name}. Review both.")
    print(f"{name}: {len(paths)} files, {len(entry)} entry characters, {len(examples)} examples")
    return sorted(paths)


def package(output, version, paths):
    output.mkdir(parents=True, exist_ok=False)
    for name in NAMES:
        target = output / f"{name}-{version}.zip"
        with zipfile.ZipFile(target, "x") as archive:
            for rel in paths:
                info = zipfile.ZipInfo(f"{name}/{rel}")
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, (RUNTIME / name / rel).read_bytes(),
                                 compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        with zipfile.ZipFile(target) as archive:
            require(archive.testzip() is None and len(archive.namelist()) == len(paths), "ZIP failed")
        print(f"Created {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, metavar="NEW_DIR")
    args = parser.parse_args()
    try:
        version = manifests()
        links()
        rows = questions()
        primary, translated = [check_skill(n, rows) for n in NAMES]
        require(primary == translated, "The two languages have different files")
        print(f"Offline checks passed for {version}")
        if args.package:
            package(args.package, version, primary)
    except (OSError, ValueError, TypeError, AttributeError, KeyError, ET.ParseError,
            yaml.YAMLError, struct.error, zipfile.BadZipFile) as exc:
        print(f"Check failed: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
