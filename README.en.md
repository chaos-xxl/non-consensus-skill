<img src="assets/hero-en.svg" alt="Non-Consensus: relative to whom, as of when, under what conditions" width="100%">

<p>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-E8B44A?style=flat-square" alt="License"></a>
  <img src="https://img.shields.io/badge/format-SKILL.md-E8B44A?style=flat-square" alt="Format">
  <img src="https://img.shields.io/badge/runtime-Claude%20%7C%20Kiro-E8B44A?style=flat-square" alt="Runtime">
  <img src="https://img.shields.io/badge/docs-zh%20%7C%20en-E8B44A?style=flat-square" alt="Docs">
</p>

**English** · [中文](README.md)

# Non-Consensus

**A skill for earning excess returns.**

It does not teach contrarianism. It puts a claim through a checkup: non-consensus relative to whom, as of when, under what conditions, backed by what evidence, changing what decision, and what fact would prove it wrong.

Excess return only exists in the gap where most people don't believe it yet and you might be right. So establish that the gap exists before deciding to bet on it.

## 30 seconds

<img src="assets/demo-en.gif" alt="Demo: asked to sharpen a pitch, the first line says the sentence doesn't hold up" width="100%">

One request, two answers:

| | A generic answer | This skill |
|---|---|---|
| First line | "General agents are the trend — here are three points…" | "What needs fixing isn't the persuasiveness. It's whether the sentence holds up." |
| What you get | A better argument | A sharper claim, plus a criterion that would make you change your mind |
| In three months | It falls apart under follow-up questions | You have a judgment you can check against data |

## Why this exists

"I have a non-consensus view" is usually an opening line, not a judgment. Most of what gets called non-consensus falls into five buckets:

| It looks like | It actually is |
|---|---|
| Obscurity | People don't disagree; they never cared |
| Preference | "I prefer this" written as "the world must work this way" |
| In-group consensus | Settled inside a subculture, merely unheard of outside it |
| An expired insight | Once sharp, now absorbed into products or capital allocation |
| Posture | No object, deadline, condition, or mechanism — nothing to test |

None of these confer an edge. Telling them apart takes a procedure, not a sharper instinct.

## When to use it

It earns its keep at the moment **a judgment has to be settled against reality**:

- You hold a view the mainstream rejects, and acting on it costs money, time, a job, or reputation
- Someone is selling you a "non-consensus" story and you have to decide whether to follow
- A team has argued for weeks, both sides have examples, and neither can move the other
- You want to publish a conclusion nobody has made, but aren't sure the evidence carries it
- You're post-mortem-ing a judgment that failed and need to know whether the error was factual, mechanical, temporal, or scoping
- You need to fence a claim so it doesn't fall apart under three questions in a review

Where it fits poorly:

- Finding a new direction — it audits judgments, it doesn't do reconnaissance
- Getting support — it trades encouragement for conditions and costs
- Execution questions: given a goal, find a method. The framework has nothing to add
- Not enough material yet — it will say so plainly. That's not evasion

## How it judges

**Two gates.**

- **Distribution**: the target group mostly disbelieves the claim, or says otherwise while betting against it. Budgets, hiring, roadmaps and positions are more honest than statements.
- **Truth**: the claim is closer to fact than the mainstream view. That requires first-hand evidence, a clear mechanism, and a falsifiable boundary.

Cross the two and you get four states: non-consensus and right earns excess return; non-consensus and wrong means you lose alone; consensus and right earns the average; consensus and wrong means everyone loses together.

**Clearing both gates is still not enough.** A judgment can be non-consensus, correct, and worth nothing:

```
non-consensus value ≈ distribution gap
                    × truth support
                    × consequence
                    × actionability
                    × window
```

It's multiplicative, so the weakest factor dominates. "Few people believe it" cannot compensate for thin evidence, and "I was right" cannot camouflage a claim that changes no decision. Being right but late, small, or unable to execute is the more common failure.

## Lifecycle

<img src="assets/lifecycle-en.svg" alt="Six stages: invisible, fringe, controversy, inflection, consensus, priced in" width="100%">

Controversy is not the childhood of a non-consensus view; it's middle age. Public argument means the evidence is already strong enough to move some participants, and the window is already closing. Look for non-consensus in trending topics and launch events and you'll mostly find late consensus.

## What it won't do

Limits are more useful than capabilities.

- **It won't invent a conclusion.** "No credible non-consensus found" is a valid answer. Discovery mode may return zero candidates rather than pad the list.
- **It won't give you a composite score.** Distribution status, epistemic strength, decision value and window are reported separately. Unknowns stay unknown instead of being folded into a number that looks precise.
- **It won't substitute for evidence.** A plausible mechanism is not evidence; several sources quoting the same origin are not independent corroboration.
- **It won't make open-ended predictions.** Any forward-looking claim needs a leading indicator, a milestone, a deadline, and a failure condition.
- **It won't do voice.** It outputs a Claim Packet. Headlines, narrative and rhetoric belong to whatever writing method you run downstream.

## Install

**As a plugin (one line)**

```
/plugin marketplace add chaos-xxl/non-consensus-skill
/plugin install non-consensus@chaos-skills
```

That installs the Chinese edition. For English, use the manual path below with `skills/non-consensus-en`.

**Manual · Claude Code / desktop**

```bash
git clone https://github.com/chaos-xxl/non-consensus-skill.git
mkdir -p ~/.claude/skills
cp -r non-consensus-skill/skills/non-consensus-en ~/.claude/skills/
```

For a single project, copy `skills/non-consensus-en` into that project's `.claude/skills/`.

**Kiro**

```bash
cp -r non-consensus-skill/skills/non-consensus-en ~/.kiro/skills/
```

If you prefer steering files, save `SKILL.md` as `~/.kiro/steering/non-consensus.md` and reference it with `#non-consensus`.

> Working in Chinese? Install `skills/non-consensus` instead. Same methodology, and the Chinese version is the source of truth — the English one is a faithful translation of it.

## Read before installing

Nothing to install to judge whether it's worth installing:

- [SKILL.md](skills/non-consensus-en/SKILL.md) — 11 hard rules and the triage, about 170 lines
- [references/examples.md](skills/non-consensus-en/references/examples.md) — four full worked outputs, the closest thing to what you'd actually get
- [evals/cases.md](evals/cases.md) — nine regression cases, with what passes and what fails spelled out

## Usage

Just describe the task. You don't have to name the skill.

```
Find me 3 genuinely non-consensus, testable conclusions in these interviews
and competitor notes. Map the consensus first; don't force a contrarian take.
```

```
Audit this claim: "The moat in LLMs is data, not models."
Tell me who it's non-consensus relative to, whether the evidence holds,
how it could be falsified, and how to restate it more precisely.
```

```
The industry is arguing A versus B. Check whether both sides share a false
premise, and reframe the question into something more precise and testable.
```

```
Turn this B-grade candidate into a two-week experiment:
leading indicator, failure condition, review date.
```

It routes to one of five modes on its own: discovery, audit, reframe, decision, expression. Depth defaults to Lite (minimum analysis needed); ask for a full study or an exhaustive set of candidates to get the complete consensus map and evidence ledger.

## What's inside

```
non-consensus-skill/
├── .claude-plugin/                # plugin and marketplace manifests
├── assets/                        # hero, lifecycle, two demo GIFs
├── CHANGELOG.md
├── skills/non-consensus/          # Chinese, the source of truth
│   ├── SKILL.md                   # entry: 11 hard rules, routing, triage, five modes, Lite/Deep output, grades, upgrade path
│   ├── references/
│       ├── examples.md            # four canonical output shapes: reject, reframe, B-grade, zero result
│       ├── concepts.md            # four variables, two gates, layers of consensus, steelmanning, adjacent concepts
│       ├── lifecycle-and-sources.md  # six stages, four core sources, five extended sources
│       ├── discovery.md           # Step 0–5, twelve anomaly scans, twelve reframing operators
│       ├── validation.md          # evidence levels, fact/inference ledger, fact status labels, distribution audit
│       ├── pseudo-consensus.md    # fifteen types of fake non-consensus, eight sources of self-deception
│       ├── grading.md             # six gates, weak-link scoring, four grades, upgrade path and stop conditions
│       └── output-protocols.md    # output per mode, full checklist, rewrite-increment rule, organizational settings
│   └── lenses/                    # scene lenses: equity / career / application — parameters only
├── skills/non-consensus-en/       # English translation, same eight references
│   ├── SKILL.md
│   └── references/
└── evals/cases.md                 # nine regression cases, including two where the framework must not be used
```

`SKILL.md` is the entry point at roughly 170 lines; `references/` is read on demand. Triggering the skill doesn't pull an 800-line methodology into context.

`evals/` never runs at use time. It exists so a change to the skill can be checked for regression: nine cases, each pass or fail, no partial credit.

## Design principles

1. **Zero results is allowed.** Any method that must produce a striking conclusion will start manufacturing fake ones — including this one.
2. **Discovery and verification are separate.** One batch of material can generate hypotheses; without independent verification they stay labeled as speculative.
3. **Evidence is judged per claim.** The same earnings report is A-grade evidence for "what happened" and C-grade at best for "why it happened."
4. **Counter-evidence first.** Look for the strongest alternative explanation before collecting support. If you can't say how you might be wrong, you don't have a judgment yet.
5. **Output is downstream of truth.** A writing preference cannot revise the assessment — an article needing a conclusion doesn't upgrade a C-grade guess to an A-grade finding.
6. **External facts carry a status.** Verified, unverified, and unknown are written separately. Model memory is not verification, and neither is a confident user.
7. **Triage before analysis.** Trade-offs, execution questions and thin material don't get the framework — say plainly that this isn't a non-consensus question.
8. **B-grade is not failure.** Most good work happens at B-grade: reversible, capped, flip-condition experiments rather than waiting for A. Waiting for A usually means missing the window.
9. **Rewrites must justify themselves.** If you restate a claim, say what testable content the new version adds — a boundary, an observable consequence, or a failure condition. If you can't name one, don't rewrite it.

## Composition

Run alongside a writing method (for example `chaos-writing-style`), this skill provides only the Claim Packet; the downstream method must not redo the truth assessment. Equally, a writing rule like "there must be a non-consensus" cannot override "zero results is allowed."

## License

[MIT](LICENSE) © 2026 Chaos Xue

Distilled from the author's own methodology notes. Case studies and source material are not part of this repository.
