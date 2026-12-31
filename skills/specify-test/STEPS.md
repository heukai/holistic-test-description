# Steps, frontiers, tables

Sources: the ERIGrid HTD guideline (`Guidelines/ERIGrid_Holistic_Test_Description_and_Procedure_Guideline_wUncertainty.pdf`, Test Specification section) and the Test Specification part of `Templates/ERIGrid_Test_Description_Template.docx` (v2.1, with the evaluation additions accepted for v2.2: `docs/template-proposals/`), in https://github.com/ERIGrid2/holistic-test-description. Steps 6 and 7 are in `TEST-SYSTEM.md`.

Labels used throughout the session and in all output files. **A label, once shown, keeps its number.** When an item is dropped, its label is retired and not reused, so later rounds and files never renumber (a dropped `CR3` leaves `CR1`, `CR2`, `CR4`).
- `F1…`: factors;
- `KPI1…`: KPI definitions, one per target measure at least;
- `C1…`: request constraints;
- `S:<name>`: control function signals, by their machine-readable name. If another TS of the same Test Case already binds the same control function (its `factors.json` or its node), reuse its signal names. The skill's worked example shows the form only: take no names, values or ranges from it;
- `CR1…`: Test Case change requests;
- `K1…`: topology generator candidates, with lab constraints only (`LAB.md`).

## 1. Read and check

Validate the inputs (`OUTPUT.md` checks 1–2 on the test description as read, where `htdo` is available). Show:
- the TS seed with every seed field;
- the criteria it qualifies (Q), contributes to (C) or is a prerequisite for (P), with their PoIs and the PoI kind;
- its target measures with their QAs, and the Test Case's evaluation entries: what decides each criterion, what each metric is compared with, its scope, what follows when a QA is not reached, and the rows of the Evaluation Strategy for its PoIs. When the export has none, propose them in round 1 and record a Test Case change request;
- the VAs it varies and the TS's cut of the SuT figure;
- whether lab constraints count (`SKILL.md`, *Inputs*).

Frontier: which TS, if not given; missing inputs (a controller OuI without any control function description; a research infrastructure that is announced but not supplied); whether to account for lab constraints; validation findings that touch this TS.

*Done:* the seed and its context are shown, validation findings are listed, and whether lab constraints count is settled.

## 2. Signals

Only when the OuI is a controller: its FuI or FuT describes how it **sets an output in response to an input** (a setpoint, a measurement, an event, a button press), by logic, a control law or a learned model. A passive component (a cable, a bulb, a tank) is not one. Do not ask the user when the Test Case settles it; state your reading under *Accepted unless you object*. Read the control function per `CONTROL-FUNCTION.md`. Bind every input and every output to the TC-GSC role where it is measured or acted on, at a terminal where the sketch has one. Then classify each signal:

| Class | Meaning | Feeds |
|---|---|---|
| **test signal** | driven or disturbed by the test (setpoint profile, demand step, disturbance) | step 3 (a factor) and actuation in step 6 |
| **observed** | feeds a target metric | step 4 (a KPI variable) and observability in step 6 |
| **fixed** | held at a value during the test (parameters, configuration) | Other parameters; a fixed factor in step 3 |
| **internal** | read and written inside the OuI only, not reachable by the test | recorded, no binding |

A signal can be both test signal and observed (a setpoint that is also logged): give both classes. An output not bound to any role needs a stated reason: unused in this TS, or internal. Record how an output follows from the inputs (added to the last value, or set directly): it decides which factors can show an effect. When the OuI contains its own actuator (a transformer with its tap changer), bind the output to the OuI itself: it is observed if it can be read from outside, else internal.

When a KPI needs signals of a controller that is **not** the OuI, bind those too, in a second table that names the role they belong to. Its behaviour is held the same in all runs.

Binding table, printed every round from step 2 on:

| Signal | In/out | Unit | Range | Update rate | Bound to (role, terminal) | Class | Note |
|---|---|---|---|---|---|---|---|
| `S:T_supply_meas` | in | °C | 40–90 | 1 s | ss3: Supply line, t1 | observed | feeds KPI1 |
| `S:valve_pos_set` | out | % | 0–100 | 10 s | ss2: Substation valve, t2 | test signal + observed | actuation |
| `S:Kp` | in | — | 0.1–5 | static | ss1: Controller (OuI) | fixed | Other parameters |

*Done:* every input has a source role and every output an actuated role, or a stated reason to leave it unbound; every signal has a class.

## 3. Factors

The Test Case's VAs are the factor space. Turn each VA this TS varies (`varies_attribute`) into one or more concrete **factors** of the TS:

- **Variable**, grounded in an object of the test system: a role's attribute, a terminal quantity, or a control function signal of class test signal or fixed. Before the TS-SC exists (steps 3–5 run before step 7), ground it in the TC-GSC role and terminal; step 8 re-grounds it in the TS-SC.
- **Range, levels or distribution**: the VA's `variability_range` made concrete for this TS, in one of the forms of `DOE.md`. Keep the unit. A range is the default: the sampling strategy of step 5 chooses the points in it. Use levels only when the values themselves matter.
- **Controllability**, copied from the VA.
- **Role in the test**: **test factor** (varied on purpose), **nuisance** (uncontrollable, or controllable but not of interest), or **fixed** (held, with its value). An uncontrollable VA is fixed only by selection (one bulb sample chosen for the whole TS); then it is also an uncertainty source, because the result holds for that instance only.
- A VA the user decides not to vary or handle in this TS is not a factor: list it under Source of uncertainty (step 8), with how it is recorded.
- **One VA, several parameters**: when only some of them are varied, each parameter gets its own factor, test or fixed, all pointing to that VA. List the held ones under Source of uncertainty: the TS says nothing about their effect. A factor whose role changes keeps its label.
- **Coupled parameters** that move together (rating and volume, three thresholds) are one factor: a size or scale parameter that sets them all, with the mapping stated.
- **Steps**: when the disturbance is the change itself, the factor is the **final value** of a step from a stated initial value, and the other factors are held at their baseline or belong to another study.
- **Nominal level**: name it for every test factor that is varied around a nominal case.
- **Time profiles**: a distribution alone has no day, night or season. When the test system stores energy or follows a schedule, give the profile, what the distribution multiplies, and how often a new value is drawn.
- **Handling** of a nuisance: **record** (measure it and analyse with it), **block** (group runs by it, e.g. identical inputs in both runs of a pair), **randomise** (spread it over runs). Block and record can apply together.
- **Provenance**: `stated_in_source` (the Test Case or the user's source gives it), `assumed` (you or the user set it in this session), or `usat` (a screened USAT factor, with its `htd:UncertaintyFactor` id).

Uncontrollable VAs become nuisance factors. A screened USAT factor that refines no VA of this TS is a candidate factor: ask whether it enters as a nuisance, and record a Test Case change request when it should be a VA.

Ranges are what the TS needs, not what a lab can do. Clipping to facility limits belongs to the Experiment Specification. With lab constraints, step 7 only checks that a candidate can reach them.

Factor table, printed every round from step 3 on:

| Factor | From | Variable (grounded) | Range / levels / distribution | Ctrl | Role | Handling | Provenance |
|---|---|---|---|---|---|---|---|
| F1 | VA2 | heat demand at ss4: Consumer, t1 [kW] | 20–100 % of rated, 5 levels | controllable | test factor | — | stated_in_source |
| F2 | VA3 | ambient temperature at ss5 [°C] | as it occurs, −10–25 | uncontrollable | nuisance | record | assumed |
| F3 | `S:Kp` | controller gain | 1.2 | controllable | fixed | — | stated_in_source |

*Done:* every VA the TS varies has a factor, or a stated reason why it is not varied here; every factor has a range, levels, a distribution or a fixed value; every nuisance has a handling.

## 4. Targets and KPIs

For each of the TS's target measures, write a **KPI definition draft**: **what** one run yields. How the runs are evaluated is part of the test design (step 5).

- **Expression** over grounded variables: observed signals, terminal quantities, factor values. Name each variable and where it is measured.
- **Aggregation over time** within a run (mean, max, RMS, integral, time above a limit, settling time…), with the window.
- **Unit** and **direction**: `higher_is_better`, `lower_is_better`, `target` (with the target value), `none` for a characterization metric, which quantifies without better or worse, or `pass_fail` for a verification check that each run passes or fails. A `pass_fail` KPI has a condition as its expression (`off if Phi <= 1 % of Phi(100 %)`), unit `1`, and its limit.
- **Quality attribute**: the QA of this metric stays on the metric. A KPI can refer to a constraint's margin (e.g. distance to the return temperature limit).

Propose a standard form where one exists (IEC, EN or grid-code definitions, or the control function's own objective). A **rating on a scale** (Likert, ordinal scores) gets a KPI definition too: the questionnaire items as the expression, one rating per item and occasion over time, and, in step 5, an ordinal result over runs (median, IQR, counts per group), never a mean of ranks unless the user asks. Mark a target measure **text-only**, with its reason, only when no expression is possible yet (free-text answers, a measure the Test Case leaves undefined).

KPI table, printed every round from step 4 on:

| KPI | For TM | Expression | Over time | Unit | Direction | QA |
|---|---|---|---|---|---|---|
| KPI1 | TM1 Supply temperature deviation | `T_supply_meas − T_supply_set` | RMS over each 1 h window | K | lower_is_better | QA1: ≤ 2 K (stated) |
| KPI2 | TM2 Return temperature | `T_return_meas` | mean over run | °C | lower_is_better | QA2: result quality only |

A figure that only says whether a run is usable (the share of steps without a solution, an energy balance error) is a **validity figure**, not a KPI: state what happens to the run or window it flags, in both runs of a pair.

*Done:* every target measure has a KPI definition or is marked text-only with a reason; every KPI variable is grounded.

## 5. Test design

The test design is the whole **test method**. It has four parts, and a short test can state all four in one paragraph:

| Part | Says |
|---|---|
| **a) Method** | the idea of the test in one or two sentences, or the standard it follows |
| **b) Test protocol** | the course of one run, and the relevance of each event for the evaluation |
| **c) Evaluation** | how the runs become a result, and the result an outcome |
| **d) Variation and runs** | what varies between runs, and which runs are done |

Draft a) to c) together, before d): they decide which runs are needed. All four can be in the same round, d) as a draft that rests on your recommended a) to c).

### a) Method

When the test follows a standard, name it with the clause. Its protocol and evaluation then apply: state only deviations and what it leaves open. Look for one before proposing a method of your own.

### b) Test protocol

What drives a run?

| Kind | Driven by | Events |
|---|---|---|
| **event-driven** | steps, ramps, faults, operator actions | the sequence of the test |
| **time-driven** | data that change by themselves (weather, demand) | `start`, `evaluation start`, `end` |
| **static** | nothing during the run: the settings are held, and one steady value is read (a load flow for one operating point, one point of an efficiency curve) | settings applied, steady (or solved), value read |

Every protocol has at least the start and how the initial state is reached, the evaluated period or moment, and the end. Propose further events only where the test has them.

**Static** describes the evaluation, not the system: time and the course of the run play no role in the result. It rests on an assumption: the same settings give the same value, whichever settings were run before. That is wrong for a system that remembers: a tap changer with a dead band can rest at two positions for the same voltage, a tank or a battery starts from the charge the last run left, a warm LED lamp gives less light than a cold one. So for a static test:
- ask whether something in the test system remembers, and explain the question with an example from the user's system, not with the word "static";
- if nothing does, say so in one sentence under `assumption` ("each operating point is calculated on its own, so the order of the runs does not matter");
- if something does, bring it to the same start state before every run, or treat the test as event-driven. A quick check: run one point twice, once coming from a higher setting and once from a lower one.

Event table, printed every round from step 5 on:

| Event | When | What happens | Relevance for the evaluation |
|---|---|---|---|
| `start` | 0 | valve at its nominal position, demand held | preparation: reach the steady state |
| `warm` | after `start`: supply temperature at ss3.t1 above 60 °C for 1 min | hot water has arrived | guards `steady`: a cold system is steady too |
| `steady` | after `warm`: supply temperature at ss3.t1 changes by less than 0.2 K over 10 min | recording starts | reference value of KPI1; without it the run is invalid |
| `demand up` | `steady` + 10 min | demand steps to F1 | response time is counted from here |
| `end` | `demand up` + 2 h | recording ends | KPI1 and KPI2 cover `demand up` to `end` |

- *When* is a time, a delay after another event, or a condition. Each event has **one** time: when two recordings end at different moments, they are two events. A label occurs once per run.
- A **condition** names the measured signal (with its terminal), the limit, and how long it must hold; it counts as met at the end of that time. It uses past values only, so that it can be applied live and found in the data afterwards. When no signal shows it, say who notes the time.
- **"Steady" needs a guard.** A signal is also steady before the change has reached it. Put an event before it that shows that the change has arrived. The same holds after a step: a settling time needs the signal to have left the band first.
- An event that did not happen, or that missing data could hide, gives no KPI value: state what happens to the run.
- The exact times and values also go in the field *Evolution of system state and test signals*.
- An event without relevance for the evaluation is a preparation (say so) or not needed. A KPI whose period no two events delimit cannot be evaluated: add the event.
- **Several steps in one run**, each judged on its own: name the part of the run that belongs to each step (`far up` to `far down`), and give the KPI a value per part. Say which of the parts test which criterion.
- **Before the main runs.** When something has to be found or confirmed first (gains re-checked, a set-point calculated from a rule), describe it apart from the protocol: what is run, what is calculated from it, the range in which it is accepted, and what happens otherwise. The values are frozen before the first main run.
- Studies with different courses have a protocol each.
- A flowchart (ASCII or Mermaid) when the course branches or the user asks.

### c) Evaluation

Evaluation table, one row per KPI, printed every round from step 5 on:

| KPI | Period | Runs used | Result over runs | Scope | Uncertainty | Decision |
|---|---|---|---|---|---|---|
| KPI1 | `demand up` to `end` | valid runs | mean of the repetitions | separately per demand level; ambient across | 95 % CI over repetitions, within 0.5 K (QA1) | pass if the upper bound ≤ 2 K, fail if the lower bound > 2 K, else inconclusive |

- KPIs that share their entries share a row; list only what differs.
- **Period**: between two events of the protocol, or the moment of one.
- **Runs used**: valid runs only, and for a verification only those that test the criterion. Report how many there were.
- **Result over runs**: a **named method** (worst case, mean with confidence interval, mean of paired differences, regression, a standard's procedure). When no established method fits, a few lines of pseudocode: inputs, steps, output.
- **Scope**: from the metric's scope in the Test Case; every factor is *compared* (its levels form a difference), *separate*, *across* or *fixed*.
- **Uncertainty**: over what it is taken (repetitions, samples, runs, uncertain model values), and whether it is that of one run or of a mean. Two or three repetitions give a very wide 95 % interval: say what width to expect before promising a precision. Repeated measurements of one sample or of one random input are not independent samples: say what counts as one. A result that uses another test's result carries its uncertainty.
- **Decision**: the rule from result to outcome, one of *pass*, *fail*, *inconclusive*, *characterized*, *not evaluated*.
  - *Verification*, near the limit: when the measurement uncertainty matters, an **inconclusive zone** around the limit. An inconclusive run does not count as passed.
  - *Not applicable*: how a run counts when the KPI is undefined in it (an operation time when the limits were never left).
  - *A limit that a correct system could fail* (the QA leaves out a delay the test system has): record a change request, judge by the QA as it stands, and mark the results it affects.
  - *Characterization*: the numbers with their uncertainty, and what counts as an effect: the interval excludes zero, or, when the user names a smallest difference that matters, it lies beyond that difference. Ask for that difference, and accept that there is none.
  - *Many comparisons*: with many conditions, some 95 % intervals exclude zero by chance. Say how many were made, and draw no conclusion from a single one that stands alone.
  - A condition that no run really tests is *not evaluated*, never passed.
  - *Marks*: a circumstance that may explain a result (the source at its power limit, a part of the run that did not settle) gets a rule for what it does to the outcome, not only a remark. When the OuI is not what limits the result, the conclusion says what is.
  - *Comparable alternatives*: a saving counts only if both alternatives did the job. State the condition, and test it for each partner under **every** condition of the comparison, the uncertain model values included: a reference that is set to just meet a limit fails as soon as a value is less favourable. The result names the partner that fell short.
  - *Validation*: who judges, on which evidence, and that the reasons are recorded.

**Expected result.** Ask for it, or estimate it, per criterion, and write it down before the first run (in the summary, never in the rules). A result that differs is then a finding, or an error to look for.

Then, per criterion, one line: the KPIs that decide it and how (from the Test Case), and **what may be concluded and what not** (conditions outside the scope).

### d) Variation and runs

Write it as one or a few **studies** in the terms of the DoE toolbox (`DOE.md`). The factors have ranges, distributions or levels; the sampling strategy defines the combinations. Settle for each study:

- **Question**: the rows of the evaluation table it serves.
- **Sampling strategy** (`doe_type`) and `samples`, recommended from the purpose and the factors, with the number of runs it gives.
- **What the runs test**: how many of them really test each criterion, under each condition (`DOE.md`).
- **Budget**, asked in the first round of this step: the time per run, runs in parallel, total time; for hardware, also what the equipment can take.
- **Baseline**: the nominal case, and what results are compared against:

  | PoI kind | Typical baseline |
  |---|---|
  | characterization of a behaviour or a dependency | nominal operating point |
  | characterization of the effect of something (a controller, a component) | the same system without it, as a paired study; say what takes its place (setpoint held at …, tap locked) |
  | verification | the specification's limits |
  | validation | the current practice or a reference controller |

- **Result quality**, from the QAs: confidence level, *planned* repetitions per run (the Experiment Specification fixes them), minimum number of scenarios or users (validation end criterion), and the accuracy a metric needs. When a QA says "repeat until", settle the rule: when to stop (at a few planned points, not after every run), the most repetitions the budget allows, and what is reported if the limit is still missed.

Study table, printed every round from step 5 on:

| Study | Question | Varied (form) | `doe_type`, samples | Runs × repetitions | Baseline | Paired with |
|---|---|---|---|---|---|---|
| `demand` | TCR1: supply temperature over demand and ambient | F1 [10, 50] kW, F2 [−10, 25] °C | `sobol`, 8, with extreme points | 12 × 3 | nominal demand, 30 kW | — |

When the user asks for particular combinations, find the strategy or the split into studies that gives them. What the toolbox cannot express is an open point, not a run list.

**Iterative designs.** When the next runs are to be chosen from the results so far, the studies are the first batch. State the model, the rule for choosing the next runs, the largest number of runs and the stopping rule. The DoE toolbox does not do this: record it under `open`.

**Planning calculations** may show that a limit can be reached, that a run tests its criterion, and how long a run takes. They stop there: trying the variants until the result pleases is the test itself, done without its rules. Mark such numbers *(calculated)*, tell the user which runs were tried, and do not change a decision rule because of their result without the user's say.

**Check back** once d) is drafted: do the runs deliver every row of the evaluation table, with the required uncertainty? If not, change the design, or narrow the conclusion with the user. The whole test design, evaluation included, is fixed before the first run.

*Done:* the method is stated; every event has its relevance stated and every KPI a period; every KPI has a complete row in the evaluation table and every criterion its conclusion and limits; every test factor is varied in at least one study, or its alternatives are studies of their own; every criterion gets a result for each condition it asks for, from runs that really test it, or the user has accepted the gap; every study has a strategy that accepts its factor forms, and the baseline and result quality are stated.

## 8. Complete the Test Specification

Fill every template field, after step 7. Field table, printed in this step and in *Done*:

| TS field | Slot (`OUTPUT.md`) | Content |
|---|---|---|
| Reference to Test Case | `test_case`, `qualifies`, `contributes_to`, `prerequisite_for` | unchanged from the seed |
| Title of Test | `name` | the seed's subject, sharpened if the steps changed it |
| Test Rationale | `rationale` | why this TS exists in the Qualification Strategy, plus, when the generator proposed candidates, the chosen one and why |
| Specific Test System | `test_system`, `test_system_ref` | the TS-SC: figure and container (step 7) |
| Target measures | `target_measures` | unchanged; the KPI definitions (step 4) are in the summary and `factors.json` |
| Input and output parameters | `input_parameters(_ref)`, `output_parameters(_ref)` | inputs: test signals and test factors with their bindings; outputs: observed signals and KPI variables with their measurement points |
| Test Design | `test_design`, `varies_attribute` | the four parts of step 5 as text: method, protocol, evaluation, variation and runs, with the factors (step 3) and KPIs (step 4) they use |
| Initial system state | `initial_state` | operating point at the start of a run, from the baseline and the fixed factors |
| Evolution of system state and test signals | `state_evolution` | the times and values of the protocol's events, by their labels: how test signals and factors change during a run (profile, steps) |
| Other parameters | `other_parameters` | fixed signals and fixed factors, with values; the model version for an AI controller |
| Temporal resolution | `temporal_resolution` | at least as fine as the fastest relevant update rate of a bound signal (sampling at that rate or faster) and fine enough for every KPI's time aggregation; state both |
| Source of uncertainty | `uncertainty_sources(_ref)` | nuisance factors (their VAs or uncertainty factors) and the control function's limitations |
| Suspension / Stopping criteria | `stopping_criteria` | (a) when a run is invalid or interrupted: validity rules, safety limits of the SuT and of the TS-SC (constraints of step 6); (b) when enough runs have been done: the required quality is reached, or the budget is used |

Every factor, KPI variable and signal binding is grounded in the TS-SC (step 7). Version `1.0` (test design). Recommend status `draft` as long as an open question or an assumed value could still change a factor, a KPI or a limit, and `settled` only when none could; the user decides.

*Done:* every field is filled, deferred with a reason, or marked not applicable.
