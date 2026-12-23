# Studies in the terms of the DoE toolbox

The test design is written as configurations of the ERIGrid 2.0 toolbox for Design of Experiments and Sensitivity Analysis (https://github.com/ERIGrid2/toolbox_doe_sa, `toolbox_start.py --config <file>`). A factor states its **range, distribution or levels**; the **sampling strategy** (`doe_type`) defines the combinations. Never write a run list or a table of combinations.

One configuration file is one **study**: one question, one strategy, one set of factors. A TS has one study or a few.

## Factor forms

| Form | In `variations_dict` | Use for |
|---|---|---|
| range | `[min, max]` | a quantity between two bounds; with `extreme_points` and `OAT`, the two bounds are the levels |
| distribution | `{"type": "norm", "mean": m, "stdvs": s}` | a normally distributed input that the test **sets** (a simulation input) |
| levels | `{"type": "discrete", "set": [a, b, c]}` | exactly three whole numbers, one such factor per study |

- Write bounds with a decimal point (`[20.0, 100.0]`): `extreme_points` fails on whole-number bounds.
- Fractional levels are cut to whole numbers without a warning. Change the unit (75, 100, 125 % instead of 0.75, 1.0, 1.25).
- Only **numbers** can vary. An on/off setting is `[0.0, 1.0]` with `extreme_points`. Named alternatives (bulb types, measurement sources, seasons) are separate studies. Never put them in a range as codes: the numbers have no order, and most strategies sample between them.
- **Three levels of a quantity**, fractions included, also come from `OAT`: the baseline, min and max.
- **Parameters that move together** are one factor: a `scale` or size parameter that sets them all, explained in `factors.json`.
- **A step during the run** is an entity with `initial`, `final` and `time`; vary `final`. For the steps back, vary `initial` as well. A step of a TS-SC object is an entity of its own, `ssN_<name>_step`.
- **Disturbances of one kind in two directions** can share a factor (net load: consumption positive, generation negative), if the Test Case judges them alike.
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

For `sobol` and `sobol_indices`, take N as a power of two. Start from the purpose:

| Purpose | Usual strategy |
|---|---|
| verification at the limits of a specification | `extreme_points`, or `OAT` when disturbances may not be combined |
| characterization of a dependency | `sobol` with `add_extreme_points` |
| characterization of the effect of something (with / without) | two paired studies (below), or the switch as a factor in `extreme_points` |
| which influence matters | `OAT` or `extreme_points` first, then `sobol_indices` |
| validation | one study per scenario; most user studies have no numeric factor and need no configuration |

Recommend a strategy with its number of runs and one alternative; the user decides.

## Several studies

Split a TS into studies when the factors cannot be combined, need different strategies, start from different operating points, or answer different questions.

**The criteria decide the number of studies, not the wish for few.** When a criterion or QA asks for a result under each of several conditions (per season, per bulb type, per measurement source), the study is written once per condition, with the same factors. Before leaving a combination out, name the criterion that loses by it and let the user decide. Name each after its question (`supply-steps`, `led`).

**Paired studies** (two or more) compare alternatives on the same points: identical `variations_dict`, `doe_type`, `samples` and `seed`, and only `entities_parameters` differs (controller enabled or not, bulb type). Run *n* of one then has the same factor values as run *n* of the other. Name the pair in `factors.json`. The same random inputs in both runs of a pair are a `random_seed` in the baseline. With `OAT`, one of the pair may vary additional factors (settings that only exist when the controller is enabled): put the shared factors first, and their runs still correspond. With a random strategy (`LHS`, `sobol_indices`, `fast`, `distribution_and_discrete`), equal points need the `seed`, which the public toolbox ignores: say so, and prefer `sobol`, `extreme_points` or `OAT` for pairs.

## What the toolbox has no place for

Repetitions, run order and blocks, units, limits and verdict rules, nuisance factors that are only recorded, and the links to the Test Specification. They are in `factors.json`. When a design cannot be expressed (four levels, two factors with levels, excluded combinations), first look for a study that answers the same question in the toolbox's terms. If there is none, say so to the user and record it under `open`. Never invent a `doe_type`.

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
- **Two levels only**: entity, then parameter.
- **`target_metrics`** has one number per run for each name, ending in its unit. A KPI per consumer or line has a name for each (`voltage_min_ss3a_pu`), or one for the worst case if that is how it is judged. For a `pass_fail` KPI, take the quantity that is compared with the limit (`settled_voltage_deviation_perc`), because pass or fail cannot be analysed. Text-only target measures are left out.
- **`basic_conf`**: `end` and `step_size` in seconds: the duration of a run, warm-up included, and the temporal resolution. Leave them out when runs have no fixed duration. A warm-up that is not evaluated is `evaluation_start` in seconds.
- **Random inputs that a simulation draws itself** (an hourly profile with noise) are an entity with their parameters (`mean`, `stdvs`, `interval_s`, `random_seed`), not a factor of the study.
- `samples`, `add_extreme_points` and `seed` only for the strategies that use them; `OAT` and `extreme_points` use none.
- Ranges are what the TS needs. Clipping them to a facility's limits, and the real parameter names of a simulator, come with the Experiment Specification.

**Check every configuration** with the toolbox where it can be installed: run `toolbox_start.py --config` in an empty folder that has an `output/` folder, and compare the number of recipes with the table above. If a baseline lies on a bound, `OAT` repeats the baseline run: move the baseline or accept it, and say so. Delete what it wrote. Otherwise check the forms and names by the rules here, and say that the toolbox did not run.
