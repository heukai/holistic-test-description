# What to add to the HTD template (v2.1 → v2.2)

Marked in yellow in [`ERIGrid_Test_Description_Template_v2.2-proposal.docx`](ERIGrid_Test_Description_Template_v2.2-proposal.docx). Nothing is removed or reworded; only the present Table 2 becomes Table 3. Background: [`2026-12-25-evaluation-strategy.md`](2026-12-25-evaluation-strategy.md).

## Template

| Where | Add |
|---|---|
| Test Case, **Test criteria** | State which target metrics decide each criterion. |
| Test Case, **Target Metrics** | State what each is compared with, and for which conditions a separate result is needed. |
| Test Case, **Quality Attributes** | State what is concluded if they are not reached. |
| Qualification Strategy, after Table 1 | Sub-heading **Evaluation Strategy** and Table 2, one row per PoI: *decided by, combination rule, conclusion and its limits, if failed or inconclusive* |
| Test Specification, **Test Design** | Four prompts: **Method** (or the standard followed), **Test protocol** (for each event: what happens, and its *relevance* for the evaluation), **Evaluation**, **Variation and runs** |
| Test Specification, **Evolution of system state** | Times and values of the events in the test protocol |
| Test Specification, **Stopping criteria** | When is a run invalid or interrupted? When have enough runs been done? |
| Experiment Specification, **Experimental Design** | Concrete values, combinations and repetitions; any deviation from the planned evaluation, with reason |

## Guideline

| Where | Add |
|---|---|
| Step-by-step approach, step 3 | Draft the evaluation before choosing the runs; fix it before the first run. |
| Quality Attributes | *Inconclusive* is a valid outcome. For a characterization, the smallest difference that matters is optional. |
| Test Design | Steps are not required: a test driven by data has a start, an evaluated period and an end. |
