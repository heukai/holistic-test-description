# `specify-test`: test interview 1 (LightDimmer TS2)

2026-12-23. A separate agent ran the skill (`skills/specify-test/` at `d0299e4`) on the LightDimmer TS2 seed from `grill-test-case`'s example export, with no lab and no control function document. The coordinating session played the user. The run took three rounds plus a confirmation: steps 1–5, then steps 6–7, then step 8. One answer departed from the agent's recommendation: supply voltage and ambient light were made uncertainty sources instead of nuisance factors with a change request.

## Result

- The output passes `htdo.description to-rdf` and `htdo.validate` with no violations, warnings or info. It also passes the skill-level checks of `OUTPUT.md`. SCM-O's tooling was not available.
- Only the TS2 node changed in the test description. The configurations file gained the TS2 TS-SC, whose five components each fill their TC-GSC role. Its existing nodes are unchanged.
- The Test Case was not changed. The agent raised three change requests instead: two missing VAs (dimming level, off duration), and the missing pass thresholds of TCR1a for toggle and dim/brighten.

## What the skill got right

The agent:
- used the round format and recommended answers, and put settled items under *Accepted unless you object*;
- validated the inputs first and settled the lab question (no lab);
- took the signals from the FuI specifications and marked them assumed;
- asked about the corner cases of a verification (tap/hold boundary, level before switch-off, off duration);
- left equipment choices to the Experiment Specification, e.g. a button actuator for 10 ms timing;
- asked for confirmation before writing files.

## Gaps found, and the fix in the skill

| Gap | Fix |
|---|---|
| No criterion for when the OuI is a controller, so the agent asked | `STEPS.md` step 2: a FuI or FuT that sets an output in response to an input; state it, don't ask |
| No form for a pass/fail verification KPI (`target` with unit "pass/fail" was used) | direction `pass_fail`: a condition as the expression, the share of passing runs over runs |
| An uncontrollable VA held at one instance became "fixed", with no rule for it | fixed by selection is allowed and is also an uncertainty source; a VA not varied or handled is an uncertainty source, not a factor |
| Labels were renumbered after an item was dropped (CR4 → CR3, F6/F7 → F4/F5) | labels keep their number; dropped labels are retired |
| The agent proposed a run layout (36 runs), which is the DoE tools' job | Test Design names factors, levels and method; a run layout only in the user's words, marked for the DoE tools |
| "Match" vs "below" the fastest update rate for the temporal resolution | at least as fine as the fastest relevant update rate |
| An extra top-level key `uncertainty_sources` in `factors.json` | the format's keys are listed as complete |
| Signal names were reused from the TS3 example, with no rule saying whether to | reuse a sibling TS's signal names for the same control function |

The fixes have not been re-tested in a second interview.
