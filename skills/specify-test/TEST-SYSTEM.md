# Test system: requirements and TS-SC

Steps 6 and 7. The TS's **test system** is a TS-SC: one concrete instance of the Test Case's SuT (the TC-GSC), cut to the roles this TS uses, with concrete objects, values, labelled terminals and connections. It conforms to the TC-GSC (`grill-test-case`, `CONFIGURATIONS.md`). It names no lab and no equipment. An E-SC later **realises** it in a lab, at the Experiment Specification level.

First write down what any test system for this TS must offer (step 6). Then make the TS-SC that meets it (step 7). Without lab constraints, design the TS-SC with the user. With lab constraints, follow `LAB.md`: it uses the same requirements to choose a lab, or to get candidates from the topology generator.

## 6. Test system requirements

Build the requirements from steps 2–5 and the TC-GSC. Every item carries `covers`: the ids of the roles, signals, factors and target measures it serves. The completion check reads `covers`.

| Section | Content | From |
|---|---|---|
| `roles` | each TC-GSC role in the TS's cut: `role_ref`, `name`, `multiplicity`, `oui` (true for the TS's OuI), `required_type`, `ratings` (rated power, temperature range, …) | TC-GSC, TS seed (`test_object`), step 3 ranges |
| `couplings` | each required connection: the two roles, its `domain` (`scmd:` or local), `allowed_shapes` (e.g. radial, ring, series, parallel) | TC-GSC connection points |
| `constraints` | SCM-O constraint kinds: **inherent** (physical limits of a role), **functional** (what the test needs to hold, e.g. a minimum flow), **evaluative** (from a QA, e.g. a return temperature limit); each with `on` (a role or terminal), `expression`, `source` | TC-GSC, control function limitations, QAs |
| `observability` | each target measure and KPI variable: the `quantity`, `where` (role, terminal), the `min_rate` (from the KPI's time aggregation) and the `accuracy` (from the result quality) | step 4 |
| `actuation` | each control function output and each controllable factor: the `quantity`, `where`, `kind` (valve, setpoint, load profile, switch) and the `range` it must reach | steps 2–3 |

Write the requirements to `<ID>.<TS>.test-system-requirements.json`. The format is this skill's own, version `0.1-draft`. Its `infrastructure` and `diversity` sections are added only with lab constraints (`LAB.md`). There, the same file is the **topology request** to the generator.

```json
{
  "format": "specify-test/test-system-requirements",
  "format_version": "0.1-draft",
  "test_description": "DHSub.test-description.json",
  "test_specification": "dh:TS2",
  "tc_gsc_ref": "dh:SuT-graph",
  "roles": [
    {"id": "R1", "role_ref": "dh:ss1", "name": "Substation controller", "multiplicity": "1", "oui": true, "covers": ["dh:ss1", "S:valve_pos_set"]},
    {"id": "R2", "role_ref": "dh:ss4", "name": "Consumer", "multiplicity": "1..3", "ratings": {"heat_demand_kW": [0, 50]}, "covers": ["dh:ss4", "F1"]}
  ],
  "couplings": [
    {"id": "P1", "between": ["dh:ss3", "dh:ss4"], "domain": "scmd:Thermal", "allowed_shapes": ["radial"], "covers": ["dh:cp3"]}
  ],
  "constraints": [
    {"id": "C1", "kind": "evaluative", "on": "dh:ss3.t2", "expression": "T_return <= 45 degC", "source": "dh:QA2", "covers": ["dh:TM2"]}
  ],
  "observability": [
    {"id": "O1", "quantity": "supply temperature", "where": "dh:ss3.t1", "min_rate": "1 s", "accuracy": "0.2 K", "covers": ["dh:TM1", "KPI1", "S:T_supply_meas"]}
  ],
  "actuation": [
    {"id": "A1", "quantity": "valve position", "where": "dh:ss2.t2", "kind": "valve", "range": "0-100 %", "covers": ["S:valve_pos_set"]},
    {"id": "A2", "quantity": "heat demand", "where": "dh:ss4.t1", "kind": "load profile", "range": "10-50 kW", "covers": ["F1"]}
  ],
  "open": []
}
```

Ids of the requirements (`R1`, `P1`, `C1`, `O1`, `A1`) are local to the file. Refer to the test description and the configurations by their CURIEs. Unknown values go in `open` with a question, never as guesses.

*Done:* every role of the TS's cut, every bound signal, every test factor and every target measure appears in some item's `covers`. Print the coverage as a list of what is not covered, which must be empty, and show the requirements to the user.

## 7. Test system (TS-SC)

**Without lab constraints: design the TS-SC.** One round on the concrete system, with a recommended value for each question:
- each role's **count**, within its multiplicity (`1..3` consumers → how many in this TS);
- each object's **concrete values**: ratings, set values, parameters, chosen so that every constraint holds and every actuation and factor range is reachable (a consumer rated 50 kW for a demand factor up to 50 kW);
- each coupling's **shape**, from its allowed shapes, and the concrete connection values where they matter (pipe length, line impedance, link latency);
- the **measurement points**: a labelled terminal for every observability item.

Values are what the test needs, not what a lab has. A value that no realistic test system could have goes back to the steps that set it (a factor range in step 3, a constraint in step 6).

**Check that the values work together** before proposing them, and again after a value changes: a rough calculation (power flow, energy or mass balance, tap steps, settling time) for the extreme cases of the factors. Constraints and design values depend on each other, so draft steps 6 and 7 together when needed. Mark such figures *(calculated)*: they are planning values, not results. If values that were already accepted turn out not to work, say so and re-open them.

**With lab constraints**, follow `LAB.md`. From lab types (RI-GSC), design the TS-SC as above, within the profile's limits. From one lab's configuration (RI-SC), the topology generator proposes candidates, and the user chooses one.

**Write the TS-SC.** One TS-SC component per role instance, described by what it is in the test, never by a lab's name or an equipment model. Each one `fillsRole` → its TC-GSC role. Several instances of one role get a letter (`ss4a`, `ss4b`), each with its own terminals. Terminals and connection points follow the TC-GSC, with concrete values. A quantity to observe that has no terminal in the TC-GSC (a tap position, a line current) gets an added measurement terminal, without a connection; that needs no change request. Re-ground every factor, KPI variable and signal binding in the TS-SC's objects. Draw the TS-SC figure, titled `TS-SC: <TS ID>`, in the form of the SuT figure (ASCII art or Mermaid, the TS's OuI double-bordered), and confirm it with the user.

*Done:* every requirement item is met by an object, connection or terminal of the TS-SC; every TS-SC component fills a role of the TS's cut; the user has confirmed the figure.
