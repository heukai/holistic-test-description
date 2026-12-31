# Studies in the terms of the DoE toolbox

Part d) of the test design (`STEPS.md` step 5), the variation and the runs, is written as configurations of the ERIGrid 2.0 toolbox for Design of Experiments and Sensitivity Analysis (https://github.com/ERIGrid2/toolbox_doe_sa, `toolbox_start.py --config <file>`). A factor states its **range, distribution or levels**; the **sampling strategy** (`doe_type`) defines the combinations. Never write a run list or a table of combinations.

One configuration file is one **study**: one question, one strategy, one set of factors. A TS has one study or a few.

## Factor forms

| Form | In `variations_dict` | Use for |
|---|---|---|
| range | `[min, max]` | a quantity between two bounds; with `extreme_points` and `OAT`, the two bounds are the levels |
| distribution | `{"type": "norm", "mean": m, "stdvs": s}` | a normally distributed input that the test **sets** (a simulation input) |
| levels | `{"type": "discrete", "set": [a, b, c]}` | only with `distribution_and_discrete`: exactly three whole numbers, and exactly one such factor per study: two are accepted without a warning, but always change together. The other strategies stop with an error (`KeyError`) |

- Write bounds with a decimal point (`[20.0, 100.0]`): `extreme_points` fails on whole-number bounds.
- A plain list of three values (`[0.0, 1.0, 2.0]`) is not a factor form: the public toolbox takes the first two as min and max and never runs the third, without a warning.
- Fractional levels are cut to whole numbers without a warning. Change the unit (75, 100, 125 % instead of 0.75, 1.0, 1.25).
- Only **numbers** can vary. An on/off setting is `[0.0, 1.0]` with `extreme_points`. Named alternatives (bulb types, measurement sources, seasons) are separate studies. Do not propose them as codes in a range: the numbers have no order, and most strategies sample between them. See *When the user wants it differently*.
- **Three levels of a quantity**, fractions included, also come from `OAT`: the baseline, min and max.
- **Parameters that move together** are one factor: a `scale` or size parameter that sets them all, explained in `factors.json`.
- **A step during the run** is an entity with `initial`, `final` and `time`; vary `final`. For the steps back, vary `initial` as well. A step of a TS-SC object is an entity of its own, `ssN_<name>_step`.
- **A step across the nominal value** (an inlet temperature from 18 to 26 °C, and from 22 to 14 °C, around 20 °C): with `initial` and `final` as ranges, the corners include steps that stay on one side. Vary `initial` and the distance of the end value on the other side (`end_deviation_k`), and give the end value under `sets` in `factors.json`. Or vary a signed `step_k` and its midpoint `mid_degc`: equal steps in both directions.
- **Disturbances of one kind in two directions** can share a factor (net load: consumption positive, generation negative), if the Test Case judges them alike. The entity that sets several objects is named after them (`ss3_ss6_setpoints`).
- A **time profile** is an entity with a reference to its data and a `scale`; vary the `scale`.
- A nuisance that is only **recorded** is not in the configuration. It is in `factors.json`.

## Sampling strategies

| `doe_type` | Combinations | Runs (k factors, N samples) | Factor forms | Analysis | Choose it for |
|---|---|---|---|---|---|
| `extreme_points` | every combination of min and max | 2^k | range | ANOVA | corner cases of a verification; screening of up to about 4 factors; a factor with two levels |
| `OAT` | the baseline, then each factor alone at min and at max | 1 + 2k | range | effect against the baseline | one disturbance or change at a time; screening of many factors |
| `sobol` | evenly spread over the ranges; `add_extreme_points` adds all corners | N (+ 2^k) | range | meta-model | how a result depends on one to three factors |
| `LHS` | spread over the distributions | N | distribution | meta-model | behaviour under uncertain inputs |
| `sobol_indices` | variance-based design | N (k + 2) | range, distribution | Sobol indices | which factor explains most of the variation |
| `fast` | variance-based design | N k, N > 64 | range, distribution | FAST | the same, with many factors |
| `distribution_and_discrete` | the sampled points, once per level | 3 N | one factor with levels, the others range or distribution | none in the toolbox | three settings compared under the same uncertain inputs |

For `sobol` and `sobol_indices`, N is always a power of two: versions of the toolbox differ, and some round other numbers up, which changes the number of runs and the budget. Another number that runs without an error here is no proof. The first `sobol` point is the middle of all ranges: for a range from −x to +x that is a run without a change, so say whether it is run, or copied from an undisturbed one. Start from the purpose:

| Purpose | Usual strategy |
|---|---|
| verification at the limits of a specification | `extreme_points`, or `OAT` when disturbances may not be combined |
| characterization of a dependency | `sobol` with `add_extreme_points` |
| characterization of the effect of something (with / without) | two paired studies (below), or the switch as a factor in `extreme_points` |
| which of a few factors matters most, and whether one depends on another | `sobol` with `add_extreme_points`: the corners show combined effects, the points between them curved ones. `OAT` cannot show either |
| screening of many factors | `OAT` or `extreme_points` first, then `sobol_indices` or `fast` for the shares of variation |
| validation | one study per scenario; most user studies have no numeric factor and need no configuration |

**Enough runs, and the right ones, for a fit.** When the evaluation is a fit (a regression, a meta-model), the runs have to support it. A quadratic model needs at least three levels of every factor in it, and runs in which the factors change together: `extreme_points` alone has two levels, and `OAT` never changes two factors at once, so for two or more factors it supports only a linear model. It has (k + 1)(k + 2) / 2 coefficients: 3, 6, 10 or 15 for one to four factors. It fits badly for a minimum, a maximum or a share of time: compare it with simulated runs that were left out, and report those KPIs at the simulated points if it misses them. Plan at least twice as many different points (repetitions do not count: each point enters once, with the mean of its repetitions), counted **per condition** when the results are fitted separately (per season, per type). Judge the fit by its error at points it has not seen (each left out in turn), not by R², which can be near 1 while new points are missed by more than the effect of interest. The points span the range that the conclusion is about: nothing is concluded outside it. The nominal case is usually not among the points of `sobol`: say so, and whether its result is read from the meta-model or gets a run of its own.

**Do the runs test the criterion?** A run can pass without testing anything: the limits are never left, the actuator is already at its end position, or ends there and so cannot show an overshoot, the effect is smaller than the measurement uncertainty. Estimate this for the runs of each study, with a rough calculation or the user's knowledge, and say which assumptions it rests on. Compare the margin with the measurement uncertainty and the tolerance of the set values: a limit left by less than these is not reliably left. Report per study and condition how many runs test each criterion, against the *Runs used* and *Scope* of the evaluation table. When there are few, change the ranges, the start values or the operating point before adding runs, or add a study in a condition where the effect can show. When a change to serve one criterion stops testing another, say so **before** writing the files, and offer the spare budget for it.

**Can the equipment take it?** For a hardware test, compare the extremes that the test objects see during the run (not only the settled values) with what they and their protection allow. Ask for these limits when they are not known, and settle when a run is stopped to stay inside them.

**How is the start state reached?** With a dead band, hysteresis or storage, the same settings can settle in different states. Then give a start procedure, and check the state before the disturbance.

**Budget.** Before recommending, know the time per run (ask whether the user's figure includes the warm-up), the runs in parallel and the total time. Compute what fits, repetitions included, and check a budget the user states. Runs that are identical, because a factor has no effect in the reference, are simulated once and copied.

**Fewer repetitions than a QA asks for.** When the budget is too small, offer both ways: fewer conditions with all repetitions, or fewer repetitions where the result is not critical. The second needs a Test Case change request, and until it is accepted the results of those studies are marked as below the required result quality.

**One extra condition** (a nominal case, a single small step): a study with `config: null` and its values in the `note`, or `sobol` with 1 sample on a narrow range around the value. The baseline run of `OAT` is an undisturbed run: say how often it is done, and that it does not count for the verdict.

Recommend a strategy with its number of runs and one alternative, and say what each cannot show; the user decides.

## Several studies

Split a TS into studies when the factors cannot be combined, need different strategies, start from different operating points, or answer different questions.

**The criteria decide the number of studies, not the wish for few.** When a criterion or QA asks for a result under each of several conditions (per season, per bulb type, per measurement source), the study is written once per condition, with the same factors. Before leaving a combination out, name the criterion that loses by it and let the user decide. Name each after its question (`supply-steps`, `led`). When the user finds the files too many: the files of a paired set are one design, to be reviewed once, and differ only in the named parameter.

**One value that depends on two factors** (a set-point per flow and outdoor temperature) cannot be expressed in a study that varies both. Either split the study per condition, with the value in each baseline, or keep one study and put the table under `values` in `factors.json`.

**Paired studies** (two or more) compare alternatives on the same points: identical `variations_dict`, `doe_type`, `samples` and `seed`, and only `entities_parameters` differs (controller enabled or not, bulb type). Run *n* of one then has the same factor values as run *n* of the other. Name the pair in `factors.json`. The same random inputs in both runs of a pair are a `random_seed` in the baseline. With `OAT`, one of the pair may vary additional factors (settings that only exist when the controller is enabled): put the shared factors first, and their runs still correspond. With a random strategy (`LHS`, `sobol_indices`, `fast`, `distribution_and_discrete`), equal points need the `seed`, which the public toolbox ignores: say so, and prefer `sobol`, `extreme_points` or `OAT` for pairs.

## When the user wants it differently

The design is the user's decision. Try their version in the toolbox, say plainly which criterion it leaves unanswered or what it costs, and offer the nearest version that works. If it answers the criteria, write it, and record what it needs outside the toolbox in the study's `note`.

- **Alternatives as a range of codes, rounded in the user's script**: possible, if the script rounds before the run, by the same stated rule in every paired study (with the case of exactly .5, which `sobol` does produce: use `floor(x + 0.5)`, because Python's `round()` turns 2.5 into 2), and the results are analysed with the rounded value, separately for each alternative. Costs: the runs are shared out unevenly over the alternatives, so N has to grow: count the runs of each after rounding, and compare the smallest number with *Enough runs*; the middle ones get no corners; they are not compared at the same points; the configuration is wrong without the script.
- **Three alternatives as levels** in `distribution_and_discrete`: every point runs with each of them, but the points are random, there are no corners, and the toolbox has no analysis for it.
- **Four or more specific values** of a quantity (the sizes on sale; this also leaves fewer different reference runs to simulate): a range that the user's script sets to the nearest allowed value before the run, by a stated rule for the halfway points, and with the analysis on the set value; or a range whose results are read from the meta-model at those values, with its error at left-out points; or one `extreme_points` study per two values, which shows no curve between them.
- **"The best" setting**, when the KPIs have direction `none`: ask for which aim, and report it per aim as an extra reading of the results. A best value at a bound means "at or beyond" it. The KPIs do not change.

## What the toolbox has no place for

Repetitions, copies, run order and blocks, load profiles, preparatory checks, values that depend on two factors, units, limits and verdict rules, nuisance factors that are only recorded, and the links to the Test Specification. They are in `factors.json`. When a design cannot be expressed (four levels, two factors with levels, excluded combinations), first look for a study that answers the same question in the toolbox's terms. If there is none, say so to the user and record it under `open`. Never invent a `doe_type`.

## The configuration file

`<ID>.<TS>.doe.<study>.json`:

```json
{
  "doe_type": "sobol",
  "samples": 8,
  "seed": 42,
  "add_extreme_points": true,
  "skip_simulation": false,
  "plots": true, "show_plots": false, "dpi": 300, "format": "png",
  "folder_figures": "output/figures",
  "basic_conf": {
    "ID": "00",
    "scenario_name": "DHSub_TS2_demand",
    "folder_temp_files": "output/DHSub_TS2_demand",
    "summary_filename": "runs_summary",
    "end": 86400,
    "step_size": 10
  },
  "entities_parameters": {
    "ss1_controller": {"enabled": 1, "Kp": 1.2},
    "ss4_consumer": {"demand_kw": 30.0},
    "ss5_ambient": {"temperature_degc": 5.0}
  },
  "variations_dict": {
    "ss4_consumer": {"demand_kw": [10.0, 50.0]},
    "ss5_ambient": {"temperature_degc": [-10.0, 25.0]}
  },
  "target_metrics": ["supply_temperature_deviation_k", "return_temperature_degc"]
}
```

- **`entities_parameters`** is the baseline: one entity per TS-SC object (`ssN_<name>`, or `ssNa_<name>` for an instance), with its parameters and their nominal values. Fixed factors are here too. Parameter names end in their unit.
- **`variations_dict`** has the same entities and parameters; each varied parameter also has a baseline value inside its range.
- **Two levels only**: entity, then parameter. A baseline value may be text (a profile's file or data set, a season's name); a varied one is a number.
- **`target_metrics`** has one number per run for each name, ending in its unit. A KPI per consumer or line has a name for each (`voltage_min_ss3a_pu`), or one for the worst case if that is how it is judged. For a `pass_fail` KPI, take the quantity that is compared with the limit (`settled_voltage_deviation_perc`), because pass or fail cannot be analysed. Text-only target measures are left out.
- **`basic_conf`**: `end` and `step_size` in seconds: the duration of a run, warm-up included, and the temporal resolution. Leave them out when runs have no fixed duration. A part at the start that is not evaluated (a warm-up, or the recording before a disturbance) is `evaluation_start` in seconds.
- **Random inputs that a simulation draws itself** (an hourly profile with noise) are an entity with their parameters (`mean`, `stdvs`, `interval_s`, `random_seed`), not a factor of the study. Independent inputs have different seeds; how the seeds change with each repetition is in `blocks`.
- `samples`, `add_extreme_points` and `seed` only for the strategies that use them; `OAT` and `extreme_points` use none.
- Ranges are what the TS needs. Clipping them to a facility's limits, and the real parameter names of a simulator, come with the Experiment Specification. When the user's simulator is at hand and the test is to run on it, the names go in the run map (`OUTPUT.md`), not here.

**Check every configuration** with the toolbox where it can be installed: run `toolbox_start.py --config` in an empty folder that has an `output/` folder, and compare the number of recipes with the table above. If a baseline lies on a bound, `OAT` repeats the baseline run: move the baseline, or accept it, say so, and list the repeats under `copies` in `factors.json`. The evaluation counts each different run once. Delete what it wrote. The same trial is allowed for a draft, before the user confirms. Otherwise check the forms and names by the rules here, and say that the toolbox did not run.
