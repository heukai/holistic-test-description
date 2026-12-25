# Proposal: evaluation in the HTD template and guideline

Status: **draft for review**. Nothing in `Templates/` or `Guidelines/` has been changed. Basis: Holistic Test Description Template v2.1 (`Templates/ERIGrid_Test_Description_Template`), Guideline v2.0 with uncertainty, both of 16 May 2025, and the Extended Guideline for Qualification Strategy of 29 May 2019. Text marked **new** is added; everything else keeps its present wording.

## Idea

The chain PoI → test criteria → target metrics → quality attributes already frames the evaluation. The proposal completes these sections instead of adding a separate evaluation document. Four principles:

1. **Follow the existing chain, backwards.** Measured data give a value per run; the runs give a result per metric; the results decide a criterion; the criteria answer a PoI.
2. **Split by level.** The Test Case says what decides each criterion. The Qualification Strategy says how the criteria answer each PoI. The Test Specification says how each result is calculated.
3. **Evaluation before runs.** The evaluation is drafted before the test design, because it determines which runs are needed. It is fixed before the first run.
4. **The claim follows the kind of PoI.** Verification ends in a verdict, characterization in numbers with their uncertainty, validation in a judgement by a named person or group.

## 1. Test Case

| Field | Present template text | Proposed template text |
|---|---|---|
| Test criteria (TCR) | Formulation of criteria for each PoI based on properties of SuT; encompasses properties of test signals and output measures. | … **new:** State which target metrics decide each criterion and, if there are several, how they decide it together. |
| Target Metrics (TM) | Measures required to quantify each identified test criteria | … **new:** For each: what it is compared with (a limit, a reference, a baseline), and for which conditions a separate result is needed (scope). |
| Variability Attributes (VA) | controllable or uncontrollable factors and the required variability; ref. to PoI. | *unchanged* |
| Quality Attributes (QA) | threshold levels for test result quality as well as pass/fail criteria. | … **new:** State what is concluded when they are not reached. |

**Guideline, additions**

- *Test criteria.* "All must hold" is the default when a criterion has several metrics. State any other rule. Controls (e.g. losses during voltage control) are criteria or metrics of their own, with their own consequence: do they disqualify the result, or are they only reported?
- *Target metrics, scope.* For each variability attribute, decide whether the result is stated **separately** for its values (per season, per device type), **across** them (over all users), or at a **fixed** value. A result says nothing about conditions outside this scope.
- *Quality attributes*, by kind of PoI:

  | Kind | Quality attribute states | If it is not reached |
  |---|---|---|
  | verification | the acceptance threshold, and the measurement uncertainty around it | "fail" beyond the threshold; "inconclusive" when the uncertainty does not allow a verdict |
  | characterization | the required range and statistical quality; optionally, the smallest difference that matters | report the numbers with the uncertainty reached, marked as below the required quality |
  | validation | when the evidence is sufficient to judge (users, scenarios), and who judges | "inconclusive" |

## 2. Qualification Strategy

**Present template text:** "how are the PoI to be met by the different tests and how will the test results be combined to yield the desired PoI outcomes".

**Proposed:** keep this text and Table 1, and add a sub-heading after Table 1:

> **Evaluation Strategy** (new)
>
> \<Explain how the test criteria answer each PoI, and what may be concluded. Draft this before the Test Specifications.\>
>
> *Table 2: Evaluation of each PoI*
>
> | PoI | Decided by (criteria ← tests) | Combination rule | Possible conclusion, and its limits | If a criterion fails or is inconclusive |
> |---|---|---|---|---|
> | PoI1 | TCR1 ← TS1; TCR2 ← TS2 && TS3 | e.g. all criteria pass | e.g. "meets the limits under the tested conditions" | e.g. repeat, extend, or report as open |

The present Table 2 (Experiment Specifications) becomes Table 3.

**Guideline, additions**

- Two kinds of combination: results of several **tests** that decide one criterion (`TC.TCR2 ← (TS2 && TS3)`), and several **criteria** that answer one PoI. State both.
- When one test uses the result of another (a baseline, a calibrated model), state how the uncertainty of the first enters the second.
- State what a failed or inconclusive test means for the tests that follow.

## 3. Test Specification

| Field | Present guideline text | Proposed addition |
|---|---|---|
| Target measures | Specification of the target metrics that will be derived from measured parameters in order to evaluate the test objectives. Which variables will be quantified by the test? (formula and explanation) | **new:** For each target measure, complete the evaluation table below. |
| Test Design | The choice of mapping between required testing target and factors, and available test parameters: motive, test sequence, decision criteria and controlled parameters. […] | **new:** Explain how the design provides the results that the evaluation table needs: factors, sampling strategy, and how many runs test each criterion. *Decision criteria move to Target measures.* |
| Suspension criteria / Stopping criteria | Under which conditions are the test results not valid or the test is interrupted | **new:** Distinguish (a) when a run is invalid or interrupted, and (b) when enough runs have been done: the quality attribute is reached, or the budget is used. |

*Evaluation table (in Target measures)*

| Entry | Question it answers |
|---|---|
| Value per run | Formula from measured parameters, and the part of the run it covers |
| Runs used | Which runs count: valid ones, and only those that test the criterion |
| Result over runs | The named analysis method (e.g. mean of paired differences, worst case, regression), or pseudocode when no established method fits |
| Scope | The conditions for which a separate result is stated |
| Uncertainty | How it is quantified, and the quality required (QA) |
| Decision | The rule from result to outcome |

**Outcomes:** *pass*, *fail*, *inconclusive*, *characterized* or *not evaluated*. A validation reports pass, fail or inconclusive as judged by the named person or group, with their reasons.

**Pseudocode** states inputs, steps and output, not an implementation:

```
for each condition c in scope:
    for each repetition r:
        d[r] = metric(with controller, c, r) - metric(without controller, c, r)
    report mean(d) and its 95 % confidence interval
```

## 4. Experiment Specification

The present guideline already places concrete values, their combinations and the number of repetitions in *Experimental Design and Justification*. Two additions:

- **new:** Name the evaluation the runs serve. Record any deviation from the Test Specification's evaluation, with its reason and whether it was decided before or after the results were known.
- **new** (*Uncertainty Management*)**:** Check that the uncertainty of the setup and the measurements still allows the required quality.

So the Test Specification states the quality required and may *plan* a number of repetitions; the Experiment Specification fixes it.

## 5. Order of work

Addition to the step-by-step approach of the guideline, after step 3 (test criteria):

> 1. Draft the evaluation strategy per PoI with the Qualification Strategy.
> 2. Per Test Specification, draft the evaluation table: scope, result over runs, decision.
> 3. Choose factors and sampling strategy so that they deliver these results with the required quality.
> 4. Check back: do the planned runs test each criterion, with enough uncertainty margin? If not, change the design, or narrow the claim.
> 5. Fix the evaluation before the first run.

**Iterative designs.** Some strategies choose the next runs from the results so far, for example with a model that shows where a further run reduces the uncertainty most. The same entries prepare for them: *result over runs* says what is estimated, *uncertainty* says how well, and *stopping criteria* say when to end. In addition, the Test Design then states the model, the rule for choosing the next runs, and the largest number of runs. What is fixed before the first run is this rule, not the list of runs.

## 6. Example: Light Dimmer

From the public example. Entries in *italics* are not in it today; they show what the new fields ask for.

**Evaluation strategy**

| PoI | Decided by | Combination rule | Possible conclusion, and its limits | If a criterion fails or is inconclusive |
|---|---|---|---|---|
| PoI1 Verify toggle, dimming, level memory | TCR1a ← TS2 | *TCR1a passes for both bulb types* | *"operates as specified with the tested bulbs"* | TS3 and TS4 wait until TS2 passes |
| PoI2 Characterize dimming across bulbs | TCR1b ← TS1 && TS3; TCR2 ← TS3 | *none: both are reported side by side* | range and flicker per bulb type, *for the tested samples and supply voltages* | *report with the uncertainty reached* |
| PoI3 Validate comfortable operation | TCR3 ← TS4 | *single criterion* | the product engineer's judgement, *with reasons* | *more users* |

**Evaluation table, TS3, relative dimming range (TM2)**

| Entry | |
|---|---|
| Value per run | 100 × flux at the lowest level / undimmed flux of the same sample (from TS1); mean over a 10 s steady window |
| Runs used | *valid runs at the lowest level* |
| Result over runs | mean over the samples *(the repetitions of a sample are averaged first)* |
| Scope | separately per bulb type; across samples; ambient light removed by a dark reading |
| Uncertainty | 95 % confidence interval, *over samples, not over repetitions; includes the uncertainty of the TS1 baseline* |
| Decision | characterized; difference between bulb types at p < 0.05, *with the smallest difference that matters, if there is one* |

The *italic* entries are real questions for this example. Whether repetitions count as independent runs, for instance, changes the confidence interval and how many samples are needed.

## 7. Consequences elsewhere (for information, not part of this proposal)

| Proposed content | HTD-O 0.2 today |
|---|---|
| threshold, statistical quality | `threshold`, `result_quality` on the quality attribute |
| combination of tests for one criterion | `combination_rule` on the criterion (text) |
| several metrics for one criterion | no place |
| criteria → PoI, conclusion and limits | only in the text of the Qualification Strategy |
| comparison, scope, result over runs, decision | only in the text of `test_design` |

The skills would follow the agreed wording: the evaluation strategy in `grill-test-case`, the evaluation table in `specify-test` before the test design. `grill-test-case` cites the older template file (`ERIGrid2_Test_Description_Template.docx`), which lacks the v2.1 fields for uncertainty analysis and data sets, and should move to v2.1.

## 8. Decisions needed

| # | Question | Recommendation |
|---|---|---|
| E1 | Evaluation strategy: a sub-heading with its own table, or more columns in Table 1? | Sub-heading. Table 1 has a row per test; the evaluation needs a row per PoI |
| E2 | Evaluation table: inside *Target measures*, or a new field? | Inside. The guideline already asks for "formula and explanation" there |
| E3 | Move "decision criteria" from *Test Design* to *Target measures*? | Yes, so that the decision comes before the design |
| E4 | Smallest difference that matters, for characterization | Optional; the guideline asks for it, no one has to give it |
| E5 | Is *inconclusive* an official outcome of a verification? | Yes. Otherwise a result near the limit is forced into pass or fail |
