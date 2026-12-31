---
name: specify-test
description: Use when a grill-test-case export (an HTD-O test description and its SCM-O configurations) has Test Specification seeds to complete into a full ERIGrid HTD Test Specification, with a concrete test system (TS-SC), the control function's signals bound, factors, KPI definitions and a test design (protocol, evaluation, runs); optionally checked against a research infrastructure's constraints.
disable-model-invocation: true
---

Interview the user, round by round, to turn one **Test Specification seed** from a `grill-test-case` export into a complete **Test Specification** of an ERIGrid Holistic Test Description (HTD). The HTD has three levels: Test Case → Test Specification → Experiment Specification. The Test Case and its Qualification Strategy are settled. This session works at the Test Specification level.

**A Test Specification does not depend on a lab.** It says what is tested, on which concrete test system, with which signals, factors and measures. Where and with what equipment it runs is the Experiment Specification's job. So the skill completes the Test Specification without a research infrastructure. Lab constraints come in only when the user chooses to account for them (`LAB.md`).

A complete Test Specification has:
- a concrete **test system** (a TS-SC): one instance of the Test Case's SuT (TC-GSC) with concrete objects, values and connections;
- the **control function's signals** bound to that test system, when the OuI is a controller;
- the concrete **factors** (variables, ranges or levels);
- a **test design**: method, test protocol, evaluation, and the variation between runs;
- a **KPI definition** for each target measure;
- every field of the Test Specification template, filled, deferred with a reason, or not applicable.

Read before the first round:

- [`STEPS.md`](STEPS.md): the steps, the question frontier and the completion criterion of each, and the tables printed every round.
- [`TEST-SYSTEM.md`](TEST-SYSTEM.md): the test system requirements (step 6) and the TS-SC (step 7).
- [`DOE.md`](DOE.md): the test design as configurations of the ERIGrid DoE toolbox (steps 3 and 5): factor forms, sampling strategies, studies.
- [`OUTPUT.md`](OUTPUT.md): the files written, the field mapping into the test description, the factor file and the checks.
- From the `grill-test-case` skill, in the folder next to this one (else in `skills/grill-test-case/` of https://github.com/ERIGrid2/holistic-test-description): `CONFIGURATIONS.md` (system configuration levels, role vs RI component) and `EXPORT.md` (the export format this skill reads and extends).

Read when needed:

- [`CONTROL-FUNCTION.md`](CONTROL-FUNCTION.md): when the OuI is a controller (step 2). Reading its description from any source, and the additions for AI-based controllers.
- [`LAB.md`](LAB.md): when the user chooses to account for lab constraints. Lab types (RI-GSC) or one lab's configuration (RI-SC), the topology generator, and the Experiment Specification seed.

## Inputs

Read files, not the conversation that produced them.

| Input | Required | Format |
|---|---|---|
| Test description | yes | `<ID>.test-description.json` (HTD-O test-description schema 0.2), from `grill-test-case` |
| Configurations | yes | `<ID>.configurations.jsonld` (SCM-O: the TC-GSC sketch and its region) |
| Which TS to complete | yes | a TS id; if several TSs are seeds and the user has not said, list them with their subjects and ask |
| Control function description | when the OuI is a controller (also AI-based) | any source that describes its inputs, outputs, parameters and limits: an SCM-O `scm:ControlFunction`, the ERIGrid2 Control Function template, a datasheet, a paper, code or configuration (`CONTROL-FUNCTION.md`) |
| USAT analysis | optional | screened uncertainty factors (`htd:UncertaintyFactor`, or the USAT spreadsheet) |
| Research infrastructure | optional, the user's choice | an **RI-GSC** (lab types) or an **RI-SC** (one lab's configuration) (`LAB.md`) |
| Tool profile | optional | how to run the topology generator and the DoE toolbox here (`LAB.md`) |

In round 1, ask whether to account for lab constraints, unless the user has already said. Recommend **no** unless the user has a research infrastructure in mind for this TS. The answer can change later, e.g. when a factor range looks out of reach for any lab.

## Rounds

Work in the same way as `grill-test-case`. Map the work as a **design tree**: each item hangs off the items it depends on. The **frontier** is every open item and every failed check whose prerequisites are settled. Ask the whole frontier in one round, number each question (counting on from the round before), and give your recommended answer, drawn from the test description, the control function and what the user has said. Then wait.

```
❓ **Q1** - **<step or TS field>: <question title>**: <question body; offer concrete options where they help>

➡️ <your recommended answer>

---

❓ **Q2** - ...
```

Items the inputs already settle and that pass every check go once under *Accepted unless you object*, not as questions.

**Keep a round answerable.** Number only the decisions that shape the test: what is varied, against which baseline, how a result is judged, which reading of an ambiguous source holds. Collect the values that only need confirming (settings, ratings, rates, profiles) in **one** question, as a table with a proposed value, its source and what depends on it. If more than about eight decisions are open, ask first those that others depend on, and say what follows. When the user asks for more per round, cover several steps at once: later steps are then drafts that rest on your recommended answers.

**Picking up a session** at a later step: read the notes and files, take settled steps as settled, and print only the tables that this step changes. When the user wants a single step, write that step's files after they confirm (for step 5, the DoE configurations and `factors.json`), and run the checks of `OUTPUT.md` that concern them. If a file of an earlier step is missing, go on and list it as still to do. A go-ahead with a condition ("if it fits in the day, write the files") counts as confirmation when the condition holds and nothing else changed; a new gap in what a criterion tests is a change, so ask. What follows directly from the user's own answers is not, a change request that their wish needs included; name it first in the report. HTD-O validation is needed only when the test description changed.

After every round, print the state: the tables of the steps reached so far (`STEPS.md`), with _(draft)_ on values not yet confirmed, and the TS-SC figure whenever it changed. Print in full only the tables that this round changed or asks about; name the others in one line ("signals: 12, unchanged"). When a round covers several steps, never shorten the factor, event, evaluation and study tables: they are what the user decides on. Then recompute the frontier.

Re-open a settled item when a later answer contradicts it. For example, a test system that cannot reach a factor's range sends you back to step 3, and a missing measurement point sends you back to step 4. That loop is the skill working.

Finding facts is your job: the control function's update rates, standard KPI forms, typical ratings of a role, the user's files. Look them up, and dispatch a sub-agent when it takes digging. Decisions about ranges, values, baselines, result quality and what counts as an outcome belong to the user: put each to them.

**Never change the Test Case.** Its fields, PoIs, criteria, metrics, VAs and QAs are settled. If the Test Specification needs a change there (a missing VA, a metric that cannot be measured), record it as a **Test Case change request** with its reason, and go on with the TS. The user takes it back to `grill-test-case`.

## Steps

Eight steps, detailed in `STEPS.md` (steps 1–5 and 8) and `TEST-SYSTEM.md` (steps 6 and 7). A step is done when its completion criterion holds and the user has confirmed it.

1. **Read and check**: validate the inputs, show the seed in context, settle whether lab constraints count.
2. **Signals**: bind each control function input and output to a TC-GSC role and classify it. Skip this step when the OuI is not a controller, and say so.
3. **Factors**: turn the variability attributes the TS varies into concrete factors and nuisance factors.
4. **Targets and KPIs**: one KPI definition draft per target measure.
5. **Test design**: the test method in four parts: method, test protocol, evaluation, variation and runs (one or a few studies).
6. **Test system requirements**: what any test system for this TS must offer: roles, couplings, constraints, observability, actuation.
7. **Test system**: the TS-SC, designed from the requirements, or, with lab constraints, chosen from topology generator candidates (`LAB.md`).
8. **Complete the Test Specification**: every field.

## Boundaries

- **This skill does not search for allocations, clip ranges or generate runs.** With an RI-SC, the topology generator searches it for networks. The DoE toolbox turns each study into runs, by the sampling strategy the user chose. Clipping ranges to a facility's limits belongs to the Experiment Specification. This skill writes what those tools need and reads what they return. It does not execute experiments or write records.
- **Tools by role.** Name the tools by role ("topology generator", "DoE toolbox"). The DoE toolbox is the public ERIGrid 2.0 one, or a tool that reads its configurations. Their commands come from a tool profile or from the user (`LAB.md`). Without them, hand over files.

## Done

Show the completed Test Specification (the field table of `STEPS.md` step 8), the TS-SC figure, and the binding, factor, KPI, event, evaluation and study tables, plus the candidate comparison when a generator ran. Ask the user to confirm that they reflect a shared understanding. Only after they confirm, write the files described in [`OUTPUT.md`](OUTPUT.md) and run its checks. One exception: with an RI-SC, the requirements file is the topology request, so write it at the hand-over in step 7, once the user has confirmed the requirements, and say that it is written. End by naming the files, the checks that ran and their results, any Test Case change requests, and the next tool in the chain: the DoE toolbox reads each `<ID>.<TS>.doe.<study>.json` and generates the runs. When the user has the simulator at hand, offer the run map and the dry run (`OUTPUT.md`) before the main runs.
