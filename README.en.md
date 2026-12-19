<img src="assets/hero-en.svg" alt="What is this bet worth? Compare the group's expectations with the strength of the evidence, then decide whether to act." width="100%">

**English** · [中文](README.md)　|　[Install](#install) · [Examples](skills/non-consensus-en/references/examples.md) · [Evaluation](evals/results-2.0.md) · [Changes](CHANGELOG.md)

# Non-Consensus

**“Our supplier says orders tripled. Can I write that customers are buying the product?”**

First ask **how many of those orders were reorders**.

One brand tries three products and places an initial order for each. Another launches one product and restocks twice. Both generate three orders for the supplier. The first may have sold nothing to customers.

This skill helps you find and test a claim. Start with a few observations, a thesis or a decision. Look for evidence that would change your mind. A well-supported consensus is a useful answer too.

## From a headline to a ledger

<img src="assets/demo-en.gif" alt="Illustration. The prior period has 70 first orders and 30 reorders. Add 200 first orders or 200 reorders. Each case has 300 orders in total." width="100%">

The two hypothetical ledgers tell different stories. If brands are trying more ideas, look for first orders on new products. If customers are buying steadily, check repeat orders for the same product against retail sales, inventory and returns. **The answer changes whom you interview.** Find teams that stopped before launch in the first case and distributors who kept restocking in the second.

Agreement on direction can hide a disagreement that matters. Ten people expect a speedup. Some expect two seconds per order, others two minutes. If you need thirty seconds to break even, a show of hands on “Will it be faster?” wastes the vote.

## Install

Pick a language and an installation method. The runtime uses Markdown, requires no Python and does not automatically write personal records or schedule reminders.

### Copy the complete folder

From source, copy [skills/non-consensus-en](skills/non-consensus-en). From a single-language ZIP, extract and copy the enclosed `non-consensus-en` folder. Keep `SKILL.md`, `references/` and `lenses/` together. For Chinese use [non-consensus](skills/non-consensus).

| Host | Destination inside the project | Check |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/non-consensus-en/` | Invoke `$non-consensus-en` in that project |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/non-consensus-en/` | Look for `/non-consensus-en` in a fresh session |
| [Kiro](https://kiro.dev/docs/skills/) | `.kiro/skills/non-consensus-en/` | Inspect the skills list. For a custom CLI agent check [resources](https://kiro.dev/docs/cli/skills/) |

For example, run this from your target project if you extracted the full source next to it as `non-consensus-skill-2.0.0`. To upgrade, move the previous skill folder outside the scan path first. This keeps a backup and avoids stale files.

```bash
mkdir -p .agents/skills
test ! -e .agents/skills/non-consensus-en && cp -R ../non-consensus-skill-2.0.0/skills/non-consensus-en .agents/skills/
```

### Claude Code plugin

Open Claude Code at the full source root. Add the local marketplace once, then install your preferred language.

```text
/plugin marketplace add ./
/plugin install non-consensus-en@chaos-skills
```

For Chinese, use `/plugin install non-consensus@chaos-skills`. If you already have a marketplace with this name, check the source and version first. Once this version is published remotely you can use `/plugin marketplace add chaos-xxl/non-consensus-skill` in place of the first line. A local candidate does not update GitHub.

Start a fresh session. Clients may display `/non-consensus-en` or `/non-consensus-en:non-consensus-en`. Marketplace entries are separate. Loading the full repository as a plugin directly may expose both languages through the default directory scan. See the [Claude Code manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference).

## Try it

> Here are our interviews and tickets from last quarter. Find one anomaly worth pursuing. If you could get just one more table, what would you ask for? What would make you drop your explanation?

> Everyone says this feature saves time. I want to roll it out next week. Separate the evidence for time saved from the case for a rollout. Which claim can we already settle?

> Review the prediction using last year's deadline. Tell me what I got right and where the definition shifted. End with two sentences I can read aloud.

Straightforward summaries, translations, copyedits and execution requests keep their requested form. For work requiring judgment, combine these modes as useful.

| Mode | What you get |
|---|---|
| Discover | A lead worth testing. The number of supported findings may be zero |
| Audit | Who expected what, when, and which parts of the claim survive scrutiny |
| Reframe | A shared premise or differing goals, plus a question both sides can test |
| Decide | Compare current practice, a test, acting now and walking away. Include the cost of learning |
| Express | A line for a pitch, article or review that preserves the limits of the evidence |

Brief by default. Full research and consequential, hard-to-reverse decisions call for deeper checks. Ask for `show-stages` to see the evidence, arithmetic and comparisons. Ask for a [Claim Packet](skills/non-consensus-en/references/output-protocols.md) for a writing handoff. The requested output length still applies.

## Three separate questions

1. **Who disagrees?** Compare what the same group expected about the same outcome before the result was known. Separate opposition, explicitly having no view and missing replies. A binding rule can explain conduct without revealing beliefs.
2. **What holds up?** Check observations against original records, causes against comparisons and predictions against their original dates and measures. An anomaly that generates a hypothesis needs an independent test.
3. **Is it worth acting on now?** Identify who benefits, how long the opportunity lasts and the maximum loss. A correct call can arrive too late. A widely shared view can still be worth acting on.

**In 2.0, A/B/C grade the evidence for one proposition.** A means well supported. B has support with a crucial test outstanding. C is exploratory. Use “refuted” for decisive contrary evidence and “unknown” for a missing basis. Credible non-consensus also requires a documented opposing majority or a contrary working assumption that actually drives decisions. Leave the matrix open when prevalence is unknown. Keep legacy grades intact and [reassess from original records](skills/non-consensus-en/references/grading.md).

## When a view changes

<img src="assets/lifecycle-en.svg" alt="Six possible states include unseen, fringe, contested, turning, consensus and priced in or institutionalized. A group may skip or revisit a state." width="100%">

A minority view can become a consensus. The first person to recognize a change, the first to act and the person who captures the gains may be three different people. Keep dated records to tell them apart.

## Go deeper

- Start with [SKILL.md](skills/non-consensus-en/SKILL.md). Eight references load as needed. See [twelve ways to investigate an anomaly](skills/non-consensus-en/references/discovery.md), [distribution checks](skills/non-consensus-en/references/validation.md) and [common errors](skills/non-consensus-en/references/pseudo-consensus.md).
- For specific rules, see the lenses on [public-market holdings](skills/non-consensus-en/lenses/equity.md) and [mainland Chinese college admissions](skills/non-consensus-en/lenses/application.md). Check the rules that apply at the time. No returns or admissions are guaranteed.
- Use the [regression prompts and blind comparison tools](evals/README.md) when editing the skill. The prompts are separate from runtime examples. Known cases cannot establish real-world decision quality or automatic selection rates.

[MIT](LICENSE) © 2026 Chaos Xue
