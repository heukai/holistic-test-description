# What to add to the HTD template (v2.1 → v2.2)

Wording accepted by the owner on 2026-12-31. Clean versions without highlighting are in [`clean/`](clean/).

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

Marked in yellow in [`ERIGrid_HTD_Guideline_v2.1-proposal.docx`](ERIGrid_HTD_Guideline_v2.1-proposal.docx), converted from the guideline v2.0 with uncertainty (its red text marks the uncertainty fields and is unchanged).

| Where | Add |
|---|---|
| Step-by-step approach, step 3 | New item d: draft the evaluation of each criterion before choosing the runs; fix it before the first run. *Inconclusive* is a valid outcome. |
| Top-down and bottom-up approach | How do the test criteria answer each PoI? → draft the Evaluation Strategy |
| Test criteria, target metrics, quality attributes | The deciding metrics; the conditions that need a separate result; what is concluded if a quality attribute is not reached, and the smallest difference that matters, if there is one |
| Qualification Strategy | Sub-heading **Evaluation Strategy** with an explanation and an example table |
| Test Design | The four parts explained. Steps are not required: a test driven by data has a start, an evaluated period and an end |
| Evolution of system state, stopping criteria | As in the template, in full sentences |
| Experimental Design | Record deviations from the planned evaluation, and whether they were decided before or after the results were known |

## Extended Guideline for Qualification Strategy

Marked in yellow in [`ERIGrid_Qualification_Strategy_Guideline-proposal.docx`](ERIGrid_Qualification_Strategy_Guideline-proposal.docx), based on the Word source of the published PDF (2019), recovered from the git history.

| Where | Add |
|---|---|
| 1.1 Scope, 1.2.1 Content | One sentence each: the strategy also covers how results are evaluated |
| 1.2.2 Concepts & Notation | What the arrow means: `A → B`, A influences B; in reverse, B requires or inherits from A |
| 1.2.2 Concepts & Notation | New concept **Evaluation Strategy**: several tests for one criterion, `TC.TCR2 → (TS2 && TS3)`; several criteria for one PoI, `TC.PoI1 → (TCR1 && TCR2)`; the table |
| 1.2.3 Guidelines, both situations | How do the test criteria answer each PoI? → draft the Evaluation Strategy. In the second iteration: do the planned tests deliver the results it needs? |
| 1.3 Example | Evaluation Strategy for the TC#2 (illustrative) |
