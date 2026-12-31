# Qualification Strategy: steps, notation, mapping checks

Source: `Guidelines/Qualification Strategy_Extended_Guideline.pdf` in https://github.com/ERIGrid2/holistic-test-description. The Qualification Strategy (QS) breaks the Test Case into a set of Test Specifications (TS) that together qualify the OuI against the PoIs and TCRs.

## Notation

Use the guideline's notation in the matrix and in the output.

**One arrow, one sense: `A → B` means A influences B**: B takes its purpose, its object or an input from A. The reverse reading is "B requires A" or "B inherits from A". Always write the arrow in this direction. The export stores the same relation from the other side, as a reference back to the origin (`TS1` `qualifies` or `contributes_to` `TCR1`, `PoI2` `depends_on` `PoI1`, a criterion's `for_poi`); only `precedes` and `prerequisite_for` point forward. Results travel against the arrows: a TS's result decides the criterion it came from. **Data from one test to another** follow the same sense: when TS2 uses a value that TS1 finds, TS1 influences TS2, so it comes first (`TS1 < TS2`). Mark it **P** only when TS2 could not be done, or not be trusted, without it; else the sequencing line is enough, with the value named (`TS1 < TS2: safe set-point`).

- **Hierarchy**: `TC → (TS1 … TSn)`, `TSi → (ES1 … ESn)`.
- **Criterion dependency**: which TS qualifies which TCR. `TC.TCR1 → TS1` (TCR1 is qualified in TS1); `TC.TCR2 → (TS2 && TS3)` (TCR2 needs both results combined). In the same way `TC.PoI1 → (TCR1 && TCR2)`: both criteria are needed to answer PoI1.
- **Decomposition dependency**, two kinds:
  - a SuT subsystem becomes the OuI of its own TS: `TC.SuT.ss2 → TS1.OuI`, typically because it has unknown dynamics that must be characterized first;
  - **test-bed characterization**: an RI component becomes the OuI of its own TS, numbered `TS0` (`TS0a`, `TS0b`…): `RI.dc_supply → TS0.OuI`, because one of its limits (a setup uncertainty) may distort a target metric. The RI component never enters the SuT for this. Its *specific test system* is therefore not a cut of the SuT figure: draw a small figure of its own, titled `Test bed: <TS ID>`, with the RI component double-bordered and SuT roles, where it needs them, by their `ssN`.
- **Sequencing**: `TS1 < TS2` (TS1 before TS2); `TS2 | (TS3 < TS4)` (TS2 in parallel with the TS3–TS4 chain).

## Steps

Phase 2 follows the guideline's top-down steps. The questions under each step are the frontier for that step.

1. **Goal sharpening.** Does any PoI depend on another: does qualifying one need the result of another first (a characterization feeding a verification, say)? Record such relations as `PoI1 → PoI2`, read "PoI1 influences PoI2", or "PoI2 requires PoI1" (in the export: `depends_on` PoI1, on PoI2). PoIs with no relation stay independent peers; never impose a ranking.
2. **Breakdown.** Name SuT subsystems and sub-FuTs. Associate each PoI with the OuI/FuI it qualifies. Ask which subsystems must be qualified on their own first, and which RI components need test-bed characterization (decomposition dependency).
3. **Group into Test Specifications.** Do the PoIs and TCRs need different testing approaches (different SuT subset, different signals, human subjects vs instruments, simulation vs hardware)? Each distinct approach is a TS. For each TS, settle its **subject** (one line: what it qualifies), its OuI (the TC OuI or a subsystem), and the PoIs and TCRs it covers.
4. **Combine.** For every TCR: which TS qualifies it, alone or combined? How are results combined into the PoI outcome (comparison, statistical pooling, one TS calibrating another)? Which factors vary between TSs that share a reference system, and are they test factors or nuisances? Two patterns come up often:
   - **One OuI role, several implementations** (a fixed set-point, a feedback controller, a predictive one): one OuI in the Test Case, and the implementation is a controllable VA with those alternatives.
   - **Simulation compared with the lab**: a TS of its own that characterizes the model, with the same inputs replayed in both. Its OuI is every subsystem whose model is judged (`TC.SuT.(ss3 && ss5) → TS2.OuI`), its metric the difference between model and measurement, and its result says for which conditions the simulated results of the other tests may be used.
5. **Evaluation Strategy.** How do the criteria answer each PoI, and what may be concluded? Draft it here, before any Test Specification is completed: it decides which results the tests must deliver. One row per PoI in the table below. When a test uses the result of another (a baseline, a calibrated model), say how the uncertainty of the first enters the second.
6. **Sequence.** Which TSs must precede others (a characterization feeding a validation, a maturing OuI)? Which can run in parallel?

## Mapping matrix

Print after every phase 2 round. Rows are TCRs grouped by PoI; columns are TSs. Mark each cell **Q** (qualifies), **C** (contributes; combined with others), **P** (prerequisite: characterizes something this TCR's TS needs), or blank.

```
| PoI | TCR | TS1 <subject> | TS2 <subject> | TS3 <subject> | Dependency |
|---|---|---|---|---|---|
| PoI1 Verify … | TCR1 … | Q | | | TC.TCR1 → TS1 |
| PoI2 Characterize … | TCR2 … | P | C | C | TC.TCR2 → (TS2 && TS3) |
```

Below the matrix, list decomposition dependencies and the sequencing line.

## Evaluation Strategy

Print after every phase 2 round, below the matrix.

```
| PoI | Decided by (criteria → tests) | Combination rule | Conclusion and its limits | If failed or inconclusive |
|---|---|---|---|---|
| PoI1 Verify … | TCR1 → TS1; TCR2 → (TS2 && TS3) | all criteria pass | "meets the limits under the tested conditions", not beyond them | the tests that wait; repeat, extend, or report as open |
| PoI2 Characterize … | TCR3 → TS4 | none: reported side by side | an effect per season, with its uncertainty; no annual figure | report with the uncertainty reached |
```

The conclusion follows the kind of PoI: a verdict (*pass*, *fail*, *inconclusive*) for Verify, numbers with their uncertainty (*characterized*) for Characterize, a judgement by a named person or group with their reasons for Validate. A deferred TCR is *not evaluated*, and the conclusion says what it leaves out.

## Test Specification outline

One block per TS, at outline depth only:

- **ID and subject**: `<TC>.TS1`, one line.
- **OuI** (TC OuI or `TC.SuT.ssN`) and the **FuT** exercised.
- **PoIs and TCRs** covered, with Q/C/P.
- **Specific test system**: the subset of SuT roles this TS uses, drawn as a cut of the SuT figure. It becomes a **TS-SC** (conforming to the TC-GSC, with concrete values) when the Test Specification is completed; only after phase 0 is it already a TS-SC, read from the material. And the **testing approach** (e.g. hardware lab test, simulation, CHIL, user study).
- **Key variability**: which VAs are varied here.
- **Feeds / fed by**: other TSs.

## Mapping checks

Phase 2 is done when all pass.

- **Every TCR covered.** Each TCR has at least one Q, or a set of C cells with a stated combination, or is explicitly *deferred* with a reason.
- **Every TS earns its place.** Each TS has a Q or a C, or it is a **prerequisite-only** TS: it has a P, a decomposition dependency, and a TS that it precedes. Rule H12 of `htdo.validate` warns about every prerequisite-only TS. That is expected: report it so, and never add a Q or C to silence it.
- **Every PoI closed.** Each PoI is fully qualified once its TSs are done, or its open TCRs are deferred.
- **Compared tests differ in one thing.** Results that are compared come from tests, or runs, that differ only in what is being compared. A controller tried in simulation and another in the lab differ in two things, and the difference belongs to neither: compare both on the same platform, or add the test that separates them.
- **Combination stated.** Every TCR with C cells says how the results combine.
- **Evaluation complete.** Every PoI has a row in the Evaluation Strategy with every entry filled, and its conclusion claims nothing outside the scope of its metrics.
- **Prerequisites explicit.** Every P cell has a decomposition dependency and a sequencing entry.
- **Test bed justified.** Every test-bed characterization TS names the setup uncertainty it resolves and the target metric that uncertainty would distort.
- **Subject distinct.** No two TSs share the same OuI, TS-SC and approach. If they do, merge them, or move the difference down to Experiment Specifications (e.g. two bulb types as two experiments under one TS).
