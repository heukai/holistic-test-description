# Proposal: evaluation in the HTD template and guideline

Status: **wording accepted by the owner on 2026-12-31**, as in the three Word documents; the background to the short list in [`2026-12-26-template-additions.md`](2026-12-26-template-additions.md); built into the skills on 2026-12-26 and tried on two cases (`../skill-specs/2026-12-26-evaluation-tests.md`). Draft 2 takes up the owner's correction that the test design is the whole test method, protocol and evaluation included (section 3). Nothing in `Templates/` or `Guidelines/` has been changed. Basis: Holistic Test Description Template v2.1 (`Templates/ERIGrid_Test_Description_Template`), Guideline v2.0 with uncertainty, both of 16 May 2025, and the Extended Guideline for Qualification Strategy of 29 May 2019. Text marked **new** is added; everything else keeps its present wording.

## Idea

The chain PoI → test criteria → target metrics → quality attributes already frames the evaluation. The proposal completes these sections instead of adding a separate evaluation document. Four principles:

1. **Follow the existing chain, backwards.** Measured data give a value per run; the runs give a result per metric; the results decide a criterion; the criteria answer a PoI.
2. **Split by level.** The Test Case says what decides each criterion. The Qualification Strategy says how the criteria answer each PoI. The Test Specification says how each result is obtained, as part of its test design.
3. **One test design.** The test design is the method of the test: what happens during a run, what it means for the evaluation, and which runs are done. Protocol and evaluation are designed together. The number and combination of runs follow from them, and all is fixed before the first run.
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
> | PoI | Decided by (criteria → tests) | Combination rule | Possible conclusion, and its limits | If a criterion fails or is inconclusive |
> |---|---|---|---|---|
> | PoI1 | TCR1 → TS1; TCR2 → TS2 && TS3 | e.g. all criteria pass | e.g. "meets the limits under the tested conditions" | e.g. repeat, extend, or report as open |

The present Table 2 (Experiment Specifications) becomes Table 3.

**Guideline, additions**

- Two kinds of combination: results of several **tests** that decide one criterion (`TC.TCR2 → (TS2 && TS3)`), and several **criteria** that answer one PoI. State both.
- When one test uses the result of another (a baseline, a calibrated model), state how the uncertainty of the first enters the second.
- State what a failed or inconclusive test means for the tests that follow.

## 3. Test Specification

**Test Design is the encompassing field.** It defines the test method. A method that follows a standard often brings its evaluation with it, and an event in a protocol has no purpose without its relevance for the evaluation. So the two are not separated, and "decision criteria" stay here.

| Field | Present guideline text | Proposed addition |
|---|---|---|
| Target measures | Specification of the target metrics that will be derived from measured parameters in order to evaluate the test objectives. Which variables will be quantified by the test? (formula and explanation) | *unchanged:* **what** is quantified. How it is evaluated is in the Test Design |
| Test Design | The choice of mapping between required testing target and factors, and available test parameters: motive, test sequence, decision criteria and controlled parameters. Textual or graphical description of the sequence of steps carried out during the test including parameter ranges and variation of input parameter. | **new:** Describe the test method in four parts: *method, test protocol, evaluation, variation and runs* (below) |
| Evolution of system state and test signals | Quantitative characterization of the temporal evolution of test events and evolution of the relevant test parameters […] | **new:** Gives the times and values of the events that the test protocol names |
| Suspension criteria / Stopping criteria | Under which conditions are the test results not valid or the test is interrupted | **new:** Distinguish (a) when a run is invalid or interrupted, and (b) when enough runs have been done: the quality attribute is reached, or the budget is used |

### The four parts of the Test Design

They are sub-headings, not new fields. A short test can cover all four in one paragraph. A flowchart is welcome where the course of the test branches.

**a) Method.** The idea of the test in one or two sentences. If it follows a standard, name the standard and the clause. Its protocol and evaluation then apply, and only deviations and what it leaves open are described.

**b) Test protocol.** The course of one run, in events, in time, or both (see *Events and time* below). Each event has a short label, and **states its relevance for the evaluation**. For a test driven by events:

| Event | What happens | Relevance for the evaluation |
|---|---|---|
| `start` | system settled at the nominal value | reference value; the run is valid only if it is steady |
| `step up` | the input rises in one step | response time and overshoot are taken from here |
| `ramp` | the input rises slowly to its maximum | tracking error, over the whole ramp |
| `step back` | the input returns to its original value | shows whether the system returns to its reference |

A test need not consist of steps. A run can follow environmental data and give one value for the whole period, repeated for different parameter values. Its events are few, but they still decide the result:

| Event | What happens | Relevance for the evaluation |
|---|---|---|
| `start` | initial state set; the inputs begin to follow the weather and demand data | not evaluated yet: the initial state still has an influence |
| `evaluation start` | the influence of the initial state has faded | the evaluated period begins |
| `end` | the data set ends | the evaluated period ends; the metric is calculated over it |

An event without relevance for the evaluation is either a preparation (say so) or not needed. A metric without an event or a period cannot be evaluated.

**c) Evaluation.** For each target measure:

| Entry | Question it answers |
|---|---|
| Value per run | Formula, and the phase it covers, from one event to another |
| Runs used | Which runs count: valid ones, and only those that test the criterion |
| Result over runs | The named analysis method (e.g. mean of paired differences, worst case, regression), or pseudocode when no established method fits |
| Scope | The conditions for which a separate result is stated |
| Uncertainty | How it is quantified, and the quality required (QA) |
| Decision | The rule from result to outcome |

**d) Variation and runs.** Which factors vary between runs, their ranges, the sampling strategy, and how many runs test each criterion. This follows from b) and c).

**Outcomes:** *pass*, *fail*, *inconclusive*, *characterized* or *not evaluated*. A validation reports pass, fail or inconclusive as judged by the named person or group, with their reasons.

**Pseudocode** states inputs, steps and output, not an implementation:

```
for each condition c in scope:
    for each repetition r:
        d[r] = metric(with controller, c, r) - metric(without controller, c, r)
    report mean(d) and its 95 % confidence interval
```

### Events and time

**Every test has an order of events. Most also have a time domain. The two complement each other.**

*Why an order is always there.* A test exposes the object under investigation to a condition and observes the response. The condition has to be established before the observation that is attributed to it. That is already a sequence: *set the condition, observe*. Without it, an observation cannot be assigned to a condition, and there is nothing to evaluate.

*When time is needed as well.* Order says what comes first, not how long it lasts. Time is needed as soon as

- the system has a memory (storage, inertia, control delays), so that the response depends on how long a condition has lasted;
- the metric is defined over a period (energy, a mean, a settling time, a share of the week); or
- an input changes by itself, such as weather or demand.

*Why neither replaces the other.* Events divide time into periods with a meaning; time gives these periods a length. A period needs two events to delimit it, and an event needs a place in time or in the order to be found in the data.

| Kind of test | Events | Time | Example |
|---|---|---|---|
| event-driven | the sequence carries the test | between events: settling, response | step response, protection trip |
| time-driven | start, evaluation start, end | carries the test: the inputs follow data | one week with weather and demand data |
| static | condition set, steady (or solved), read | none in the result; at most the wait until steady | load flow for many operating points, a characteristic curve |

The static test is the limiting case. The settings are held and one steady value is read. Its result is assumed not to depend on time or on which settings were run before. This is an assumption about the system, and the protocol should state it: with hysteresis, or a dead band, it is wrong.

A check without any condition that is set and observed (reviewing a document, a mathematical proof) has no protocol in this sense. It is an inspection or an analysis, and outside what a Test Specification describes.

*Consequence for the template.* The protocol states at least: the start and how the initial state is reached, the evaluated period or moment, and the end. Further events only where the test has them.

*The same holds between runs.* Runs are independent only if each starts from a defined initial state. Otherwise the order of the runs is part of the protocol too.

### Free text or formal protocol

Both are valid, and the four parts are the same. For the formal version, a format with two tables is in preparation for HTD-O 0.3: **labels** (when: a time, a condition, or a delay after another label, with a tolerance) and **changes** (label, object and quantity, kind of change, value, duration). It covers what happens and when, for time-driven tests as well: following a data set is one change. The *relevance for the evaluation* and the phases in part c) refer to the same labels, so no time is written twice.

## 4. Experiment Specification

The present guideline already places concrete values, their combinations and the number of repetitions in *Experimental Design and Justification*. Two additions:

- **new:** Name the evaluation the runs serve. Record any deviation from the Test Specification's evaluation, with its reason and whether it was decided before or after the results were known.
- **new** (*Uncertainty Management*)**:** Check that the uncertainty of the setup and the measurements still allows the required quality.

So the Test Specification states the quality required and may *plan* a number of repetitions; the Experiment Specification fixes it.

## 5. Order of work

Addition to the step-by-step approach of the guideline, after step 3 (test criteria):

> 1. Draft the evaluation strategy per PoI with the Qualification Strategy.
> 2. Per Test Specification, draft the test design: the method, then protocol and evaluation together.
> 3. Choose the variation and the runs so that they deliver these results with the required quality.
> 4. Check back: do the planned runs test each criterion, with enough uncertainty margin? If not, change the design, or narrow the claim.
> 5. Fix the test design, evaluation included, before the first run.

**Iterative designs.** Some strategies choose the next runs from the results so far, for example with a model that shows where a further run reduces the uncertainty most. The same entries prepare for them: *result over runs* says what is estimated, *uncertainty* says how well, and *stopping criteria* say when to end. In addition, the Test Design then states the model, the rule for choosing the next runs, and the largest number of runs. What is fixed before the first run is this rule, not the list of runs.

## 6. Example: Light Dimmer

From the public example. Entries in *italics* are not in it today; they show what the new fields ask for.

**Evaluation strategy**

| PoI | Decided by | Combination rule | Possible conclusion, and its limits | If a criterion fails or is inconclusive |
|---|---|---|---|---|
| PoI1 Verify toggle, dimming, level memory | TCR1a → TS2 | *TCR1a passes for both bulb types* | *"operates as specified with the tested bulbs"* | TS3 and TS4 wait until TS2 passes |
| PoI2 Characterize dimming across bulbs | TCR1b → (TS1 && TS3); TCR2 → TS3 | *none: both are reported side by side* | range and flicker per bulb type, *for the tested samples and supply voltages* | *report with the uncertainty reached* |
| PoI3 Validate comfortable operation | TCR3 → TS4 | *single criterion* | the product engineer's judgement, *with reasons* | *more users* |

**Test design, TS2, level memory (TCR1a)**

*Method:* functional test with instruments; no standard applies. *One run:*

| Event | What happens | Relevance for the evaluation |
|---|---|---|
| *`set level`* | *dimmer on, dimmed to the level under test, light steady* | *brightness before switch-off: the reference of this run* |
| *`off`* | *single tap* | *the light must go out; a run where it stays on fails* |
| *`on`* | *single tap, after a pause* | *restored brightness, taken once the light is steady* |

*Evaluation:* restored brightness within ±5 % of the level before switch-off (QA1, assumed); *every run must pass. Variation: level, length of the pause, bulb type.*

The last column shows what the protocol has to contain: without a steady phase before `off`, there is no reference to compare with.

**Evaluation, TS3, relative dimming range (TM2)**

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
| test protocol | `state_evolution`, as text; structured events are planned for 0.3 |
| relevance of an event for the evaluation | no place, and not in the planned event format |

The skills follow this wording: the evaluation strategy in `grill-test-case`, the four parts of the test design in `specify-test`, with protocol and evaluation settled together before the runs. `grill-test-case` now follows template v2.1.

## 8. Decisions

| # | Question | Status |
|---|---|---|
| E1 | Evaluation strategy as a sub-heading with its own table | agreed |
| E2 | Evaluation of each measure without a new field | agreed; moved from *Target measures* to *Test Design*, as a consequence of E3 |
| E3 | Move "decision criteria" out of *Test Design* | **rejected**: the test design is the whole method, evaluation included |
| E4 | Smallest difference that matters is optional | agreed |
| E5 | *Inconclusive* is an official outcome | agreed |
| E6 | Does the test protocol need a field of its own? | agreed: no, a sub-heading of *Test Design*. *Evolution of system state and test signals* keeps the times and values. Steps are not required; the protocol states at least start, evaluated period or moment, and end |
| E7 | Should the event format get a place for the relevance of an event? | agreed: yes, an optional text on the label, named *relevance*. Phases in the evaluation run from label to label |
