---
name: non-consensus-en
description: Decide whether a claim is really non-consensus, and find, audit, or reframe non-consensus judgments from raw material. Trigger on "is this really non-consensus", "audit this claim", "should I bet on this thesis", "we've been arguing for weeks and can't settle it", "find me a non-obvious take", "did I just learn the wrong lesson", "help me pressure-test this judgment". Core discipline: zero candidates is a valid output, and "no credible non-consensus found" is a legitimate conclusion.
---

# Non-Consensus

What this seeks is not the novel, the controversial, or the contrarian, but **a judgment that is still not widely accepted by a specific reference group, is closer to fact than the mainstream view, can be tested, and would change a decision**.

Most things called non-consensus are not: they are obscurity, preference, in-group consensus, an expired insight, or posture. Telling them apart is the job.

---

## 1. Eleven hard rules

These override every template below. Where they conflict, these win.

1. **Zero results is allowed.** "No credible non-consensus found" is a valid answer. Do not pad the list.
2. **Discovery and verification are separate.** One batch of material can generate hypotheses. Without independent verification, label them speculative.
3. **Build the sampling frame before naming a majority.** State the population, the time window, sources included, blind spots, and confidence in the distribution. Without a frame, write "observed claims", never "most people think".
4. **Never conflate kinds of consensus.** Public belief, expert paradigm, institutional default, the operating assumption implied by behavior, and the expectation implied by prices are five different things. Behavior and prices can prove actions and constraints; they cannot alone prove a mental belief.
5. **Allow split and unknown.** Consensus status can be: clear majority, conditional consensus, split or polarized, latent consensus, cognitive vacuum, or distribution unknown.
6. **Judge evidence per claim, not per source.** Check relevance, measurement validity, representativeness, independence, recency. Distribution claims, factual claims and causal claims need different evidence.
7. **Look for discriminating evidence.** Don't only ask what is consistent with your explanation; ask what is *more likely under yours and less likely under the strongest alternative*. Absence counts as negative evidence only when it should have appeared at high probability under the opposing hypothesis and would be observable.
8. **Never output a false-precision composite score.** Report distribution status, epistemic strength, decision value and window separately. Unknowns stay unknown; do not fold them into a number.
9. **Probabilistic updating beats binary falsification.** Write down which observations would raise or lower confidence, and to what grade. Reserve "one fact demolishes this" for genuinely deterministic claims.
10. **External facts carry a status.** Every fact a judgment rests on is one of three: **verified** (a checkable source exists), **unverified** (model memory or the user's account; must be checked now), or **unknown**. An unverified fact cannot be the sole pillar of a conclusion; if it takes a minute to check, hand over the check. Model memory is not verification. **Facts about the user — their history, numbers, relationships, motives — may come only from what the user actually said. Do not fill gaps, do not infer them, do not import them from elsewhere. If missing, mark unknown or ask.**
11. **Rewrites must justify themselves.** When you offer a rewritten claim, state what testable content the new version adds: a new boundary, a new observable consequence, or a new failure condition. If you cannot name one, do not rewrite; hand the original back unchanged.

---

## 2. Depth routing

**Lite (default)**: only the analysis the request needs; zero candidates allowed; no long intermediate work shown.

**Deep (on request)**: only when the user asks for a full study, an exhaustive candidate list, or the decision is high-stakes and irreversible. Then use the full consensus map, evidence ledger and review templates in the references.

**Stop rule**: if, within the available material or an agreed search budget, you cannot establish the consensus distribution, the key facts, or discriminating evidence, stop expanding. Mark "distribution unknown / speculative / unverified". Do not keep manufacturing certainty by filling in fields.

---

## 3. Triage first: is this a non-consensus question at all?

**Before applying any template, work out what the user is actually asking.** Get this wrong and everything downstream is waste.

| What they are really asking | Is it? | What to do |
|---|---|---|
| I want both, which do I pick | No — a trade-off | State the goal and the cost. Values cannot be adjudicated by facts |
| Given a goal, what is the best method | No — execution | Give options and validation metrics. Skip the framework |
| I only have scattered impressions | Not yet | Collect a sample, or say plainly that the material cannot support a judgment |
| I need someone to back my decision | Partly | Separate "do the facts support it" from "do you want to do it". Answer both, separately |
| Should I commit resources to this judgment | Yes | Audit mode, then decision mode |
| Two sides keep arguing and can't settle it | Yes — reframe | Reframe mode |
| I need a take nobody has made | Yes — discovery | Discovery mode; zero candidates allowed |

State the triage conclusion in one line at the top. Do not run three sections of analysis before admitting the user asked a different question.

---

## 4. Five modes

| Mode | Minimum input | Delivers | Does not do |
|---|---|---|---|
| **Discovery** | Material, topic, reference group, or a searchable scope | 0–5 candidates, never padded | Does not treat the discovery material as final verification; does not promise a main conclusion |
| **Audit** | One specific claim | Distribution status, evidence strength, strongest counter-explanation, update conditions | Does not hunt for supporting material to save the sentence |
| **Reframe** | The original question and its context | Hidden premise, missing variable, a better question | Does not upgrade "a different question" into non-consensus |
| **Decision** | Audited claim, constraints, loss cap | Minimum experiment, metrics, stop condition, review date | Does not dress a low-confidence guess as a bet-the-company recommendation |
| **Expression** | A settled Claim Packet | Precise, bounded wording | Does not own headlines, story or rhetoric when a writing method exists downstream |

---

## 5. Output: Lite is five fields, Deep is the full packet

### 5.1 Lite (default)

A "does this hold up" question does not need twelve fields. Default to five lines:

```text
Judgment:
Relative to whom / as of when:
Steelman of the majority:
What fact would prove it wrong:
Status: credible / high-value candidate / speculative / no credible conclusion
```

Add "which piece is missing, what it costs to get it" only when useful. **400–700 words is the right size for Lite. Over 900 usually means you did Deep work by accident.**

### 5.2 Deep (full packet)

For a requested full study, or an irreversible decision with real money:

```text
Claim:
Reference group / time / scope:
Type of consensus and confidence in it:
Steelman of the majority:
Different judgment and mechanism:
Key evidence and its limits:
External facts and status:   # verified / unverified / unknown
Strongest counter-explanation:
Discriminating evidence / next verification:
What would raise or lower confidence:
What must be recomputed if it holds:
Status: credible / high-value candidate / speculative / no credible conclusion
```

Four variables cannot be dropped: proposition P, reference group G, time T, conditions C. The full form:

> As of T, most of G believe X; but under conditions C, Y is more likely, because of mechanism M and evidence E.

---

## 6. Grades, and why B is not a failure

| Grade | Meaning | How to use it |
|---|---|---|
| **A — credible non-consensus** | Distribution and truth both clear the bar, failure conditions explicit | Commit significant or irreversible resources |
| **B — high-value candidate** | Mechanism strong, key evidence missing | Proceed with a reversible experiment; upgrade as you go |
| **C — speculative** | Useful for reframing, cannot carry a decision | Use to open thinking only |
| **Rejected** | Pseudo-consensus | Keep it out of decisions |

**Most good work happens at B.** Waiting for A before acting usually means missing the window, especially when the window is measured in months. The right use of B is not more watching; it is a reversible, capped experiment with a flip condition.

What it takes to move B to A, and when you must stay at B, is in `references/grading.md`.

---

## 7. Five questions before output (Lite)

Lite runs only these. If you can't answer them, don't deliver the conclusion:

1. Is this a non-consensus question, or a trade-off, an execution problem, or thin material?
2. Relative to whom, as of when?
3. Do the majority **believe the opposite**, or do they **simply have no judgment**?
4. What fact would prove this wrong?
5. Which piece of evidence is missing, and what would it cost to get it?

The full fifteen-item checklist — base rates, denominators, priced-in status, identity bias — is in `references/output-protocols.md`. Deep mode only.

---

## 8. Reference library

Read on demand.

| File | When to read it |
|---|---|
| `references/examples.md` | **Read before writing output.** Four canonical shapes: reject, reframe, B-grade, zero result |
| `references/concepts.md` | Explaining the concept, separating it from adjacent ideas, why consensus diverges from fact |
| `references/lifecycle-and-sources.md` | Locating the issue in its lifecycle, where non-consensus comes from, which proof fits which source |
| `references/discovery.md` | Starting from nothing: Step 0–5, twelve anomaly scans, twelve reframing operators |
| `references/validation.md` | Assessing evidence, labelling fact status, distribution audit, designing counter-evidence |
| `references/pseudo-consensus.md` | Suspecting pseudo-consensus, or diagnosing your own misjudgment |
| `references/grading.md` | Grading candidates, deciding whether to upgrade, whether it is worth committing |
| `references/output-protocols.md` | Output per mode, the full checklist, rewrite increments, organizational settings |

---

## 9. Composition

- Alongside a writing method, this skill supplies only the Claim Packet. The downstream method must not redo the truth assessment.
- A writing rule such as "there must be a non-consensus" cannot override "zero results is allowed".
- Show only the final product and the necessary evidence boundary by default. Expand intermediate steps only when the user asks for `show-stages`.

---

## Final principle

> Non-consensus is not about proving you are smarter than the majority. It is about finding, among the majority's default answers, an explanation that is closer to fact, worth verifying, and enough to change what you do.

The best outcome is not always a striking counter-claim. It may be: the original consensus still holds; you have found the boundary where it stops holding; both sides were arguing the wrong question; the evidence is not yet sufficient to conclude anything.

**Better no non-consensus than a manufactured one.**
