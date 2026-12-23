# Machine-readable export: HTD-O test description + SCM-O configurations

Beside the Markdown, write two files. Tools and later steps (completing the Test Specifications, grounding them in a research infrastructure) read them instead of the conversation, so they carry everything confirmed in the session and nothing that was not.

| File | Content | Format |
|---|---|---|
| `<TestCaseID>.test-description.json` | Test Case, functions, PoIs, criteria, metrics, VAs, QAs, Qualification Strategy, Test Specification seeds, Experiment Specifications (if settled) | **HTD-O test-description schema v0.2**: plain JSON; `htdo-description to-jsonld` or `to-rdf` makes it RDF |
| `<TestCaseID>.configurations.jsonld` | the SuT sketch (TC-GSC), TS-SCs, E-SCs and their artefacts | JSON-LD with SCM-O terms, context inlined from [`scm-o.context.jsonld`](scm-o.context.jsonld) |

The test description points into the configurations file through its `_ref` slots. HTD-O itself holds no system configuration model; the configuration file is the structured side. SCM-O is not published yet, so its `scm:` and `scmd:` IRIs do not resolve; the files do not need them to (the context is inlined), and HTD-O's validation ignores SCM-O terms.

**What goes in depends on the entry** (`SKILL.md`):

| Entry | Configurations file | Test description |
|---|---|---|
| Top-down, bottom-up (forward planning) | **TC-GSC only**: the SuT sketch and its region | Test Specification seeds with `test_system` as text (a cut of the sketch at most), no `test_system_ref`; Experiment Specifications only as text seeds, when the user's draft already plans one |
| From an experiment (phase 0) | TC-GSC **plus** the TS-SC(s) and E-SC(s) reconstructed in phase 0 | `test_system_ref` → the TS-SC, Experiment Specifications with `setup_ref` → the E-SC; every such node carries the material it was read from in `source`; `described_retrospectively: true` when the experiment has run |

In forward planning a TS-SC needs concrete values and an E-SC a lab, which are decided when the Test Specification is completed and grounded in a research infrastructure. Phase 0 does not design them: it records what the material shows was set up and tested.

Worked example (forward planning; its SuT has five subsystems, so its figure is Mermaid): [`examples/LightDimmer.test-description.json`](examples/LightDimmer.test-description.json) and [`examples/LightDimmer.configurations.jsonld`](examples/LightDimmer.configurations.jsonld). Read both before writing; they are the pattern for the test description and the TC-GSC. The TS-SC and E-SC patterns below apply to phase 0 only.

## The test description (`*.test-description.json`)

Schema: `https://w3id.org/htd-o/schema/test-description`, i.e. [`HTD-O/schema/htd-test-description.yaml`](https://github.com/ERIGrid2/holistic-test-description/blob/master/HTD-O/schema/htd-test-description.yaml) in the ERIGrid2 HTD repository, with the JSON Schema and JSON-LD context next to it. HTD-O's own examples ([`HTD-O/examples/`](https://github.com/ERIGrid2/holistic-test-description/tree/master/HTD-O/examples)) follow the same schema. When installed, this skill folder has no copy of HTD-O: the field rules below and the worked examples are enough to write the file. The schema forbids keys it does not define, so the file has no `@context`; when RDF is needed, `htdo-description to-jsonld` (JSON-LD) or `to-rdf` (Turtle) converts it.

- **Root:** `id` (`<p>:description`), `conforms_to` `https://w3id.org/htd-o/schema/test-description/0.2`, `created` (today's date), `description` (how the file was prepared, e.g. "Written in an interview with the grill-test-case agent skill"; the agent is never an author), `prefixes` (`<p>` = `urn:erigrid-htd:<TestCaseID>:`, plus `scmd` and any prefix used in a `_ref`), then the flat lists `test_cases`, `functions`, `purposes`, `criteria`, `target_metrics`, `variability_attributes`, `quality_attributes`, `qualification_strategies`, `test_specifications`, `experiment_specifications`.
- **Test Case header** (`TEMPLATE.md`): `identifier`, `name`, `author` (a list, one entry per person, first author first, as the user named them), `project`, `version`, `date`. The authors are the people; the skill and the agent are not authors or contributors.
- **Ids** are CURIEs with the local labels of the Markdown (`<p>:PoI1`, `<p>:TCR1a`, `<p>:TS3`); the label also goes in `identifier`, for a TS or ES with the Test Case in front (`LightDimmer.TS1`, `LightDimmer.TS1.ES1`; ids `<p>:TS1`, `<p>:ES1`). A FuI that is also listed as a FuT is one node, under its FuI label. Nodes link to each other by these ids.
- **Text first.** Every field is text. Where a field points at the configuration model, write the text slot **and** its `_ref` slot (`objects_under_investigation` + `objects_under_investigation_ref`, `system_under_test` + `system_under_test_ref`, `domains_under_investigation(_ref)`, `realised_by(_ref)`, `acts_on(_ref)`, `test_object(_ref)`, `test_system(_ref)`, `input_parameters(_ref)`, `output_parameters(_ref)`, `uncertainty_sources(_ref)`, `setup_ref`). Write a `_ref` only where its target exists: in forward planning there is no `test_system_ref`, and no `input_parameters_ref` or `output_parameters_ref`. Fields without a `_ref` slot (`concerns_object`, `judges_property_of`) name components as text (`ss2: Light dimmer`); `judges_property_of` is one string, so join several with `; `.
- **References point back:** `for_poi` (criterion, VA), `for_criterion` (metric), `for_metric` (QA), `test_case` (TS), `test_specification` (ES). The Test Case lists its own parts: `functions_under_investigation`, `functions_under_test`, `purposes`, `qualification_strategy`.
- **Enums:** PoI `kind` `characterization` / `verification` / `validation`; `controllability` `controllable` / `uncontrollable`; `threshold_provenance` `stated_in_source` / `assumed`; `status` `seed` / `draft` / `settled` / `deferred` (+ `reason`) / `parked`; ES `realisation` `simulation` … `mixed`.
- **Quality attributes:** verification PoIs get `threshold` + `threshold_provenance` (and `result_quality` for accuracy or repetitions); validation PoIs get their end criterion in `result_quality` (a `threshold` + `threshold_provenance` only where the use case states one), as the user or engineer interprets the result; characterization PoIs get `result_quality` only. `threshold_provenance` belongs to a `threshold`; an assumed number in `result_quality` is marked in the text, right after it: `95 % confidence interval within 1 percentage point (assumed)`. `for_metric` takes one metric: a QA that covers several becomes one node per metric, `<p>:QA2.TM1`, `<p>:QA2.TM3`, with the same label prefix as in the Markdown.
- **Qualification Strategy:** the free text in `description` of the `qualification_strategies` node. The matrix lives on the Test Specifications: `qualifies` (Q), `contributes_to` (C, with `combination_rule` on the criterion), `prerequisite_for` (P, always with `precedes` and `test_object`), `precedes` (sequencing, direct successors only); PoI dependencies as `depends_on` on the dependent PoI. `prerequisite_for` names Test Specifications, so which *criterion* a P cell stands for is kept only in the Markdown matrix; name it in the prerequisite TS's `rationale`.
- **Test Specifications** are seeds (`status` `seed`, `version` `0.1`), plus every seed field the session produced (`testing_approach`, `rationale`, `target_measures`, `varies_attribute`, `input_parameters`, `output_parameters`, `test_design`, `initial_state`, `state_evolution`, `temporal_resolution`, `uncertainty_sources`, `stopping_criteria`, `ri_mapping`).
- **A planned experiment in the user's draft** (forward planning): one ES node with `status` `seed`, `version` `0.1`, `test_specification` and the text the draft gives (`research_infrastructure`, `setup`, `experiment_design`, `equipment_precision`, `planned_data_storage`, …), with `source` naming the draft. Candidate experiments that are only names stay in the TS's `ri_mapping`, as does the E-SC mapping table. No `realisation` unless the draft states it, and no `setup_ref`: there is no E-SC yet.
- **Experiment Specifications in full** only after phase 0, from the material: `test_specification`, `research_infrastructure`, `realisation`, `setup` (text) + `setup_ref` (the E-SC container), `experiment_design`, `setup_uncertainties`, `equipment_precision`, `measurement_uncertainty`, `uncertainty_management`, `planned_data_storage`.
- **Versions** `major.minor` on Test Case, Qualification Strategy, TS and ES: `0.x` concept, `1.x` test design, `2.x` post test. `described_retrospectively: true` after phase 0 on an experiment that has run.
- **Control functions.** When the user supplies a machine-readable control function description (an SCM-O `scm:ControlFunction`, the structured form of the ERIGrid2 Control Function template), use its IRI as the `id` of the function node (`scm:ControlFunction` is a kind of `htd:Function`), add its prefix to `prefixes`, and put its identifier in `specification`. Its inputs, outputs and update rates matter when the Test Specification is completed; this file only names the function.

Leave out fields that are `—` or open, unless the session deferred them (`status` `deferred` + `reason` on the node). Keep a partly open value, with the open part named (`delay and loss; range open`). Open questions that belong to a node go in its `description`, so that the next skill finds them; the full list stays in the Markdown.

When the Markdown and these rules disagree (a missing VA, an old figure title), correct both files and tell the user; never let the export and the Markdown differ.

## The configurations (`*.configurations.jsonld`)

A JSON-LD graph: `@context` = the object in `scm-o.context.jsonld` plus the prefix `<p>`, and `graph` = flat nodes, each with `id` and `type`. Ids share the description's prefix, so `_ref` values resolve. `scm-o.context.jsonld` is SCM-O's published configurations context (`https://w3id.org/scm-o/context/configurations`, SCM-O 0.2) merged with its HTD interface context (`https://w3id.org/scm-o/context/configurations-htd`), kept here as a local copy: always inline it, never reference the IRIs, so the file parses offline. An RI-SC container, where one is written, states `containerRole` `scm:Infrastructure`.

**Per configuration level** (`CONFIGURATIONS.md`): one artefact (`htd:GenericSystemConfigurationArtifact` for the TC-GSC, `htd:SpecificSystemConfigurationArtifact` for TS-SC and E-SC; `scType`; for a TS-SC `conformsToGSC` → the TC-GSC artefact) with `representations`: a figure (`htd:SCRepresentation`, `representationFormat` `htd:Diagram`, the figure as drawn in the session: ASCII art in `value` with `format` `text/plain`, or Mermaid text in `value` with `format` `text/vnd.mermaid`, either with a title line naming the level; or an SVG or user image by `source` path, with `format` `image/svg+xml`, `image/png`, …) and a container (also `scm:SystemConfigurationContainer`, `representationFormat` `htd:RDF_OWL`, `configurationLevel` `scm:Generic` for the TC-GSC or `scm:Specific` for TS-SC and E-SC, and `containerSCType` and `representsArtifact`, which come from SCM-O's HTD interface; `configurationLevel` keeps the file valid for SCM-O without that interface; a TS-SC container `containerConformsTo` → the TC-GSC container; an E-SC container `allocatedFrom` → the RI-SC, when there is one).

**TC-GSC (the SuT sketch):**
- One `scm:Component` per `ssN` (`scmIdentifier`), generic roles only, with the multiplicity in the `name` where it is not 1 (`Loads (1..n)`; there is no property for it); actors and environment with `sutRole` `htd:Actor` / `htd:Environment`.
- Per figure edge one `scm:ConnectionPoint` (`name` = edge label) joining one `scm:Terminal` per side, both with the edge's `domain`. Edges in a **signal** or **message** domain (table below) get `direction` `scm:Outwards` on the emitter and `scm:Inwards` on the receiver, with exactly one emitter per connection point. Edges in a **conserved** domain never get one, also when the figure's arrow shows the usual flow (rule D02).
- Domains: the `scmd:` domain that fits, from this table; else a local `scm:Domain` with `parentDomain` from it (photometric → `scmd:Radiation`, haptic → `scmd:Mechanical`). A domain without a parent has no semantics (rule D05). Every edge domain, or a parent of it, is in the test case's `domains_under_investigation_ref`.

  | Semantics | `scmd:` domains (sub-domains in brackets) | Use for |
  |---|---|---|
  | conserved | `ElectricPower` (`AC` (`LV`, `MV`, `HV`), `DC`), `Thermal` (`HydronicHeat`), `Mechanical` | power, heat and force flows; also heat exchange with the ambient |
  | signal | `Radiation`, `PrimarySource` | light, irradiance, wind, fuel |
  | signal | `Monitoring`, `Control`, `AnalogSignal`, `Information` (`ContinuousSignals`, `Events`) | a measured value; a setpoint or command; how it is represented |
  | message | `Communication` (`Ethernet`, `WiFi`, `Serial`, `EtherCAT`), `ProtocolsAndInterfaces` (`TCPIP`, `ModbusTCP`, `ModbusRTU`, `IEC61850`, `OPCUA`, `CoSimulationAPI`), `Market` | ICT links, by medium or by protocol |
  | relation | `LegalBusiness` | contracts, responsibilities |

  A tap that senses a voltage or a temperature is an edge in the measured domain (`LV`, `Thermal`); the value it sends on is `Monitoring`, or `Communication` when it travels over a link. "ICT" in a draft is `Communication` when the link itself matters (delay, loss), else `Monitoring` or `Control`. A condition that only informs or drives a role (the ambient temperature that sets the heat demand) is a signal: `Monitoring` or `ContinuousSignals`, not `Thermal`. The roots `StructuralCoupling`, `SignalType` and `FunctionalInteraction` are categories: never use them on a terminal.
- One `scm:Region` (`name` "System under Test", `members` = every component): the test case's `system_under_test_ref`.
- The container `contains` the region, components, terminals, connection points and local domains.

**TS-SC (phase 0 only):** the same structure with concrete values; every component `fillsRole` → the TC-GSC role it instantiates. The TS's `test_system_ref` → its container.

**E-SC (phase 0 only):** lab names; every element is a node of this E-SC with its own terminals, and, when there is an RI-SC, `allocatedFrom` → the RI-SC object it is; never reuse an RI-SC node as an E-SC node; per realising element one `scm:Realization` (`realiser` → E-SC component, `realised` → TS-SC component, `realizationMode` `scm:Physical` / `scm:Emulated` / `scm:Simulated`); RI components typed also `scm:InterfacingComponent`, with their job in `description`. The ES's `setup_ref` → its container.

## Check

Install the tooling with `pip install "htd-o[schema] @ git+https://github.com/ERIGrid2/holistic-test-description.git#subdirectory=HTD-O"` (no checkout needed; in a checkout of the repository, `pip install "./HTD-O[schema]"`). If pip or the network is not available, skip to check 4.

1. The description validates against the HTD-O JSON Schema and converts to RDF: `python -m htdo.description to-rdf <ID>.test-description.json -o <ID>.ttl` (it checks the schema first).
2. `python -m htdo.validate <ID>.ttl`: HTD-O rules H01–H19 (the skill's focus checks).
3. With SCM-O's tooling, where available (not part of this repository): `python -m scmo.htd_alignment validate <ID>.ttl <ID>.configurations.jsonld --scm core,domains,gsc,realisation,htd` (`htd` is SCM-O's HTD interface, which defines `containerSCType` and `representsArtifact`), which adds the configuration rules and H10 (the SuT sketch agrees with OuI, functions and DuI). When the configurations refer to an RI-SC, pass its file too.
4. Without the tooling: both files parse as JSON (the configurations as JSON-LD), every `_ref` and every id link resolves, and every label of the Markdown has its node.

Fix every violation; report the warnings that remain and why, and which checks ran.
