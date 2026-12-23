# Output: files, field mapping, checks

Write the files in the user's working directory, next to the inputs. Update the two export files in place, after the user confirms; keep a copy of each as `*.bak` the first time. Use the session's labels (`F1`, `KPI1`, `S:<name>`, `CR1`, `K1`) in all files.

Worked example: [`examples/`](examples/), LightDimmer TS3 completed without lab constraints, from `grill-test-case`'s LightDimmer export. Read it before writing; it is the pattern for every file below.

| File | Content | Format |
|---|---|---|
| `<ID>.test-description.json` | the TS completed; an ES seed when an RI-SC was used (`LAB.md`) | HTD-O test-description schema **0.2** |
| `<ID>.configurations.jsonld` | plus the TS-SC and, from a generator's E-SC candidate, the E-SC | SCM-O JSON-LD, context as in `grill-test-case`'s `EXPORT.md` |
| `<ID>.<TS>.test-system-requirements.json` | the requirements (step 6); with lab constraints also the requirement profile or topology request | `specify-test/test-system-requirements` 0.1-draft (`TEST-SYSTEM.md`) |
| `<ID>.<TS>.factors.json` | factors, KPI definitions, design intent: the input of the DoE mapping tool | `specify-test/factors` 0.2-draft (below) |
| `<ID>.<TS>.test-specification.md` | the summary for people | Markdown (below) |

`<TS>` is the TS's local label (`TS2`).

## The test description

Change only the TS node being completed, and add its ES seed. Everything else stays the same, `created` included: it records when the Test Case was written. Put this session in the TS's `description`, e.g. "Completed with the specify-test agent skill from the seed of <date>". The agent is not an author.

HTD-O 0.2 has no structured slots for factors, KPI definitions or signal bindings. They go as text, and the structured form goes in `factors.json`.

- **TS node** (`STEPS.md` step 8 gives the field table): `status` `draft` (or `settled` once the user settles it), `version` `1.0`. Keep `test_case`, `qualifies`, `contributes_to`, `prerequisite_for`, `precedes`, `target_measures` and `varies_attribute` from the seed, unless the session changed the VAs varied.
  - `test_system`: one line naming the TS-SC (and the candidate's signature, when a generator proposed it); `test_system_ref` → the TS-SC container.
  - `input_parameters`: one entry per test signal and test factor, `"F1: heat demand at ss4, 10–50 kW, 5 levels"`; `input_parameters_ref` → the TS-SC terminals or components they act on.
  - `output_parameters`: one entry per observed signal and KPI variable; `output_parameters_ref` → their measurement points in the TS-SC.
  - `test_design`: three paragraphs, *Factors* (the factor table as lines), *KPIs* (one line per KPI with expression, aggregations, unit, direction), *Design intent* (method family, baseline, result quality). End with `Structured form: <ID>.<TS>.factors.json`.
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

The input the DoE mapping tool needs: variability, KPIs and purpose, grounded in the TS-SC. It is provisional until HTD-O and SCM-O settle how factors and KPI definitions are written (open decisions D1 and `definition_ref` of the spec). If the tool profile names the DoE mapping tool's own input format, write that too, and list any gaps between the two in `open`.

```json
{
  "format": "specify-test/factors",
  "format_version": "0.2-draft",
  "test_description": "DHSub.test-description.json",
  "test_specification": "dh:TS2",
  "test_system_ref": "dh:TS2-SC-graph",
  "purpose": {"pois": ["dh:PoI1"], "kinds": ["verification"], "criteria": ["dh:TCR1"]},
  "signals": [
    {"name": "S:valve_pos_set", "direction": "out", "unit": "%", "range": [0, 100], "update_rate": "10 s",
     "bound_to": "dh:TS2.ss2.t2", "classes": ["test signal", "observed"], "source": "control function form, section 7", "provenance": "stated_in_source"},
    {"name": "S:Kp", "direction": "in", "unit": "1", "value": 1.2, "update_rate": "static",
     "bound_to": "dh:TS2.ss1", "classes": ["fixed"], "source": "control function form, section 6", "provenance": "stated_in_source"}
  ],
  "factors": [
    {"id": "F1", "varies_attribute": "dh:VA2", "variable": {"quantity": "heat demand step", "unit": "kW", "where": ["dh:TS2.ss4a.t1", "dh:TS2.ss4b.t1"]},
     "role": "test", "controllability": "controllable", "levels": [{"from": 30, "to": 50}, {"from": 30, "to": 10}], "provenance": "assumed"},
    {"id": "F2", "varies_attribute": "dh:VA4", "variable": {"quantity": "storage size: volume and charging power, moved together", "where": "dh:TS2.ss6"},
     "role": "test", "controllability": "controllable",
     "levels": [{"set": {"volume_m3": 1, "power_kW": 10}}, {"set": {"volume_m3": 2, "power_kW": 20}}], "nominal": 0, "provenance": "assumed"},
    {"id": "F3", "varies_attribute": "dh:VA3", "variable": {"quantity": "ambient temperature", "unit": "degC", "where": "dh:TS2.ss5"},
     "role": "nuisance", "controllability": "uncontrollable", "range": [-10, 25], "handling": ["block", "record"], "provenance": "stated_in_source"},
    {"id": "F4", "varies_attribute": null, "signal": "S:Kp", "variable": {"quantity": "controller gain", "unit": "1", "where": "dh:TS2.ss1"},
     "role": "fixed", "controllability": "controllable", "value": 1.2, "provenance": "stated_in_source"}
  ],
  "kpis": [
    {"id": "KPI1", "target_metric": "dh:TM1", "expression": "abs(T_supply_meas - T_supply_set) <= 2 K",
     "variables": {"T_supply_meas": "dh:TS2.ss3.t1", "T_supply_set": "S:T_supply_set"},
     "over_time": "mean over 10 min, starting 30 min after the step", "over_runs": "all runs pass", "unit": "1",
     "direction": "pass_fail", "inconclusive_zone": [1.8, 2.2], "quality_attribute": ["dh:QA1"]}
  ],
  "design": {"method_family": "boundary and corner cases", "baseline": "nominal demand, 30 kW",
             "held_during_step": {"F1": {"F2": "nominal"}},
             "result_quality": {"confidence": null, "repetitions": {"min": 3}},
             "validity": [{"name": "energy balance error", "limit": "1 %", "then": "do not use the run"}]},
  "open": []
}
```

The keys above, plus `test_case_change_requests` when there are any, are the whole format, at every depth, with the optional keys named below. Text that has no key goes in a `note` on the factor, signal, KPI or `design` it belongs to. `open` lists the open questions that could change something in this file. Uncertainty sources go in the test description (`uncertainty_sources`), not here; a nuisance factor already carries its handling.

**Factors**
- A factor has exactly one of `levels`, `range`, `distribution` or `value`.
- A **level** is a number, a name, a transition `{"from": …, "to": …}`, or a set of coupled values `{"set": {"<parameter>_<unit>": …}}`. Never write a transition or a set as text: a tool reads this file.
- `nominal` is the index (from 0) of the nominal level; leave it out when there is none.
- `range` is for bounds only; as soon as a profile or a shape is known, use `distribution` and give the bounds in it.
- `distribution` is text: a distribution (`"normal(30, 5) kW"`), a profile with its random part and how often it is drawn, or `"as it occurs"` when its size is not known.
- A `nuisance` has a `handling`: `record`, `block`, `randomise`, or a list of them.
- `varies_attribute` is `null` for a held parameter that is no VA (no change request), and for a factor varied without a VA (a gap in the Test Case), which also has `test_case_change_request` → an entry of `test_case_change_requests` (`id`, `change`, `reason`).
- `provenance` is `stated_in_source`, `assumed` or `usat` (with `uncertainty_factor`, its id). When parts differ in provenance (levels, or the shape and the drawing interval of a distribution), write `assumed` and add `provenance_note` (`"nominal stated, others assumed"`).
- `signal` names the signal or signals (a list) that carry the factor, for a test factor as well as a held parameter. Both then have the same provenance.

**Signals** have a `direction` (`in`, `out`, `internal`), `classes` (`test signal`, `observed`, `fixed`, `internal`), a `source` and a `provenance` (`CONTROL-FUNCTION.md`). A fixed signal has a `value`, or `follows` with the id of the factor that sets it; the others have a `range`, either `[min, max]` or `{"names": […]}`. An unbound signal has a `reason`.

**KPIs** have a `name` when two serve the same target metric, and a `direction` as in `STEPS.md` step 4 (`higher_is_better`, `lower_is_better`, `target`, `none`, `pass_fail`). `inconclusive_zone` (in the unit of the limit in the expression; for a two-sided limit, the absolute deviation) and `not_applicable` (text: when the KPI is undefined in a run, and how that run counts) only where step 4 set them.

**Design**
- `held_during_step`: for each factor whose levels are transitions or events (a loss), the values of the other factors, in their unit or `"nominal"`. When they differ per level, key them by the level's index first. Leave it out when no factor steps.
- `layout`: only a run layout the user gave, as text, to be checked by the DoE tools.
- `result_quality`: `confidence` a fraction (`0.95`), or `null` when none is claimed; `repetitions` a number or `{"min", "max"}`; `precision`, per KPI, the largest half-width of the confidence interval, as text with its unit. Pass limits are not here: they are in the KPI's expression.
- `validity`: the rules that make a run or a window unusable, each with `name`, `limit` (text, or `null` when it is only reported) and `then`.

**Links**: `where`, `bound_to`, KPI variables and `quality_attribute` take one value or a list. Every `where` and every KPI variable resolves to a TS-SC object or a signal in `signals`, or to a result of another Test Specification, written `<TS id>: <quantity>` (a baseline from a prerequisite TS).

## The Markdown summary

`<ID>.<TS>.test-specification.md`, in the style of `grill-test-case`'s output:
1. the Test Specification field table (`STEPS.md` step 8), with the TS-SC figure under *Specific Test System*;
2. the signal binding, factor and KPI tables;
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
   - every control function signal is bound or has a reason;
   - every test system requirement is met by the TS-SC, and every role, signal, test factor and target measure is in some item's `covers`;
   - nothing outside the completed TS, its ES seed and the added configurations changed (compare with the `.bak` copies).

Fix every violation. Report the warnings that remain and why, and say which checks ran.
