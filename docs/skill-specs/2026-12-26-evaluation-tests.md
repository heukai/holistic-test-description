# Tests of the evaluation strategy and the four-part test design

2026-12-26. The wording of [`../template-proposals/2026-12-25-evaluation-strategy.md`](../template-proposals/2026-12-25-evaluation-strategy.md) was built into both skills and tested in the order of real use, with a new agent for each of the four interviews and the agent that wrote the change playing the user (not the owner). Baseline: the earlier interviews, which gave MENB no decision rule, no event a meaning, and no PoI a rule.

## Stage 1: `grill-test-case` updates two finished Test Cases

One round of questions each. Both results pass HTD-O and SCM-O validation (only the expected H12 warnings).

| Case | Found by the new entries, and missed before |
|---|---|
| TC01 | PoI2 claimed disturbances that TS2 does not apply; a deterministic simulation was asked for 3 repetitions; nothing said what happens near the limit or after an inconclusive test |
| MENB | a confidence interval was required of a metric without random inputs; nothing said whether a worse heat supply disqualifies a gain; VAs were not linked to all the PoIs they affect |

## Stage 2: `specify-test` designs the test

One round of questions each, with the budget and equipment limits stated by the user at the start.

| | TC01 TS1 | MENB TS2 |
|---|---|---|
| Protocol | event-driven, 7 events | time-driven, 3 events: `start`, `evaluation start`, `end` |
| Decision | pass, fail or inconclusive, with the uncertainty; *not tested* where the limits are never left | relevant, not relevant or unresolved against 2 percentage points; for the others, an effect if the interval excludes zero |
| Independent sample | a repetition | a repetition; its 24 runs share their inputs |
| Changed because of the evaluation | steps start away from nominal, so that they really test; a small step added | a summer week with doubled PV, because self-consumption would be *not evaluated* in all three seasons |
| Runs | 102, 6.8 of 7 h, 3 repetitions of every disturbance | at most 1394 of 1760 |
| Files | 12 configurations | 8 configurations |

**Checked:** all configurations give the same run counts in both versions of the toolbox; paired files have identical points; every KPI has a period and a complete evaluation, every factor a scope, every criterion a conclusion; the inputs are unchanged. A simple model of our own confirms the reason for TC01's small step: with readings one second old, the controller hunts after the small step and not after the large ones.

**Weak points**
- Compared with the previous TC01 interview, the user gave the constraints at the start, so the smaller number of rounds is not only due to the skill.
- TC01's `load-generation` files hold 100 % upstream voltage, while the runs use 98.5 or 101.5 % by a rule in `factors.json`. Whoever uses the configuration without that file runs the wrong test.
- MENB's extra condition needs a Test Case change (installed PV power) and is not yet in its test system.
- One example of ours, LightDimmer, had an incomplete scope; the check script written for this test found it.

## Fixes from the reports

`grill-test-case`: updating an older export; uncertainty of simulations; scope *compared* and *searched*, and per test; VAs against the tests that vary them; the "best" of something; consequences the user may not see. These came from stage 1 and were not tested again.

`specify-test`: scope *compared*; many comparisons; *not tested* is never *passed*; actuators that end at their limit; single extra conditions; poor fits for minimum, maximum and time shares; the control law recorded in step 2. Not tested again either.
