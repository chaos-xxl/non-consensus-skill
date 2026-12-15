# Output Protocols by Mode

## 1. Discovery Mode

### 1) State the status of the conclusion first

- how many candidates were found;
- whether any main conclusion reaches grade A / B;
- if not, say so explicitly.

### 2) Candidate ranking table

| Rank | Candidate non-consensus | Source type | Core evidence | Strongest counter-evidence | Grade |
|---|---|---|---|---|---|

### 3) Main non-consensus card

1. one-sentence judgment;
2. non-consensus relative to whom, as of when;
3. the most reasonable version of the majority view;
4. the hidden premises the majority view depends on;
5. the anomaly or break;
6. the different conclusion and the mechanism through which it acts;
7. factual evidence and inferential evidence listed separately;
8. the strongest counter-explanation;
9. failure conditions and verification deadline;
10. what must be recomputed if it holds;
11. the smallest verification action available;
12. grade, confidence, and position in the lifecycle.

### 4) Honest boundaries

State explicitly: what is verified; what is only high-confidence inference; what remains unknown; what evidence would be needed to upgrade.

## 2. Audit Mode

Answer directly:

1. **Does it meet the strict definition of non-consensus**: yes / partially / no;
2. **Whether what is missing is the distribution condition or the truth condition**;
3. **A more accurate label**: consensus, in-group consensus, latent consensus, obscurity, contested proposition, timing-difference judgment, value preference, or pseudo-consensus;
4. **How to rewrite it as a falsifiable proposition**;
5. **How to verify it next**.

## 3. Reframe Mode

Use this format:

- **Original question**: what people are arguing about;
- **Wrong premise**: what the question presumes;
- **Why the premise fails**;
- **A more accurate question**;
- **What different observations or actions the new question yields**.

Prefer finding that "the question is wrong", but do not automatically treat "a different way of asking" as non-consensus.

## 4. Decision Mode

Convert the conclusion into:

- a minimum reversible experiment;
- success metrics;
- leading indicators;
- failure / stop conditions;
- maximum loss;
- review date;
- the exit action if the view is falsified.

## 5. Expression Mode

### 5.1 Order of expression

1. **First, state the consensus fairly**: explain why it was, or still is, reasonable;
2. **Then point out the break**: which fact, boundary or premise has changed;
3. **Give the different judgment**: specific as to object, condition, time and result;
4. **Explain the mechanism**: a causal chain, not "I feel";
5. **Set out the evidence boundary**: separate fact, inference and prediction;
6. **Explain the consequence**: why this is not wordplay;
7. **Give the counter-evidence**: what, if it appears, should make you admit error.

### 5.2 Recommended phrasings

- "Most people see A, but what actually constrains the outcome may already have moved from A to B."
- "This conclusion is not entirely wrong; it depends on condition C. The problem is that C is failing."
- "The surface dispute is A versus B; what actually needs recomputing is premise C, which both sides assume."
- "The public narrative is betting on A, but resource allocation is betting on B."
- "There is no disagreement on direction; the real disagreement is on the timeline and the inflection point."
- "This is not a verified fact but a high-confidence judgment derived from E1 and E2; if F appears, it should be withdrawn."

### 5.3 Phrasings to avoid

- "Everyone else is wrong and only I understand this";
- "the truth is exactly the opposite", with no boundary given;
- "the future will definitely...";
- "this is obvious";
- "those who know, know";
- rhetorical reversals that rely only on "not A, but B".

Sharpness comes from precision, not from exaggeration.

### 5.4 Division of labor with a writing method

This skill is responsible only for the truth assessment, and it hands over a Claim Packet. Headlines, story structure and style belong to the downstream writing method (for example `chaos-writing-style`).

A preference in the writing method, such as "there must be a non-consensus", cannot override this skill's "zero results is allowed". That is, you must not write a grade-C hypothesis as a grade-A judgment just because the piece needs a neat conclusion.

### 5.5 Every rewrite must state its increment

Handing over a rewritten sentence is a high-risk move: a sentence that reads sharper is easily taken as more correct. So every rewrite needs one line saying what it adds over the original:

- a new boundary: the original was unconditional; the new one has conditions;
- a new observable consequence: the original stated only a direction; the new one says what will happen and where you can see it;
- a new failure condition: the original was unfalsifiable; the new one tells you what would overturn it.

If you cannot name all three, the rewrite is only a change of wording; withdraw it and hand the original back unchanged.

Counter-example: rewriting "building for scenarios makes the product smaller" as "a scenario is a test set for the boundary of a capability". If you cannot add "what data showing up counts as failure", that is a change of words, not an improvement.

## 6. Lean Output Conventions

By default, show only the final product and the necessary evidence boundary. Expand intermediate work — the consensus map, the anomaly scan, the operator list — only when the user explicitly asks for `show-stages`.

If the user wants only a one-sentence conclusion, give the one-sentence conclusion plus one key evidence boundary and one failure condition. Do not use the full template to disguise the fact that there is no conclusion.

## 7. Organizational Settings

The six sections above assume a single judge. But more than half of real requests happen in a meeting room: a report, an argument, a decision on whether to commit budget. Organizational settings add three constraints: **an audience, a position, and consequences**.

### 7.1 Turn the judgment into a proposition a group can test together

A one-on-one audit can say "your evidence is not enough". Said to a room full of people, that becomes taking sides. The move is to raise the proposition to a place everyone can share:

> What we are arguing about is A versus B, but both sides assume the same premise C. What decides next year's actions is whether C still holds, not whether A or B is right.

The benefit: nobody has to concede, and the discussion can move from "who is right" to "what data would test C".

### 7.2 Separate the three kinds of disagreement; do not fight them as one

| Type of disagreement | Manifestation | Handling |
|---|---|---|
| **Factual disagreement** | The two sides disagree about what happened | Find first-hand material both accept; one item can settle it |
| **Predictive disagreement** | They differ on where the same fact leads | Agree on leading indicators and checkpoints; let time adjudicate |
| **Value disagreement** | Different objective functions: growth vs. experience, speed vs. reputation | Do not adjudicate. Make the goals and costs explicit and move to trade-offs |

The most common failure in a meeting is using factual material to fight a value disagreement. You can never win, because the two sides do not want the same thing at all.

### 7.3 Three disciplines for reporting

- **Steelman the other side first**: tell the boss the other side's strongest version, and state it more accurately than they would themselves. This turns the discussion from defense into inquiry at once.
- **Give your conditions for conceding**: write down voluntarily "if this data appears, we change our position". This is the scarcest thing in a report, and the easiest way to earn trust.
- **Give downside protection**: the proposal must state clearly "if we are wrong, how much we lose and how quickly we can exit". That is what the boss is actually assessing, not your logic.

### 7.4 Three extra distortions in organizations

- **Position before judgment**: once a stance is public, withdrawing costs more than defending. The countermeasure is to ask again before the second round: "if we were deciding from scratch today, would we still say this?"
- **Silent majority**: the consensus in a meeting may only mean nobody wants to object first. The countermeasure is to collect objections anonymously in advance, rather than asking for positions in the room.
- **Borrowing non-consensus to get resources**: "we have a different judgment" is effective mobilization language, but its accuracy is tested only afterward. The countermeasure is to require every differentiated judgment to carry a verification plan and a check date.

## 8. Full Self-Check (Deep)

Lite mode runs only the five questions in SKILL.md. Below is the full version, for high-stakes or irreversible decisions:

- [ ] Is this a non-consensus question? Or is it a trade-off, execution, or insufficient information?
- [ ] Can you say precisely which group and which point in time it is non-consensus relative to?
- [ ] Can you state the majority view in a way the other side would accept?
- [ ] Do most people actually believe the opposite conclusion, or do they simply have no judgment?
- [ ] Is this a factual proposition, rather than a difference in preference, goal, or constraint?
- [ ] Is the proposition specific as to object, condition, time and result?
- [ ] By what fact could it be falsified?
- [ ] Which evidence is first-hand? Which is only inference? Which external facts are unverified?
- [ ] Is there a simpler alternative explanation?
- [ ] Have you checked base rates, denominators, samples and survivorship bias?
- [ ] Is this view already in-group consensus, or already priced in by the market?
- [ ] If it holds, which important conclusions must be recomputed?
- [ ] Is there a low-cost, reversible verification action?
- [ ] What identity, interest, or confirmation bias is most likely to affect me?
- [ ] Am I willing to write down the conditions for admitting error in advance?
- [ ] Regarding the user themselves, have I used any information they did not give me?
