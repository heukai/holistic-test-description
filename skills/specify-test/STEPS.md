# Steps, frontiers, tables

Sources: the ERIGrid HTD guideline (`Guidelines/ERIGrid_Holistic_Test_Description_and_Procedure_Guideline_wUncertainty.pdf`, Test Specification section) and the Test Specification part of `Templates/ERIGrid2_Test_Description_Template.docx`, in https://github.com/ERIGrid2/holistic-test-description. Steps 6 and 7 are in `TEST-SYSTEM.md`.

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
- its target measures with their QAs;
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

A signal can be both test signal and observed (a setpoint that is also logged): give both classes. An output not bound to any role needs a stated reason: unused in this TS, or internal. When the OuI contains its own actuator (a transformer with its tap changer), bind the output to the OuI itself: it is observed if it can be read from outside, else internal.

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

For each of the TS's target measures, write a **KPI definition draft**:

- **Expression** over grounded variables: observed signals, terminal quantities, factor values. Name each variable and where it is measured.
- **Aggregation over time** within a run (mean, max, RMS, integral, time above a limit, settling time…), with the window.
- **Aggregation over runs** (mean with confidence interval, quantile, worst case…).
- **Unit** and **direction**: `higher_is_better`, `lower_is_better`, `target` (with the target value), `none` for a characterization metric, which quantifies without better or worse, or `pass_fail` for a verification check that each run passes or fails. A `pass_fail` KPI has a condition as its expression (`off if Phi <= 1 % of Phi(100 %)`), unit `1`, and over runs the share of runs that must pass (`all runs pass`, or a minimum share).
- **Verdict rules** of a `pass_fail` KPI, where they apply:
  - *Near the limit*: when the measurement uncertainty matters, an **inconclusive zone** around the limit. An inconclusive run does not count as passed.
  - *Not applicable*: how a run counts when the KPI is undefined in it (an operation time when the limits were never left). Report how many conditions really tested the criterion.
  - *A limit that a correct system could fail* (the QA leaves out a delay the test system has): record a change request, judge by the QA as it stands, and mark the results it affects.
- **Quality attribute**: the QA of this metric stays on the metric. A KPI can refer to a constraint's margin (e.g. distance to the return temperature limit).

Propose a standard form where one exists (IEC, EN or grid-code definitions, or the control function's own objective). A **rating on a scale** (Likert, ordinal scores) gets a KPI definition too: the questionnaire items as the expression, one rating per item and occasion over time, and an ordinal aggregation over runs (median, IQR, counts per group), never a mean of ranks unless the user asks. Mark a target measure **text-only**, with its reason, only when no expression is possible yet (free-text answers, a measure the Test Case leaves undefined).

KPI table, printed every round from step 4 on:

| KPI | For TM | Expression | Over time | Over runs | Unit | Direction | QA |
|---|---|---|---|---|---|---|---|
| KPI1 | TM1 Supply temperature deviation | `T_supply_meas − T_supply_set` | RMS over each 1 h window | mean, 95 % CI | K | lower_is_better | QA1: ≤ 2 K (stated) |
| KPI2 | TM2 Return temperature | `T_return_meas` | mean over run | max over runs | °C | lower_is_better | QA2: result quality only |

A figure that only says whether a run is usable (the share of steps without a solution, an energy balance error) is a **validity figure**, not a KPI: state what happens to the run or window it flags, in both runs of a pair.

*Done:* every target measure has a KPI definition or is marked text-only with a reason; every KPI variable is grounded.

## 5. Test design

Write the design as one or a few **studies** in the terms of the DoE toolbox (`DOE.md`). The factors have ranges, distributions or levels; the sampling strategy defines the combinations. Settle for each study:

- **Question**: the criteria and target measures it serves.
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

- **Result quality**, from the QAs: confidence level, repetitions per run, minimum number of scenarios or users (validation end criterion), and the accuracy a metric needs. When a QA says "repeat until", settle the rule: when to stop, the most repetitions the budget allows, and what is reported if the limit is still missed.

Study table, printed every round from step 5 on:

| Study | Question | Varied (form) | `doe_type`, samples | Runs × repetitions | Baseline | Paired with |
|---|---|---|---|---|---|---|
| `demand` | TCR1: supply temperature over demand and ambient | F1 [10, 50] kW, F2 [−10, 25] °C | `sobol`, 8, with extreme points | 12 × 3 | nominal demand, 30 kW | — |

When the user asks for particular combinations, find the strategy or the split into studies that gives them. What the toolbox cannot express is an open point, not a run list.

*Done:* every test factor is varied in at least one study, or its alternatives are studies of their own; every criterion gets a result for each condition it asks for, from runs that really test it, or the user has accepted the gap; every study has a strategy that accepts its factor forms, and the baseline and result quality are stated.

## 8. Complete the Test Specification

Fill every template field, after step 7. Field table, printed in this step and in *Done*:

| TS field | Slot (`OUTPUT.md`) | Content |
|---|---|---|
| Reference to Test Case | `test_case`, `qualifies`, `contributes_to`, `prerequisite_for` | unchanged from the seed |
| Title of Test | `name` | the seed's subject, sharpened if the steps changed it |
| Test Rationale | `rationale` | why this TS exists in the Qualification Strategy, plus, when the generator proposed candidates, the chosen one and why |
| Specific Test System | `test_system`, `test_system_ref` | the TS-SC: figure and container (step 7) |
| Target measures | `target_measures` | unchanged; KPI definitions in `test_design` |
| Input and output parameters | `input_parameters(_ref)`, `output_parameters(_ref)` | inputs: test signals and test factors with their bindings; outputs: observed signals and KPI variables with their measurement points |
| Test Design | `test_design`, `varies_attribute` | factors (step 3), KPI definitions (step 4), studies (step 5), as text |
| Initial system state | `initial_state` | operating point at the start of a run, from the baseline and the fixed factors |
| Evolution of system state and test signals | `state_evolution` | how test signals and factors change during a run (profile, steps), from steps 2–3 |
| Other parameters | `other_parameters` | fixed signals and fixed factors, with values; the model version for an AI controller |
| Temporal resolution | `temporal_resolution` | at least as fine as the fastest relevant update rate of a bound signal (sampling at that rate or faster) and fine enough for every KPI's time aggregation; state both |
| Source of uncertainty | `uncertainty_sources(_ref)` | nuisance factors (their VAs or uncertainty factors) and the control function's limitations |
| Suspension / Stopping criteria | `stopping_criteria` | QA thresholds that end a run, safety limits of the SuT and of the TS-SC (constraints of step 6), the result-quality end criterion |

Every factor, KPI variable and signal binding is grounded in the TS-SC (step 7). Version `1.0` (test design). Recommend status `draft` as long as an open question or an assumed value could still change a factor, a KPI or a limit, and `settled` only when none could; the user decides.

*Done:* every field is filled, deferred with a reason, or marked not applicable.
