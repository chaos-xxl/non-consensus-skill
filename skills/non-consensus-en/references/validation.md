# Validation and Distribution Audit

## 1. Evidence levels

| Level | Evidence | Use |
|---|---|---|
| **A: first-hand direct evidence** | Raw data, logs, source code, experiments, contracts, financial statements, physical behavior | Supports "what happened" |
| **B: independent cross evidence** | Several mutually independent sources pointing to the same fact | Reduces single-source bias |
| **C: mechanism and process evidence** | Causal chains, constraints, process records, reproducible experiments | Supports "why it happened" |
| **D: professional second-hand judgment** | Expert interviews, research reports, industry analysis | Generates hypotheses or adds explanation |
| **E: public opinion and narrative** | Trending topics, social media, press releases, a single case | Mainly for judging the distribution of consensus, not for proving truth on its own |

Rules:

- An A-level fact does not automatically prove a C-level mechanism;
- Several sources that all reprint the same origin do not count as independent cross-checking;
- A single counterexample can only refute an "absolute proposition"; it cannot establish an opposite rule on its own;
- Label every dynamic data point with a time;
- Internal information that cannot be publicly re-checked cannot be the sole pillar of an external conclusion.

Levels are assessed per claim, not assigned to a source as a whole. The same financial statement is level A on "what happened" and no better than C on "why it happened."

## 2. Fact/inference ledger

| Judgment | Type | Evidence | Alternative explanation | Confidence | Status |
|---|---|---|---|---|---|
| …… | fact / inference / prediction | A/B/C… | …… | low / medium / high | confirmed / pending / refuted |

It must be explicit which items are "seen" and which are "interpreted."

### 2.1 Status labels for external facts

For each external fact the judgment depends on, assign one of three labels:

| Label | Meaning | Use |
|---|---|---|
| **Verified** | A checkable source exists (raw data, filings, financial statements, public records) | Can enter the conclusion |
| **Unverified** | From model memory, the user's account, hearsay, or industry rumor | Cannot be the sole pillar of a conclusion; state how to check it |
| **Unknown** | Needed but missing | Leave the gap open; do not fill it with a guess |

Rules:

- Model memory is not verification. Numbers in training data can be out of date or misremembered; label every decisive number "unverified."
- Facts the user states must be labeled too. Certainty in delivery is not correctness.
- Anything about the user's own history, numbers, relationships, or motives may come only from what the user has actually said. Do not fill it in, do not infer it from context, and do not invent details to make the advice more concrete.
- If a conclusion rests only on "unverified" facts, the conclusion itself can only be "unverified."
- If something can be checked in a minute, give the method for checking it rather than leaving the user to discover it later.

One-minute verification checklist:

1. Does this number have a primary source, or only a retelling?
2. What is the measurement basis? Who is the denominator? What time period?
3. Who published it, and what do they gain from that particular claim?
4. If this fact were reversed, would my conclusion still hold?

## 3. Triangulation

Look first for three evidence chains of different kinds:

1. **Fact chain**: what actually happened;
2. **Mechanism chain**: why it happened;
3. **Behavioral chain**: whether participants have already confirmed it through real action.

When the three chains are independent of one another and point the same way, the judgment gets markedly stronger.

## 4. Counter-evidence first

Once a candidate exists, stop looking only for supporting material and ask first:

- What is the strongest alternative explanation?
- If the consensus is right, how else could the anomaly I see today be explained?
- Which data point, if it appeared, would make me downgrade the judgment immediately?
- Am I unwilling to update because of identity, interest, or past public statements?
- Am I predicting an outcome, or only telling a mechanism story that cannot be verified?

If you cannot say how you might be wrong, you do not yet have a qualified judgment.

## 5. Predictions must carry checkpoints

A judgment about the future must give at least:

- a leading indicator;
- interim milestones;
- a deadline for latest verification;
- a failure condition;
- an update frequency.

Do not use "right in the long run" to dodge repeated short-term failure. If getting the timetable wrong would itself change the decision, the timing error must count as a failed judgment.

## 6. Distribution condition audit

To show that something really is not a consensus, you can use seven kinds of material:

1. representative surveys or interviews;
2. mainstream product roadmaps and resource allocation;
3. market pricing and position structure;
4. hiring demand and organizational structure;
5. policy, standards, and default processes;
6. repeated framings in leading content;
7. the actual behavior of frontline participants.

Answer at least six questions:

1. Who is the majority?
2. How certain is the majority share?
3. Do they explicitly believe the opposite proposition, or have they never thought about it?
4. What are their real actions betting on?
5. Is this view already the standard answer inside some sub-circle?
6. Has the market already priced it in?

### The three-reference-group test

Take the same sentence to three different circles and say it once in each:

- All three circles consider it common knowledge → not non-consensus;
- None of the three has heard it → possibly just obscure;
- Only one circle argues against it seriously and the other two consider it irrelevant → worth thinking further.

## 7. "Uncomfortable to say" is only a thermometer

Genuine non-consensus usually carries a social cost: the target group may see you as an outsider, naive, out of step, or as damaging an existing narrative.

But note:

- In circles where "against the mainstream" is itself an identity, dissent is rewarded instead;
- A sentence that makes people uncomfortable may simply be arrogant or factually wrong;
- The social cost must occur within the target reference group, not within an invented "majority."

So discomfort can only signal "there may be a distribution gap here"; it cannot prove "you are right."

## 8. Discriminating evidence

The task is not to find material that supports you, but material that is "more likely under my explanation and less likely under the strongest opposing explanation."

Example: a product fails, and there are two explanations—"too early" and "built wrong."

- If it was only too early, you should observe: the core interaction holds up reliably in a controlled setting, early users are willing to use it repeatedly, and the main limit comes from cost or capacity;
- If it was built wrong, you should observe: the basic task itself is unreliable.

"The basic task is unreliable" is the discriminating evidence; it separates the two explanations at once.

### When absence counts as evidence

Absence counts as negative evidence only when it should have appeared at high probability if the opposing hypothesis were true, and when it would be observable. Otherwise "not seeing it" is just not seeing it.
