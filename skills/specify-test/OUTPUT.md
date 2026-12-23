# Output: files, field mapping, checks

Write the files in the user's working directory, next to the inputs. Update the two export files in place, after the user confirms; keep a copy of each as `*.bak` the first time. Use the session's labels (`F1`, `KPI1`, `S:<name>`, `CR1`, `K1`) in all files.

Worked example: [`examples/`](examples/), LightDimmer TS3 completed without lab constraints, from `grill-test-case`'s LightDimmer export. Read it before writing; it is the pattern for every file below.

| File | Content | Format |
|---|---|---|
| `<ID>.test-description.json` | the TS completed; an ES seed when an RI-SC was used (`LAB.md`) | HTD-O test-description schema **0.2** |
| `<ID>.configurations.jsonld` | plus the TS-SC and, from a generator's E-SC candidate, the E-SC | SCM-O JSON-LD, context as in `grill-test-case`'s `EXPORT.md` |
| `<ID>.<TS>.test-system-requirements.json` | the requirements (step 6); with lab constraints also the requirement profile or topology request | `specify-test/test-system-requirements` 0.1-draft (`TEST-SYSTEM.md`) |
| `<ID>.<TS>.factors.json` | factors, KPI definitions, design intent: the input of the DoE mapping tool | `specify-test/factors` 0.1-draft (below) |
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
- **E-SC** (from a generator's E-SC candidate, `LAB.md`): an artefact `<p>:<TS>-ESC` and container `<p>:<TS>-ESC-graph` (`scType` `htd:E-SC`, `configurationLevel` `scm:Specific`, `allocatedFrom` → the RI-SC), the candidate's components as the generator wrote them, plus one `scm:Realization` per realising component, and RI components typed also `scm:InterfacingComponent` with their job in `description`. Put the candidate's signature in the artefact's `description`.
- Do not copy the RI-SC into the file. Refer to it by its id, and add its prefix to the context.

## `factors.json`

The input the DoE mapping tool needs: variability, KPIs and purpose, grounded in the TS-SC. It is provisional until HTD-O and SCM-O settle how factors and KPI definitions are written (open decisions D1 and `definition_ref` of the spec). If the tool profile names the DoE mapping tool's own input format, write that too, and list any gaps between the two in `open`.

```json
{
  "format": "specify-test/factors",
  "format_version": "0.1-draft",
  "test_description": "DHSub.test-description.json",
  "test_specification": "dh:TS2",
  "test_system_ref": "dh:TS2-SC-graph",
  "purpose": {"pois": ["dh:PoI1"], "kinds": ["verification"], "criteria": ["dh:TCR1"]},
  "signals": [
    {"name": "S:valve_pos_set", "direction": "out", "unit": "%", "range": [0, 100], "update_rate": "10 s",
     "bound_to": "dh:TS2.ss2.t2", "classes": ["test signal", "observed"]}
  ],
  "factors": [
    {"id": "F1", "varies_attribute": "dh:VA2", "variable": {"quantity": "heat demand", "unit": "kW", "where": "dh:TS2.ss4.t1"},
     "role": "test", "controllability": "controllable", "levels": [10, 20, 30, 40, 50], "provenance": "stated_in_source"},
    {"id": "F2", "varies_attribute": "dh:VA3", "variable": {"quantity": "ambient temperature", "unit": "degC", "where": "dh:TS2.ss5"},
     "role": "nuisance", "controllability": "uncontrollable", "range": [-10, 25], "handling": "record", "provenance": "assumed"},
    {"id": "F3", "signal": "S:Kp", "variable": {"quantity": "controller gain", "unit": "1", "where": "dh:TS2.ss1"},
     "role": "fixed", "controllability": "controllable", "value": 1.2, "provenance": "stated_in_source"}
  ],
  "kpis": [
    {"id": "KPI1", "target_metric": "dh:TM1", "expression": "T_supply_meas - T_supply_set",
     "variables": {"T_supply_meas": "dh:TS2.ss3.t1", "T_supply_set": "S:T_supply_set"},
     "over_time": "RMS over each 1 h window", "over_runs": "mean, 95 % CI", "unit": "K",
     "direction": "lower_is_better", "quality_attribute": "dh:QA1"}
  ],
  "design": {"method_family": "boundary and corner cases", "baseline": "nominal demand, 30 kW",
             "result_quality": {"confidence": 0.95, "repetitions": 3}},
  "open": []
}
```

The keys above, plus `test_case_change_requests` when there are any, are the whole format: put nothing else at the top level. Uncertainty sources go in the test description (`uncertainty_sources`), not here; a nuisance factor already carries its handling.

Rules: a fixed factor that is no VA (a held parameter) has `varies_attribute` `null` and no change request. A factor varied without a VA (a gap in the Test Case) has `varies_attribute` `null` and `test_case_change_request` → an entry of `test_case_change_requests` (`id`, `change`, `reason`). A signal records its `source` and `provenance` (`CONTROL-FUNCTION.md`), and an unbound signal its `reason`. A factor has exactly one of `levels`, `range`, `distribution` (text, e.g. `"normal(30, 5) kW"`) or `value`. A `nuisance` has a `handling`. Every `where` and every KPI variable resolves to a TS-SC object or a signal in `signals`, or to a result of another Test Specification, written `<TS id>: <quantity>` (a baseline from a prerequisite TS). `provenance` is `stated_in_source`, `assumed` or `usat`; with `usat`, add `uncertainty_factor` with its id.

## The Markdown summary

`<ID>.<TS>.test-specification.md`, in the style of `grill-test-case`'s output:
1. the Test Specification field table (`STEPS.md` step 8), with the TS-SC figure under *Specific Test System*;
2. the signal binding, factor and KPI tables;
3. the candidate comparison, with the chosen candidate and every rejection reason (when a generator ran);
4. **Open questions**, **Test Case change requests**, **Notes for other Test Specifications** (a condition another TS must share, e.g. the same held supply as its baseline; never a change to that TS), and **Experiment-level notes** (lab, equipment, measurement precision, data storage) for the Experiment Specification.

## Checks

Install HTD-O's tooling with `pip install "htd-o[schema] @ git+https://github.com/ERIGrid2/holistic-test-description.git#subdirectory=HTD-O"` (in a checkout of the repository, `pip install "./HTD-O[schema]"`). If pip or the network is not available, skip to check 4.

1. `python -m htdo.description to-rdf <ID>.test-description.json -o <ID>.ttl`: the description validates against the HTD-O JSON Schema and converts.
2. `python -m htdo.validate <ID>.ttl`: HTD-O rules H01–H19. H11–H14 matter most here: the TS still earns its place, its prerequisites are explicit, and no two TSs share test object, test system and approach (H14).
3. With SCM-O's tooling, where available (not part of this repository): `python -m scmo.htd_alignment validate <ID>.ttl <ID>.configurations.jsonld --scm core,domains,gsc,realisation,htd`. It adds G12 (`fillsRole`), H10 (the TS-SC against the TS) and R01–R04 (the allocation).
4. Skill-level checks, always:
   - both export files parse (the configurations as JSON-LD), and every `_ref` and id link resolves;
   - every factor's `where` and every KPI variable is grounded in a TS-SC object;
   - every control function signal is bound or has a reason;
   - every test system requirement is met by the TS-SC, and every role, signal, test factor and target measure is in some item's `covers`;
   - nothing outside the completed TS, its ES seed and the added configurations changed (compare with the `.bak` copies).

Fix every violation. Report the warnings that remain and why, and say which checks ran.
