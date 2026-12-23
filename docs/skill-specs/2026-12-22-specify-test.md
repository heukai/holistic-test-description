# `specify-test`: the Test Specification skill (design spec)

Status: DRAFT 1, 2026-12-22; owner decisions of 2026-12-23 in §11, which take precedence over §3, §4 and §8 where they differ. A first draft of the skill is in `skills/specify-test/`. Builds on: the skill-chain outline and the topology generator integration plan of the grill-test-case work (2026-12-02), and the SCM-O v0.3 plan (tool integration, batch experiments, KPIs). Tool and lab names are generic here; the concrete tools are configured outside this repository.

## 1. Purpose

`specify-test` takes one Test Specification seed from a `grill-test-case` export and turns it into a complete Test Specification:
- a concrete test system (a TS-SC), chosen from candidates that the topology generator finds in a research infrastructure;
- the control function's signals bound to that test system;
- the concrete factors (variables, ranges or levels) and the design intent;
- KPI definitions for the target metrics;
- the template fields of the Test Specification.

It is interactive, in the same round-based style as `grill-test-case`: rounds, a frontier of open questions, a recommended answer for each. It runs in its own agent and reads files, not the first skill's conversation.

## 2. Position in the chain

```
grill-test-case ─► specify-test (A) ─► topology generator ─► specify-test (B) ─► DoE mapping / test plan ─► runs, records
 TD + TC-GSC        topology request,      E-SC / TS-SC              select, complete     study file,
 (JSON, JSON-LD)    factor & KPI drafts    candidates, allocated     the TS               run table
                                           from the RI-SC
```

- **Topology generator**: enumerates feasible networks in an RI-SC generation (e.g. a lab's district-heating topology) with stable signatures and valve plans. Input: the RI-SC generation, a generic container or an allocated E-SC skeleton, and the constraints of both. Output: specific E-SC or TS-SC candidates `allocatedFrom` the generation.
- **DoE** (a mapping tool and a test-plan tool): the mapping tool turns variability, KPIs and purpose plus the selected network into a study file (factors with ranges clipped to facility limits or taken from history, method by purpose, baseline, provenance); the test-plan tool runs a DoE engine (e.g. the ERIGrid DoE toolbox) and writes the run table.
- Consequence for the earlier outline: allocation lives in the topology generator, and range clipping, method choice and run generation in the DoE tools. The former third skill (`ground-experiment`) shrinks to what these tools do not cover (§9).

## 3. Inputs

| Input | Required | Format |
|---|---|---|
| Test description | yes | `<ID>.test-description.json` (HTD-O test-description schema 0.2), from `grill-test-case` |
| Configurations | yes | `<ID>.configurations.jsonld` (SCM-O, TC-GSC sketch and region) |
| Which TS to complete | yes | a TS id, or ask when several are seeds |
| Control function description | when the OuI is a controller (also AI-based) | SCM-O `scm:ControlFunction` (inputs, outputs, parameters with unit, range, update rate; objective; limitations); else the ERIGrid2 Control Function template, read into the same structure |
| Research infrastructure | optional | an **RI-SC** generation (a specific lab) or an **RI-GSC** (lab types) |
| USAT analysis | optional | screened uncertainty factors (`htd:UncertaintyFactor`) |

Mode by research infrastructure input:

| RI input | What the skill can do |
|---|---|
| RI-SC | full: topology request, generator run, selection, TS-SC from the selected candidate |
| RI-GSC only | topology request as a **requirement profile** (to choose or ask a lab); no generator run (the generator needs a generation); test system stays a cut of the TC-GSC |
| none | TS completion without a TS-SC; the requirement profile is still written |

## 4. Steps

Each step is one or more rounds. A step is done when its completion criterion holds and the user has confirmed.

1. **Read and check.** Validate the inputs (HTD-O schema and rules where `htdo` is available). Show the TS seed, the criteria it qualifies or contributes to, its target measures and the variability attributes it varies.
   *Done:* the seed and its context are shown; validation findings are listed.
2. **Signals.** For a controller OuI, bind each control function input and output to a TC-GSC role (where it is measured or acted on) and classify it: **test signal** (driven or disturbed by the test), **observed** (feeds a target metric), **fixed** (held at a value), **internal**.
   *Done:* every input has a source role, every output an actuated role or a stated reason to ignore it.
3. **Factors.** Turn the TC's variability attributes (the factor space) into the TS's concrete factors: the varied variable (grounded in a role's attribute, a terminal or a control function variable), range, levels or distribution, controllability, provenance (stated, assumed, from USAT). Uncontrollable attributes become nuisance factors with a handling (record, block, randomise).
   *Done:* every VA the TS varies has a factor or a reason why not; every factor has a range or levels.
4. **Targets and KPIs.** For each target measure, a KPI definition draft: expression over grounded variables, aggregation over time and over runs, unit, direction (higher or lower is better). Quality attributes stay on the metric; a KPI can reference a constraint's margin.
   *Done:* every target measure has a definition or is marked text-only with a reason.
5. **Design intent.** Method family by PoI kind (characterization: space-filling or variance-based; verification: boundary and corner cases; validation: scenario-based), baseline, required result quality from the QAs (confidence, repetitions). Range clipping and run generation are left to the DoE tools.
   *Done:* method family, baseline and result-quality requirement are stated.
6. **Topology request** (RI-SC or RI-GSC mode). Write the request from steps 2–5 and the TC-GSC:
   - roles from the TC-GSC with multiplicities, OuI flag, required types and ratings;
   - required couplings per domain and allowed shapes;
   - constraints as SCM-O constraints: inherent and functional limits, evaluative ones from QAs;
   - observability: what must be measurable where, for each target measure;
   - actuation: an actuatable object for each control function output and each controllable factor (valve, setpoint);
   - diversity: what should differ between candidates; count; size budget;
   - the RI-SC generation and the experiment window.
   *Done:* every role, signal, factor and target measure is covered by a request item.
7. **Generator run and selection** (RI-SC mode). Run the topology generator if it is available, else hand over the request and wait for its candidates. Filter: SCM-O validation (including `fillsRole`, G12, and H10 on the derived TS-SC), every request item met. Rank by test relevance: the OuI's influence on the target measures, reachable factor ranges, budget, nuisance elements. Show the top 2–3 with a comparison; the user chooses.
   *Done:* one candidate chosen; the others' rejection reasons recorded.
8. **Complete the Test Specification.** `test_system_ref` → the TS-SC (derived from the chosen E-SC by lifting where the generator returns E-SCs: one TS-SC object per role group, `fillsRole` → TC-GSC role, `conformsTo` the TC-GSC); signal bindings; input and output parameters from step 2; `test_design` text from steps 3–5; initial state, state evolution; temporal resolution below the fastest relevant update rate; uncertainty sources from the nuisance factors and the control function's limitations; stopping criteria from QA thresholds and safety limits; `rationale` naming the chosen candidate. Version `1.0` (test design), status `draft` until the user settles it.
   *Done:* every Test Specification field is filled, deferred with a reason, or not applicable.

For an AI-based controller, steps 3 and 4 add: the operating envelope of its training data (in- and out-of-distribution scenarios as factors), nondeterminism (repetitions in the result quality), the model version as a fixed parameter, and a check that test scenarios are not in its training data.

## 5. Outputs

| File | Content | Status of the format |
|---|---|---|
| `<ID>.test-description.json` | the TS completed (fields as in §4 step 8); an ES seed for the chosen E-SC (`setup_ref`, status `seed`) | HTD-O 0.2: factors, design and KPI definitions go as text in `test_design`, `input_parameters` etc. until HTD-O 0.3 adds structured slots |
| `<ID>.configurations.jsonld` | plus the TS-SC and the chosen E-SC (`allocatedFrom` the RI-SC generation) | SCM-O 0.2, context from `scmo.contexts` |
| `<ID>.<TS>.topology-request.json` | the request of step 6 | to agree with the generator (§8) |
| `<ID>.<TS>.factors.json` | structured factors, KPI definition drafts, design intent: the input the DoE mapping tool needs | provisional until D1 and `definition_ref` (§8) |

The Markdown summary for people follows the first skill's style: TS-SC figure, signal binding table, factor table, KPI table, candidate comparison.

## 6. Checks

- HTD-O: `htdo-description to-rdf` and `htdo-validate` on the updated test description (H11–H14 matter here).
- SCM-O: `scmo.htd_alignment validate` on description plus configurations, with `core, domains, gsc, realisation` (G12 for `fillsRole`, H10, R01–R04 for the allocation).
- Skill-level: every factor grounded in an object of the TS-SC, every KPI variable grounded, every control function signal bound.

## 7. Boundaries

- No allocation search (topology generator), no range clipping or run generation (DoE tools), no execution or records.
- Lab-specific material (lab models, internal tool names, test-configuration examples) stays out of the public skill and its examples. The skill names the tools by role ("topology generator", "DoE mapping") and takes their adapters from a configuration or a private profile.

## 8. Dependencies and open decisions

| # | Item | Owner | Blocks |
|---|---|---|---|
| 1 | **D1**: format of factors and run-table changes; how a TS factor refers to a TC variability attribute | HTD-O + SCM-O | structured `factors.json`, step 3 output |
| 2 | **`definition_ref`** on `htd:TargetMetric` and the KPI definition form (SCM-O expression + aggregation + metadata) | HTD-O 0.3, SCM-O | structured step 4 output |
| 3 | Topology generator interface: request format, candidate format (E-SC or TS-SC; signatures; valve plans) | tool side + this skill | steps 6–7 as automation (until then: hand-over files) |
| 4 | DoE mapping tool input format (test config: variability, KPIs, purpose) and whether `factors.json` can be it | tool side | hand-over to DoE |
| 5 | Control function input when only the Word template exists: read into `scm:ControlFunction` here, or require SCM-O's form | owner | step 2 |
| 6 | AI controller terms (training envelope, model version) in HTD-O or a profile | HTD-O | step 3–4 for AI OuIs (text until then) |
| 7 | Where the skill lives: next to `grill-test-case` in the public HTD repository (generic, examples anonymised) or in a private profile with the tool adapters | owner | packaging |
| 8 | Fixture: a private end-to-end district-heating lab case, plus a public anonymised example | owner | acceptance |

## 9. What remains of the third skill

With the topology generator and the DoE tools in place, `ground-experiment` reduces to: setup uncertainties and equipment precision from the RI-SC, test-bed characterization needs (`RI.x → TS0.OuI`), and the Experiment Specification fields that the tools do not write. Whether that is a skill of its own or a final step of `specify-test` is open; decide after the first end-to-end run.

## 10. Acceptance

On a district-heating lab case (private fixture; a public anonymised variant in the examples): test description and TC-GSC from `grill-test-case` → control function bound → factors and KPI drafts → topology request → generator candidates (≥ 3, diverse) → selection with recorded reasons → completed TS with TS-SC and ES seed, passing `htdo-validate` and `scmo.htd_alignment validate` without violations; `factors.json` accepted by the DoE mapping tool (or its gap list written).

## 11. Owner decisions (2026-12-23)

- **The skill is lab-independent.** A Test Specification does not depend on a lab. The skill completes it, TS-SC included, without a research infrastructure. Lab constraints (RI-GSC or RI-SC, the topology generator) are optional, at the user's choice, and not a requirement. This replaces the modes of §3: there is one path, with an optional lab branch. Step 6 writes lab-independent test system requirements; step 7 designs the TS-SC from them, or, with an RI-SC, chooses it from generator candidates.
- **Decision 5 (control function sources):** read any source that carries the control function's semantics: SCM-O `scm:ControlFunction` where it exists, the ERIGrid2 template, and any other document, code or interface description, recording where each item came from.
- **Decision 7 (where the skill lives):** in the public HTD repository, next to `grill-test-case`.
- **Decision 8 (fixture):** the end-to-end test on a lab case is run internally. LightDimmer is the public example; other public ERIGrid test cases with a Test Specification may serve as further examples.
- **Test design in the terms of the DoE toolbox (decision 4).** The output is a configuration of the ERIGrid 2.0 DoE toolbox (https://github.com/ERIGrid2/toolbox_doe_sa) per study. Factors have ranges, distributions or levels, and the sampling strategy defines the combinations. `factors.json` (0.3-draft) keeps only what the toolbox has no place for. This replaces the `factors.json` of §5 as the input of the DoE step.
