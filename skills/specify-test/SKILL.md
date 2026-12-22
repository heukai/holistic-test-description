---
name: specify-test
description: Use when a grill-test-case export (an HTD-O test description and its SCM-O configurations) has Test Specification seeds to complete into a full ERIGrid HTD Test Specification, with a concrete test system (TS-SC) chosen from topology generator candidates in a research infrastructure (RI-SC), the control function's signals bound, factors, KPI definitions and a design intent.
disable-model-invocation: true
---

Interview the user, round by round, to turn one **Test Specification seed** from a `grill-test-case` export into a complete **Test Specification** of an ERIGrid Holistic Test Description (HTD). The HTD has three levels: Test Case → Test Specification → Experiment Specification. The Test Case and its Qualification Strategy are settled; this session works at the Test Specification level and ends with a seed of the Experiment Specification.

A complete Test Specification has:
- a concrete **test system** (a TS-SC), chosen from candidates the topology generator finds in a research infrastructure;
- the **control function's signals** bound to that test system, when the OuI is a controller;
- the concrete **factors** (variables, ranges or levels) and the **design intent**;
- a **KPI definition** for each target measure;
- every field of the Test Specification template, filled, deferred with a reason, or not applicable.

Read before the first round:

- [`STEPS.md`](STEPS.md): the steps, the question frontier and the completion criterion of each, and the tables printed every round.
- [`CONTROL-FUNCTION.md`](CONTROL-FUNCTION.md): reading a control function description and the additions for AI-based controllers.
- [`TOPOLOGY.md`](TOPOLOGY.md): the topology request, the generator run, filtering, ranking and the lift from a candidate to the TS-SC.
- [`OUTPUT.md`](OUTPUT.md): the files written, the field mapping into the test description, the factor file and the checks.
- From the `grill-test-case` skill, in the folder next to this one (else in `skills/grill-test-case/` of https://github.com/ERIGrid2/holistic-test-description): `CONFIGURATIONS.md` (system configuration levels, role vs RI component) and `EXPORT.md` (the export format this skill reads and extends).

## Inputs and mode

Read files, not the conversation that produced them.

| Input | Required | Format |
|---|---|---|
| Test description | yes | `<ID>.test-description.json` (HTD-O test-description schema 0.2), from `grill-test-case` |
| Configurations | yes | `<ID>.configurations.jsonld` (SCM-O: the TC-GSC sketch and its region) |
| Which TS to complete | yes | a TS id; if several TSs are seeds and the user has not said, list them with their subjects and ask |
| Control function description | when the OuI is a controller (also AI-based) | an SCM-O `scm:ControlFunction`, or the ERIGrid2 Control Function template (`.docx`, `.pdf`), per `CONTROL-FUNCTION.md` |
| Research infrastructure | optional | an **RI-SC** generation (one lab's configuration) or an **RI-GSC** (lab types) |
| USAT analysis | optional | screened uncertainty factors (`htd:UncertaintyFactor`, or the USAT spreadsheet) |
| Tool profile | optional | how to run the topology generator and the DoE mapping tool here (`TOPOLOGY.md`) |

The research infrastructure input sets the **mode**. Say which mode applies in round 1:

| RI input | Mode | What the session does |
|---|---|---|
| RI-SC | **full** | all steps: topology request, generator run, selection, TS-SC from the chosen candidate, ES seed |
| RI-GSC only | **profile** | the topology request is written as a requirement profile (to choose a lab or ask one); no generator run, because the generator needs an RI-SC generation; the test system stays a cut of the TC-GSC |
| none | **no RI** | steps 1–5 and 8, the TS without a TS-SC; the requirement profile of step 6 is still written |

## Rounds

Work in the same way as `grill-test-case`. Map the work as a **design tree**: each item hangs off the items it depends on. The **frontier** is every open item and every failed check whose prerequisites are settled. Ask the whole frontier in one round, number each question, and give your recommended answer, drawn from the test description, the control function and what the user has said. Then wait.

```
❓ **Q1** - **<step or TS field>: <question title>**: <question body; offer concrete options where they help>

➡️ <your recommended answer>

---

❓ **Q2** - ...
```

Items the inputs already settle and that pass every check go once under *Accepted unless you object*, not as questions.

After every round, print the state: the tables of the steps reached so far (`STEPS.md`), with _(draft)_ on values not yet confirmed, and the TS-SC figure whenever it changed. Then recompute the frontier.

Re-open a settled item when a later answer contradicts it. A candidate that cannot reach a factor's range sends you back to step 3. A missing measurement point sends you back to step 4. That loop is the skill working.

Finding facts is your job: the control function's update rates, standard KPI forms, the facility limits in the RI-SC, the user's files. Look them up, and dispatch a sub-agent when it takes digging. Decisions about ranges, baselines, result quality and the choice of candidate belong to the user: put each to them.

**Never change the Test Case.** Its fields, PoIs, criteria, metrics, VAs and QAs are settled. If the Test Specification needs a change there (a missing VA, a metric that cannot be measured), record it as a **Test Case change request** with its reason, and go on with the TS. The user takes it back to `grill-test-case`.

## Steps

Eight steps, detailed in `STEPS.md` (steps 1–5 and 8) and `TOPOLOGY.md` (steps 6 and 7). A step is done when its completion criterion holds and the user has confirmed it.

1. **Read and check**: validate the inputs, show the seed in context, state the mode.
2. **Signals**: bind each control function input and output to a TC-GSC role and classify it. Skip this step when the OuI is not a controller, and say so.
3. **Factors**: turn the variability attributes the TS varies into concrete factors and nuisance factors.
4. **Targets and KPIs**: one KPI definition draft per target measure.
5. **Design intent**: method family, baseline and result quality.
6. **Topology request**: what a test system must offer (modes full and profile; in mode no RI, the requirement profile only).
7. **Generator run and selection**: candidates, filtering, ranking, the user's choice (mode full).
8. **Complete the Test Specification**: every field, the TS-SC, the ES seed.

## Boundaries

- **This skill does not search for allocations, clip ranges or generate runs.** The topology generator searches the RI-SC for networks. The DoE mapping tool clips ranges to facility limits and picks the method. The test-plan tool writes the run table. This skill writes what those tools need and reads what they return. It does not execute experiments or write records.
- **Tools by role.** Name the tools by role ("topology generator", "DoE mapping tool", "test-plan tool"). Their commands come from a tool profile or from the user (`TOPOLOGY.md`). Without them, hand over files.

## Done

Show the completed Test Specification (the field table of `STEPS.md` step 8), the TS-SC figure, the binding, factor and KPI tables, and the candidate comparison. Ask the user to confirm that they reflect a shared understanding. Only after they confirm, write the files described in [`OUTPUT.md`](OUTPUT.md) and run its checks. End by naming the files, the checks that ran and their results, any Test Case change requests, and the next tool in the chain: the DoE mapping tool reads `<ID>.<TS>.factors.json`.
