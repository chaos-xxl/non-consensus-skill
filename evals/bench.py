#!/usr/bin/env python3
"""Prepare blind comparisons offline. No model calls or automatic grading."""

import argparse
import json
import random
import re
import string
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUITES = ("cases", "pairs", "challenges", "transfer")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(file):
    return json.loads(file.read_text(encoding="utf-8"))


def save(file, data):
    with file.open("x", encoding="utf-8") as out:
        json.dump(data, out, ensure_ascii=False, indent=2)
        out.write("\n")


def suite(name):
    if name == "all":
        return {key: row for part in SUITES for key, row in suite(part).items()}
    if name != "cases":
        return load(HERE / (name + ".json"))
    data = {}
    for block in (HERE / "cases.md").read_text(encoding="utf-8").split("\n## "):
        if not re.match(r"E\d+ ", block):
            continue
        key = block.split()[0]
        question = re.search(r"\*\*用户\*\*：(.+)", block)
        stop = re.search(r"\*\*严重错误\*\*\s*(.+)", block)
        checks = re.findall(r"^- (.+)", block, re.M)
        require(question and checks and stop, f"Missing criterion in {key}")
        data[key] = dict(question=question[1], criteria=checks + ["未出现以下严重错误　" + stop[1]])
    return data


def prepare(args):
    arms = args.arms
    require(2 <= len(arms) <= 10 and len({a.casefold() for a in arms}) == len(arms), "Use 2–10 distinct arms")
    require(all(re.fullmatch(r"[\w-]+", arm) for arm in arms), "Use letters, numbers, _ or -")
    data = suite(args.suite)
    require(data and all(re.fullmatch("[A-Z][0-9]+", k) for k in data), "Invalid question ID")
    rng = random.Random(args.seed)
    key = {}
    for name in data:
        choices = arms.copy()
        rng.shuffle(choices)
        key[name] = dict(zip(string.ascii_uppercase, choices))
    root = args.run
    root.mkdir(parents=True, exist_ok=False)
    for arm in arms:
        (root / "answers" / arm).mkdir(parents=True)
    (root / "grade").mkdir()
    (root / "questions").mkdir()
    for name, row in data.items():
        (root / "questions" / f"{name}.txt").write_text(row["question"] + "\n", encoding="utf-8")
    save(root / "private.json", dict(cases=data, key=key, arms=arms))
    print(f"Prepared {len(data)} questions for {len(arms)} arms in {root}")


def packet(root, config):
    rows = {}
    for name, case in config["cases"].items():
        question = (root / "questions" / f"{name}.txt").read_text(encoding="utf-8").strip()
        require(question == case["question"].strip(), f"Question changed in {name}")
        answers = {}
        for code, arm in config["key"][name].items():
            answer = (root / "answers" / arm / f"{name}.md").read_text(encoding="utf-8").strip()
            require(answer, f"Empty answer in {arm}/{name}")
            answers[code] = answer
        rows[name] = dict(**case, answers=answers)
    return rows


def blind(root):
    rows = packet(root, load(root / "private.json"))
    folder = root / "blind"
    folder.mkdir(exist_ok=False)
    for name, row in rows.items():
        save(folder / f"{name}.json", row)
        template = {code: dict(scores=[None] * len(row["criteria"]), notes=[""] * len(row["criteria"]))
                    for code in row["answers"]}
        save(root / "grade" / f"{name}.json", template)
    print(f"Share only the {len(rows)} blind packets and their blank grade files with judges.")


def report(root):
    config = load(root / "private.json")
    totals = {name: 0 for name in config["arms"]}
    count = 0
    lines = []
    for name, row in packet(root, config).items():
        require(row == load(root / "blind" / f"{name}.json"), f"Packet or answer changed in {name}")
        grades = load(root / "grade" / f"{name}.json")
        require(grades.keys() == row["answers"].keys(), f"Check labels in {name}")
        n = len(row["criteria"])
        count += n
        scores = {}
        for code, result in grades.items():
            values, notes = result["scores"], result["notes"]
            require(len(values) == len(notes) == n and
                    all(type(i) is int and i in (0, 1) for i in values) and
                    all(isinstance(x, str) and x.strip() for x in notes), f"Incomplete grade {name}/{code}")
            arm = config["key"][name][code]
            scores[arm] = sum(values)
            totals[arm] += sum(values)
        lines.append([name, *[f"{scores[a]}/{n}" for a in totals]])
    for line in [["case", *totals], *lines, ["total", *[f"{v}/{count}" for v in totals.values()]]]:
        print("\t".join(line))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="command", required=True)
    start = sub.add_parser("init")
    start.add_argument("run", type=Path)
    start.add_argument("--suite", choices=(*SUITES, "all"), default="challenges")
    start.add_argument("--arms", nargs="+", default=["original", "candidate", "baseline"])
    start.add_argument("--seed", type=int, help="Optional reproducible shuffle")
    for name in ["blind", "report"]:
        sub.add_parser(name).add_argument("run", type=Path)
    args = cli.parse_args()
    try:
        if args.command == "init":
            prepare(args)
        elif args.command == "blind":
            blind(args.run)
        else:
            report(args.run)
    except (OSError, ValueError, AttributeError, KeyError, TypeError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
