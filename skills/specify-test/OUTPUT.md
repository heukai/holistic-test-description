# Output: files, field mapping, checks

Write the files in the user's working directory, next to the inputs. Update the two export files in place, after the user confirms; keep a copy of each as `*.bak` the first time. Use the session's labels (`F1`, `KPI1`, `S:<name>`, `CR1`, `K1`) in all files.

Worked example: [`examples/`](examples/), LightDimmer TS3 completed without lab constraints, from `grill-test-case`'s LightDimmer export. Read it before writing; it is the pattern for every file below.

| File | Content | Format |
|---|---|---|
| `<ID>.test-description.json` | the TS completed; an ES seed when an RI-SC was used (`LAB.md`) | HTD-O test-description schema **0.2** |
| `<ID>.configurations.jsonld` | plus the TS-SC and, from a generator's E-SC candidate, the E-SC | SCM-O JSON-LD, context as in `grill-test-case`'s `EXPORT.md` |
| `<ID>.<TS>.test-system-requirements.json` | the requirements (step 6); with lab constraints also the requirement profile or topology request | `specify-test/test-system-requirements` 0.1-draft (`TEST-SYSTEM.md`) |
| `<ID>.<TS>.doe.<study>.json` | one per study: the test design as a configuration of the ERIGrid DoE toolbox | the toolbox's configuration format (`DOE.md`) |
| `<ID>.<TS>.factors.json` | what the toolbox has no place for: links to the Test Specification, signals, recorded nuisances, protocol with its profiles, preparatory checks, KPI definitions and their evaluation, result quality | `specify-test/factors` 0.5-draft (below) |
| `<ID>.<TS>.run-map.json` | only when the user's own simulator is at hand and the test is to run on it: which parameter sets which setting | `specify-test/run-map` 0.1-draft (below) |
| `<ID>.<TS>.test-specification.md` | the summary for people | Markdown (below) |

`<TS>` is the TS's local label (`TS2`).

## The test description

Change only the TS node being completed, and add its ES seed. Everything else stays the same, `created` included: it records when the Test Case was written. Put this session in the TS's `description`, e.g. "Completed with the specify-test agent skill from the seed of <date>". The agent is not an author.

HTD-O 0.2 has no structured slots for factors, KPI definitions or signal bindings. They go as text, and the structured form goes in `factors.json`.

- **TS node** (`STEPS.md` step 8 gives the field table): `status` `draft` (or `settled` once the user settles it), `version` `1.0`. Keep `test_case`, `qualifies`, `contributes_to`, `prerequisite_for`, `precedes`, `target_measures` and `varies_attribute` from the seed, unless the session changed the VAs varied.
  - `test_system`: one line naming the TS-SC (and the candidate's signature, when a generator proposed it); `test_system_ref` → the TS-SC container.
  - `input_parameters`: one entry per test signal and test factor, `"F1: heat demand at ss4, 10–50 kW, 5 levels"`; `input_parameters_ref` → the TS-SC terminals or components they act on.
  - `output_parameters`: one entry per observed signal and KPI variable; `output_parameters_ref` → their measurement points in the TS-SC.
  - `test_design`: four paragraphs, *Method*, *Test protocol* (one line per event: label, what happens, relevance for the evaluation), *Evaluation* (one line per KPI: period, runs used, result over runs, scope, uncertainty, decision; then one per criterion: what may be concluded and what not), *Variation and runs* (the factors, then the studies: question, sampling strategy, samples, baseline, planned repetitions). End with `Structured form:` and the names of the DoE configurations and of `<ID>.<TS>.factors.json`.
  - `uncertainty_sources`: nuisance factors and control function limitations as text; `uncertainty_sources_ref` → their VA or `htd:UncertaintyFactor` ids.
  - `initial_state`, `state_evolution`, `other_parameters`, `temporal_resolution`, `stopping_criteria`, `rationale` as in step 8.
  - A field deferred: leave it out and list it, with its reason, in the TS's `description`. A field not applicable: `"not applicable: <reason>"`.
- **ES seed** (with an RI-SC only, `LAB.md`): append to `experiment_specifications` one node `<p>:ES<n>` (`<TS label>.ES1`, numbered after existing ones): `status` `seed`, `version` `0.1`, `test_specification` → the TS, `research_infrastructure` (the lab, as text) and `research_infrastructure_ref` → the RI-SC, `setup` (text) and `setup_ref` → the E-SC container (from an E-SC candidate only), `setup_uncertainties` from the RI components' limits that touch a KPI. Leave the rest to the Experiment Specification.
- **Prefixes**: add every prefix a new `_ref` uses (e.g. the RI-SC's).
- **Test Case version**: do not change it. Its maturity is the Test Case's own (rule H15 judges the Test Case, not the TS).

## The configurations

Add, do not rewrite. Follow `grill-test-case`'s `EXPORT.md` for the node patterns (*TS-SC* and *E-SC*, which apply here in forward planning too).

- **TS-SC**: an artefact `<p>:<TS>-SC` (`htd:SpecificSystemConfigurationArtifact`, `scType` `htd:TS-SC`, `conformsToGSC` → the TC-GSC artefact) with a figure (`TS-SC: <TS>`) and a container `<p>:<TS>-SC-graph` (`configurationLevel` `scm:Specific`, `containerSCType` `htd:TS-SC`, `containerConformsTo` → the TC-GSC container). One component per role instance (`TEST-SYSTEM.md` step 7), ids `<p>:<TS>.ssN`, each `fillsRole` → `<p>:ssN`, with terminals and connection points like the TC-GSC.
- **E-SC** (from a generator's E-SC candidate, `LAB.md`): an artefact `<p>:<TS>-ESC` and container `<p>:<TS>-ESC-graph` (`scType` `htd:E-SC`, `configurationLevel` `scm:Specific`, `allocatedFrom` → the RI-SC), the candidate's components as nodes of this E-SC, each `allocatedFrom` → its RI-SC object (`LAB.md`), plus one `scm:Realization` per realising component, and RI components typed also `scm:InterfacingComponent` with their job in `description`. Put the candidate's signature in the artefact's `description`.
- Do not copy the RI-SC into the file. Refer to it by its id, and add its prefix to the context.

## `factors.json`

The companion of the DoE configurations. A range, a distribution, a level, a sampling strategy or a baseline value is **only** in the configuration (`DOE.md`), never here; `doe` names the parameter it belongs to. The one exception is a value that follows from other factors (`values`, below): the configuration holds one of its rows, and the table wins. The format is this skill's own, and provisional until HTD-O and SCM-O settle how factors and KPI definitions are written (open decisions D1 and `definition_ref` of the spec).

```json
{
  "format": "specify-test/factors",
  "format_version": "0.5-draft",
  "test_description": "DHSub.test-description.json",
  "test_specification": "dh:TS2",
  "test_system_ref": "dh:TS2-SC-graph",
  "purpose": {"pois": ["dh:PoI1"], "kinds": ["characterization"], "criteria": ["dh:TCR1"]},
  "method": "steady-state characterization over demand and ambient temperature; no standard applies",
  "protocols": [
    {"id": "steady-point", "kind": "event-driven", "events": [
      {"label": "start", "when": "0", "what": "demand and ambient temperature set for the run", "relevance": "preparation: reach the steady state"},
      {"label": "warm", "when": "after start: T_supply_meas (dh:TS2.ss3.t1) above 60 degC for 1 min", "what": "hot water has arrived", "relevance": "guards steady: a cold system is steady too"},
      {"label": "steady", "when": "after warm: T_supply_meas (dh:TS2.ss3.t1) changes by less than 0.2 K over 10 min", "what": "recording starts", "relevance": "KPI1 is calculated from here; never reached: run invalid"},
      {"label": "end", "when": "steady + 1 h", "what": "recording ends", "relevance": "end of the KPI1 period"}]}
  ],
  "studies": [
    {"config": "DHSub.TS2.doe.demand.json", "protocol": "steady-point", "question": "how the supply temperature depends on demand and ambient temperature",
     "criteria": ["dh:TCR1"], "baseline": "nominal demand, 30 kW", "repetitions": 3}
  ],
  "signals": [
    {"name": "S:valve_pos_set", "direction": "out", "unit": "%", "range": [0, 100], "update_rate": "10 s",
     "bound_to": "dh:TS2.ss2.t2", "classes": ["observed"], "source": "control function form, section 7", "provenance": "stated_in_source"},
    {"name": "S:Kp", "direction": "in", "unit": "1", "follows": "F3", "update_rate": "static",
     "bound_to": "dh:TS2.ss1", "classes": ["fixed"], "source": "control function form, section 6", "provenance": "stated_in_source"}
  ],
  "factors": [
    {"id": "F1", "doe": "ss4_consumer.demand_kw", "varies_attribute": "dh:VA2", "quantity": "heat demand", "unit": "kW", "where": "dh:TS2.ss4.t1",
     "role": "test", "controllability": "controllable", "provenance": "stated_in_source"},
    {"id": "F2", "doe": "ss5_ambient.temperature_degc", "varies_attribute": "dh:VA3", "quantity": "ambient temperature", "unit": "degC", "where": "dh:TS2.ss5",
     "role": "test", "controllability": "controllable", "provenance": "assumed"},
    {"id": "F3", "doe": "ss1_controller.Kp", "varies_attribute": null, "signal": "S:Kp", "quantity": "controller gain", "unit": "1", "where": "dh:TS2.ss1",
     "role": "fixed", "controllability": "controllable", "provenance": "stated_in_source"},
    {"id": "F4", "doe": null, "varies_attribute": "dh:VA4", "quantity": "supply voltage", "unit": "V", "where": "dh:TS2.ss7.t1",
     "role": "nuisance", "controllability": "uncontrollable", "handling": "record", "expected": "normal(230, 5) V", "provenance": "stated_in_source"}
  ],
  "kpis": [
    {"id": "KPI1", "doe": "supply_temperature_deviation_k", "target_metric": "dh:TM1", "expression": "T_supply_meas - T_supply_set",
     "variables": {"T_supply_meas": {"at": "dh:TS2.ss3.t1", "unit": "degC"}, "T_supply_set": {"at": "S:T_supply_set", "unit": "degC"}},
     "over_time": "RMS", "period": ["steady", "end"], "unit": "K", "direction": "lower_is_better", "quality_attribute": ["dh:QA1"],
     "evaluation": {"runs_used": "valid runs", "over_runs": "mean of the repetitions; quadratic model over demand and ambient temperature",
                    "scope": {"separate": ["F1", "F2"], "across": ["F4"], "fixed": ["F3"]}, "uncertainty": "95 % CI over the repetitions, for the mean",
                    "decision": "characterized; no smallest difference named"}}
  ],
  "conclusions": [
    {"criterion": "dh:TCR1", "decided_by": ["KPI1"], "rule": "single KPI", "may_conclude": "deviation over demand and ambient temperature, with its uncertainty",
     "not_concluded": "other controller gains, transients"}
  ],
  "result_quality": {"confidence": 0.95, "precision": {"KPI1": "0.2 K"},
                     "validity": [{"name": "energy balance error", "limit": "1 %", "effect": "run invalid", "then": "do not use the run, nor its partner in a pair"}]},
  "open": []
}
```

The keys above, plus `test_case_change_requests` and `preparation` when there are any, are the whole format, at every depth, with the optional keys named below. Text that has no key goes in a `note` on the item it belongs to. A `note` is for people: a number that a script needs has a key, and data written as text inside a `note` is an error. `open` lists the open questions that could change a study, a factor or a KPI, and designs that the toolbox cannot express. Other uncertainty sources go in the test description (`uncertainty_sources`).

**Protocols**: `method` states the test method, or the standard it follows with its clause. Each protocol has an `id`, a `kind` (`event-driven`, `time-driven`, `static`) and `events` with `label`, `when`, `what` and `relevance`, in order. `when` is one time, a delay or a condition (`STEPS.md`), as text in one of these forms wherever one fits, so that a script can read it: `43200 s`; `steady + 600 s`; `after start: <signal> > 60 degC for 60 s`; `after warm: <signal> changes < 0.2 K over 600 s`. Other text is allowed where none fits (an operator's action). A `static` one has an `assumption`: why the order of the runs does not matter. Every study names its `protocol`. A step's time, value or duration that a study varies is named by its factor (`F1`), not by a number.

- `profiles`: how set values change during a run, each with an `id`, `columns` (the first is `time_s`; the others name the `<entity>.<parameter>`, or the terminal, that is set), `rows`, and `between_rows` (`hold` or `linear`). A cell is a number, or the `<entity>.<parameter>` that holds the value in the configuration: `[[0, "ss4_consumer.base_kw"], [43200, "ss4_consumer.high_kw"]]`. A row takes effect at its `time_s`.
- `periods`: named parts of a run, when a KPI has a value for each of several (one per load step): `{"id": "demand_up", "from": "demand up", "to": "demand down"}`, or `{"id": "low", "of": ["demand_down", "night"]}` for parts that are taken together. A period holds the samples after its first event, up to and including its last. A change of state is the value at the last event minus the value at the first.

**Preparation** (optional): what is done before the main runs, once: a re-check of controller gains, set-points found from a rule, a calibration. A list of `id` (`PR1`), `question`, `settings` (the parameters that differ from the baseline), `how` (a list of lines: what is run, what is calculated), `accept` (a list of `quantity`, `given` (the condition, when there are several), `range`, `unit`), `if_not_accepted` (stop, or what else) and `sets` (the parameters whose values it confirms or finds). A value found here is frozen before the first main run.

**Evaluation**: every KPI has a `period` (two event labels, one for a moment, or `{"each": [<period ids>]}` for one value per named period, with `doe` a list in the same order; `combine`, `sum` or `max` or `min`, says how the parts of an `of` period are put together) and an `evaluation` with `runs_used`, `over_runs` (the named method; pseudocode as a list of lines), `scope` (`compared`, `separate`, `across`, `fixed`: factor ids, every factor once), `uncertainty` and `decision`. `uncertainty` says over what it is taken (repetitions, samples, runs, model values) and whether it is that of one run or of a mean. `comparable_if` (for a paired KPI): the condition both partners meet to be compared like for like; the result names the partner that does not. `conclusions` has one entry per criterion the TS qualifies or contributes to: `decided_by`, `rule`, `may_conclude`, `not_concluded`.

**Studies**: `config` is the configuration's file name, or `null` when the study has no numeric factor, in any kind of test (then `note` describes its runs). `paired_with` names the other configuration, or a list of them. `repetitions` (planned; the Experiment Specification fixes them) is a number or `{"min", "max"}` (without `max` when it is open); `stop_rule` (text) when repetitions end, and which runs get fewer or more than the others. `blocks` (text) says what is grouped or kept together, with the random seeds of each repetition. `copies` maps a run that is identical to another to the one that is really run (`{"run_01": "run_00"}`). `per_repetition` lists the values that change with the repetition (`{"ss4_consumer.random_seed": [1, 2, 3]}`), the same in every run. `initial_state` what differs between studies. `note` holds what a reader needs beside this: extra readings of the results, the main assumptions of the estimate of what the runs test.

**Factors**
- `doe` is `<entity>.<parameter>` in the configurations, or a list (a step's `initial` and `final`; a random input's parameters); `null` for a nuisance that is only recorded. For alternatives that are separate studies, `studies` maps each configuration to its alternative, and `doe` names the parameter that differs, if there is one. A factor that is varied in one study and constant in others has both: `doe` names the parameter, and `studies` gives its value in the studies that hold it. An alternative that is one run of a study is named in words (`"the pump, in the run with flow 100 % to 0"`). Two VAs in one factor (net load) are two entries with the same `doe`, each with its own `sets`.
- `sets` explains a factor that sets several parameters: `{"rating_kw": "100 * scale", "volume_m3": "100 * scale"}`, or changes the value before the run (a rounding rule: `{"size": "floor(size + 0.5)"}`); `codes` explains numbers that stand for names: `{"1": "local", "2": "remote", "3": "end user"}`.
- `values` is a table for a parameter that follows from others by no simple formula (a set-point per flow and outdoor temperature): `given` (the parameters that select the row), `set` (the parameters it sets) and `rows` (the given values, then the set values). A script applies it to every run after the toolbox has made the recipes. Every combination that the studies run has a row; `null` in a set column leaves that parameter as it is.
- A `nuisance` has a `handling`: `record`, `block`, `randomise`, or a list of them. When the simulation draws it, `doe` lists its parameters. When it is only recorded, `expected` gives its range or distribution as text, or `"as it occurs"`.
- `varies_attribute` is one VA or a list. It is `null` for a held parameter that is no VA (no change request), and for a factor varied without a VA (a gap in the Test Case). That factor, and one whose VA does not allow what the study does (an uncontrollable VA that is set, unless the VA itself says that it is set in simulation; other levels), also has `test_case_change_request` → an entry of `test_case_change_requests` (`id`, `change`, `reason`).
- `provenance` is `stated_in_source`, `assumed` or `usat` (with `uncertainty_factor`, its id). When parts differ, write `assumed` and add `provenance_note` (`"nominal stated, range assumed"`).
- `signal` names the signal or signals (a list) that carry the factor.

**Signals** have a `direction` (`in`, `out`, `internal`), `classes` (`test signal`, `observed`, `fixed`, `internal`), a `source` and a `provenance` (`CONTROL-FUNCTION.md`). A signal set by a factor (fixed or varied) may have `follows` with the id of its factor, or a `value` when it is in no configuration; the others have a `range`, either `[min, max]` or `{"names": […]}`: what the signal can take, not the range a study varies. An unbound signal has a `reason`.

**KPIs**: `doe` is the name in `target_metrics`, a list when there is one per consumer or line, `null` for a text-only one. `direction` as in `STEPS.md` step 4 (`higher_is_better`, `lower_is_better`, `target`, `none`, `pass_fail`). `constants` gives each constant of the expression its value and unit (`{"rho": {"value": 992.2, "unit": "kg/m3"}}`). `limit` (for `pass_fail`: the condition, as text), `inconclusive_zone` (`[from, to]` in the unit that the limit is stated in; for a two-sided limit, the absolute deviation) and `not_applicable` (when the KPI is undefined in a run, and how that run counts) only where step 5 set them.

**Result quality**: `confidence` is a fraction, or `null` when none is claimed; `precision`, per KPI, the largest half-width of the confidence interval, as text with its unit; `accuracy`, per KPI, the measurement uncertainty it needs; `validity` the rules that make a run or window unusable or stop it early, each with `name`, `limit` (text, or `null` when it is only reported), `effect` (`run invalid`, `values not used`, `repeat` or `mark`) and `then`. A `mark` also has `on_decision`: what it does to the outcome (a heater at its limit: the shortfall counts, and the conclusion names the heater, not the controller). A mark without a consequence is a remark: leave it out of the rules.

**Links**: `where`, `bound_to`, KPI variables and `quality_attribute` take one value or a list. A KPI variable is the id alone, or `{"at": <id>, "unit": …}`: give the unit whenever the expression has constants or converts units. Every `where` and every KPI variable resolves to a TS-SC object or a signal in `signals`, or to a result of another Test Specification, written `<TS id>: <quantity>` (a baseline from a prerequisite TS).

## `run-map.json`

The Test Specification names no tool, so what ties it to one simulator is a file of its own, for the Experiment Specification. Write it only when the user has the simulator at hand and wants the test to run on it; read the names from its files, never guess them. When the simulator or its files are internal, tell the user that this file is too.

```json
{
  "format": "specify-test/run-map",
  "format_version": "0.1-draft",
  "test_specification": "dh:TS2",
  "simulator": {"name": "the user's network model", "version": "1.4", "base_file": "models/substation.yaml"},
  "parameters": {
    "ss4_consumer.demand_kw": {"targets": ["consumer.demand_w"], "factor": 1000},
    "ss1_controller.enabled": {"targets": ["controller.type"], "codes": {"1": "pid", "0": "none"}}
  },
  "fixed": {"solver.kind": "dynamic"},
  "inputs": [{"profile": "demand", "columns": {"time_s": "time_s", "ss4_consumer.demand_kw": "consumer_demand_kw"}, "time_shift_s": 10,
              "reason": "the simulator applies a value at time t to the step that ends at t"}],
  "record": {"T_supply_meas": {"from": "supply_temp", "unit": "degC"}, "P_heater": {"from": "heater_power", "unit": "kW"}}
}
```

- `parameters`: every parameter of the configurations, with the settings it sets, and a `factor` or `codes` where the simulator uses another unit or name. The duration and the time step are `basic_conf.end` and `basic_conf.step_size`; the recipes that the toolbox writes hold them at the top level, without `basic_conf`. One that sets nothing (a level that a profile uses) has empty `targets` and a `note`.
- `fixed`: settings that no parameter covers. All others stay as in `base_file`.
- `record`: every KPI variable, with its unit **in the simulator**. When it differs from the unit in `factors.json`, the script converts it.

## The Markdown summary

`<ID>.<TS>.test-specification.md`, in the style of `grill-test-case`'s output:
1. the Test Specification field table (`STEPS.md` step 8), with the TS-SC figure under *Specific Test System*;
2. the signal binding, factor and KPI tables; then the test design: the method, the event table, the evaluation table with the conclusion per criterion, and the study table;
3. the candidate comparison, with the chosen candidate and every rejection reason (when a generator ran);
4. **Open questions**, **Test Case change requests**, **Notes for other Test Specifications** (a condition another TS must share, e.g. the same held supply as its baseline; never a change to that TS), and **Experiment-level notes** (lab, equipment, measurement precision, data storage) for the Experiment Specification.

## Checks

Install HTD-O's tooling with `pip install "htd-o[schema] @ git+https://github.com/ERIGrid2/holistic-test-description.git#subdirectory=HTD-O"` (in a checkout of the repository, `pip install "./HTD-O[schema]"`). If pip or the network is not available, skip to check 4.

1. `python -m htdo.description to-rdf <ID>.test-description.json -o <ID>.ttl`: the description validates against the HTD-O JSON Schema and converts.
2. `python -m htdo.validate <ID>.ttl`: HTD-O rules H01–H19. H11–H14 matter most here: the TS still earns its place, its prerequisites are explicit, and no two TSs share test object, test system and approach (H14). H12 warns about every TS that is only a prerequisite (a test-bed characterization, `TS0`): that is expected; report it as such. Delete the `.ttl` afterwards, unless the user wants it.
3. With SCM-O's tooling, where available (not part of this repository): `python -m scmo.htd_alignment validate <ID>.ttl <ID>.configurations.jsonld --scm core,domains,gsc,realisation,htd`. It adds G12 (`fillsRole`), H10 (the TS-SC against the TS) and R01–R04 (the allocation). With an E-SC, pass the RI-SC file too: without it, V03 reports the RI-SC as missing.
4. Skill-level checks, always:
   - both export files parse (the configurations as JSON-LD), and every `_ref` and id link resolves;
   - every factor's `where` and every KPI variable is grounded in a TS-SC object;
   - every study names a protocol, every `period` names events of it, every factor in a `scope` exists, and every criterion has an entry in `conclusions`;
   - every DoE configuration passes the check of `DOE.md`; every parameter in a `variations_dict` and every `target_metrics` name has its entry in `factors.json`, and every test factor is varied in a study;
   - every named period uses events of the protocol, every condition that the studies run has a row in `values`, every `mark` has its `on_decision`, and no `note` holds data for a script;
   - every control function signal is bound or has a reason;
   - every test system requirement is met by the TS-SC, and every role, signal, test factor and target measure is in some item's `covers`;
   - nothing outside the completed TS, its ES seed and the added configurations changed (compare with the `.bak` copies).

5. **A dry run from the files**, when a run map was written: a short script that reads all its settings from the files, and nothing from the conversation, builds every run, and simulates two or three of them, shortened if possible (one per alternative, and the most extreme one). It shows what no other check does: a missing number, a wrong unit, a validity limit below the simulator's own rounding that would reject every run. Fix the files, not the script. Its results are trials: they do not go into the evaluation, and the rules do not change because of what they show without the user's say.

Fix every violation. Report the warnings that remain and why, and say which checks ran.
