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

The fixes were re-tested in interview 2, below.

## Interview 2 (LightDimmer TS4), testing the fixes

Run against `ae6c242`, from a fresh copy of the same export. TS4 is a validation with people as subjects and a qualitative metric (a Likert score). It took three rounds plus a confirmation. Two answers departed from the recommendations: dropping the mounting factor, and adding a questionnaire item beyond TM4.

**Result:** passes `htdo-validate` with no findings and the skill-level checks. Only the TS4 node changed; the TS4 TS-SC was added and every component fills its role. `factors.json` has only the format's keys. The agent raised two change requests: an acoustic coupling (TCR3 judges the click sound, but the TC-GSC has no acoustic edge), and a target metric for the added item.

**The fixes held:**
- The controller reading was stated under *Accepted unless you object*, not asked.
- The dropped factor stayed retired (~~F5~~), with no renumbering.
- No run list was proposed: scenarios, paces and repetitions only.
- The added item beyond TM4 became a change request; the Test Case was not changed.

**It also handled the study well:** one user per session in the TS-SC, with the panel size treated as result quality. Consent and withdrawal were in the stopping criteria, and data protection went to the Experiment-level notes.

**Gaps found, and the fix in the skill:**

| Gap | Fix |
|---|---|
| A Likert rating was marked text-only but still given an aggregation and a direction | `STEPS.md` step 4: a rating on a scale gets a KPI definition with an ordinal aggregation; text-only only when no expression is possible |
| Fixed parameters that are no VA (bulb, supply) had `varies_attribute` `null`, and the rule asked for a change request only for varied factors | `OUTPUT.md`: a fixed factor that is no VA has `null` and no change request |
| Signal names were taken from the skill's worked example, not from this Test Case | the worked example shows the form only; no names, values or ranges are taken from it |

## Interview 3 (LightDimmer TS1, with lab constraints)

Run against `e5396cc`. It is the first run through the optional lab branch (`LAB.md`). There is no public lab configuration or topology generator, so both were staged outside the repository: a generic RI-SC (lighting test bench: a building grid outlet, a regulated AC source, a switchboard, an integrating sphere in a darkroom, a goniophotometer in the hall, a power analyser), and three E-SC candidates returned by hand as the generator's output. One candidate (K3) was built to fail the flicker measurement. The user's answers followed the recommendations. It took five rounds plus a confirmation, with a hand-over in between.

**Result:** passes `htdo-validate` with no findings. Only the TS1 node changed, an ES seed was added, and the `lab:` prefix was added. The TS-SC and the E-SC were added to the configurations, with the user-supplied bulb sample realising ss3.

**The skill worked as intended:**
- Step 2 was skipped with its reason: the test object, a bulb, is passive.
- The requirements stayed lab-independent: the lab's limits were noted for step 7 but did not narrow factor ranges.
- With no tool profile, the agent handed over the request and waited; it invented no candidates.
- The filter rejected K1 (an unregulated supply cannot hold 230 V ± 0.2 %) and K3 (no fast photodiode, hall light, no supply measurement), with recorded reasons. It said that G12, H10 and R01–R04 did not run.
- The classification rule was applied: the socket, the sphere and the power analyser are RI components, and the bulb is the test object.
- A real Test Case gap was found: the TC-GSC has no supply-to-bulb edge for the no-dimmer baseline (CR1).

**Gaps found, and the fix in the skill:**

| Gap | Fix |
|---|---|
| Files are to be written only after the final confirmation, but the hand-over needs the requirements file in step 7 | `SKILL.md`: with an RI-SC, write the requirements file at the hand-over, once the requirements are confirmed |
| The filter knew only pass and fail; the agent had to invent "unverified" for items the RI-SC does not state | `LAB.md`: met / failed / unverified; unverified items become open items of the ES seed, with the fallback if the lab cannot meet them |
| A test object the user brings is not in any candidate, and the agent changed the generator's realisation without a rule | `LAB.md`: add an E-SC component for it; the holder becomes an RI component; list every change next to the signature |
| A role used only as an observation point had no realiser, with no rule | `LAB.md`: allowed; the instrument there is an RI component |
| The agent wrote descriptions onto four RI-SC nodes in the configurations file (partly because the staged candidates listed lab components by reference only) | `LAB.md`: never write statements about RI-SC nodes; RI component jobs go in the ES seed's `setup` text |
| A note for another TS (run TS3 on the same held supply) had no place in the output | `OUTPUT.md`: *Notes for other Test Specifications* in the summary |

The fixes of interview 3 have not been re-tested. The staged generator's candidate format (E-SC containers whose realisations point at TC-GSC roles) is this test's assumption, not an agreed interface (open decision 3).
