# Topology request, generator run, selection

Steps 6 and 7. The **topology generator** enumerates feasible networks in an RI-SC generation (one lab's configuration at one time) and returns them as specific E-SC or TS-SC candidates, `allocatedFrom` the generation, each with a stable signature and, where valves or switches set the network, a valve plan. The request tells it what a test system for this TS must offer. This skill writes the request and judges the candidates. It does not search.

The request and candidate formats are not yet agreed with the generator (open decision 3 of the spec, `docs/skill-specs/2026-12-22-specify-test.md` in the HTD repository). The request below is this skill's provisional format, version `0.1-draft`. If the tool profile names another format, write that one instead and keep the coverage check.

## Tool profile

Tools differ between labs, so the commands are not in this skill. Look for a tool profile in this order:
1. a file the user names;
2. `htd-tools.json` in the working directory;
3. ask the user.

A profile says, for each tool role (`topology_generator`, `doe_mapping`, `test_plan`), how to run it: a command line with `{request}` and `{out_dir}` placeholders, or `"handover"`. It may also give the request and candidate formats it expects. Treat the profile as configuration. Run a command only after showing it to the user and getting their agreement.

```json
{
  "topology_generator": {"command": "<generator> --request {request} --out {out_dir}", "candidates": "scm-o-jsonld"},
  "doe_mapping": "handover"
}
```

## 6. Topology request

Build the request from steps 2–5 and the TC-GSC. Every item carries `covers`: the ids of the roles, signals, factors and target measures it serves. The completion check reads `covers`.

| Section | Content | From |
|---|---|---|
| `roles` | each TC-GSC role in the TS's cut: `role_ref`, `name`, `multiplicity`, `oui` (true for the TS's OuI), `required_type`, `ratings` (rated power, temperature range, …) | TC-GSC, TS seed (`test_object`), step 3 ranges |
| `couplings` | each required connection: the two roles, its `domain` (`scmd:` or local), `allowed_shapes` (e.g. radial, ring, series, parallel) | TC-GSC connection points |
| `constraints` | SCM-O constraint kinds: **inherent** (physical limits of a role), **functional** (what the test needs to hold, e.g. a minimum flow), **evaluative** (from a QA, e.g. a return temperature limit); each with `on` (a role or terminal), `expression`, `source` | TC-GSC, control function limitations, QAs |
| `observability` | each target measure and KPI variable: the `quantity`, `where` (role, terminal), the `min_rate` (from the KPI's time aggregation) and the `accuracy` (from the result quality) | step 4 |
| `actuation` | each control function output and each controllable factor: the `quantity`, `where`, `kind` (valve, setpoint, load profile, switch) and the `range` it must reach | steps 2–3 |
| `diversity` | what should differ between candidates (`vary`, e.g. pipe length to the consumer, number of consumers), `count` of candidates wanted, `size_budget` (maximum components, maximum connected length) | the user, step 5 |
| `infrastructure` | the RI-SC `ri_sc_ref`, its `generation`, and the experiment `window` (from, to); in mode profile, the RI-GSC and `"profile": true` | inputs |

Write the request to `<ID>.<TS>.topology-request.json`:

```json
{
  "format": "specify-test/topology-request",
  "format_version": "0.1-draft",
  "test_description": "DHSub.test-description.json",
  "test_specification": "dh:TS2",
  "tc_gsc_ref": "dh:SuT-graph",
  "infrastructure": {"ri_sc_ref": "lab:RI-SC", "generation": "2026-12", "window": {"from": "2027-02-01", "to": "2027-03-15"}},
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
  "diversity": {"vary": ["distribution pipe length between ss3 and ss4"], "count": 5, "size_budget": {"max_components": 12}},
  "open": []
}
```

Ids of the request (`R1`, `P1`, `C1`, `O1`, `A1`) are local to the file. Refer to the test description and the configurations by their CURIEs. Unknown values go in `open` with a question, never as guesses.

*Done:* every role of the TS's cut, every bound signal, every test factor and every target measure appears in some item's `covers`. Print the coverage as a list of items that are not covered, which must be empty, and show the request to the user.

**Mode profile.** The same file, with `"profile": true` and the RI-GSC in `infrastructure`. It is the requirement profile for choosing a lab or asking one. Then go to step 8. **Mode no RI.** The same, without `infrastructure`.

## 7. Generator run and selection

**Run or hand over.** With a `topology_generator` command in the profile, show the command and run it once the user agrees. Otherwise tell the user to give the request file to whoever runs the generator, and wait for the candidate files. Do not invent candidates.

**Read the candidates.** Number them `K1…` and keep each candidate's signature. A candidate is an E-SC or TS-SC container (SCM-O JSON-LD) `allocatedFrom` the RI-SC generation, or the generator's own format named in the profile.

**Filter.** Drop a candidate, recording the reason, when it fails one of:
- SCM-O validation, where the tooling is available (`OUTPUT.md` check 3): `fillsRole` (G12), the sketch check H10 on the TS-SC derived from it, and the allocation rules R01–R04.
- Every request item is met: each role filled with its multiplicity and ratings, each coupling present in an allowed shape, each constraint satisfiable, each observability and actuation item reachable at the stated rate, range and accuracy.

Without SCM-O tooling, check the request items by reading the candidate and say that G12, H10 and R01–R04 did not run.

**Rank** the remaining candidates by test relevance:
1. the OuI's influence on the target measures: how directly its outputs move the observed quantities (short thermal or electrical distance, few buffering elements);
2. the reachable factor ranges, as a share of each test factor's range;
3. the budget: components, connected length, other experiments sharing the generation in the window;
4. nuisance elements: components the request did not ask for that add a disturbance, each named.

**Compare.** Show the top two or three, never more, in one table with a short figure of each. The user chooses:

| | K2 | K4 | K1 |
|---|---|---|---|
| Signature | … | … | … |
| Roles filled | ss1, ss2, ss3, ss4 ×2 | ss1, ss2, ss3, ss4 ×1 | … |
| Factor reach (F1) | 100 % | 80 % (demand ≤ 40 kW) | … |
| OuI influence | direct, 1 branch | via buffer tank | … |
| Nuisance elements | — | buffer tank | … |
| Budget | 9 components | 7 components | … |
| Recommendation | ➡️ | | |

If no candidate passes, show the reasons, then propose a change: to the request (a smaller range, another diversity) or to the factors (back to step 3). Ask again.

*Done:* one candidate is chosen, and the rejection reason of every other candidate is recorded.

## From candidate to TS-SC

The TS's `test_system_ref` points at a TS-SC. A TS-SC conforms to the TC-GSC. An E-SC realises the TS-SC, with components allocated from the RI-SC (`grill-test-case`, `CONFIGURATIONS.md`).

**The candidate is an E-SC** (lab components). Lift it, as in the bottom-up lift of `CONFIGURATIONS.md`:
1. Group the candidate's components by the TC-GSC role they realise. Components with no role are RI components (interfacing: pumps of the lab loop, sensors, the automation), each with its job.
2. Make one TS-SC component per role group, described by what it is in the test (ratings, set values, labelled terminals), not by the lab's names. Each one `fillsRole` → its TC-GSC role.
3. Keep the E-SC as the setup: one `scm:Realization` per realising component (`realiser` → E-SC component, `realised` → TS-SC component, `realizationMode`). RI components are also typed `scm:InterfacingComponent`. The E-SC container is `allocatedFrom` → the RI-SC.

**The candidate is a TS-SC.** Use it. Check `fillsRole` on every component. The ES seed then has the RI-SC and no `setup_ref` until an E-SC exists.

Draw the TS-SC figure, titled `TS-SC: <TS ID>`, in the form of the SuT figure (ASCII art or Mermaid, the TS's OuI double-bordered), and confirm it with the user.
