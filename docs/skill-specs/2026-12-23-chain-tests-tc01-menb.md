# Full chain tests: TC01 and MENB

2026-12-23. The first tests on cases other than LightDimmer, and the first through both skills: `grill-test-case` from the published template document, then `specify-test` on its export, each step with a fresh agent. The coordinating session played the user, answered only from the published documents, and said "not known" where they are silent. It accepted most recommendations, so these runs test the skills' output more than their handling of a user who disagrees.

| | TC01 | MENB |
|---|---|---|
| Source | `ERIGrid2/test-cases`, TC01 | `Examples/Multi-Energy-Benchmark` |
| Subject | on-load tap changer regulating a distribution network's voltage | voltage controller acting on a heat pump in a coupled heat and power network |
| Kind | verification, hardware, pass/fail | characterization, co-simulation, week-long profiles |
| Control function | no document | two filled ERIGrid2 forms, and a system configuration |
| `grill-test-case` | 3 rounds; 1 TS in the draft became 6 | 4 rounds; 1 TS became 3 |
| `specify-test` | TS1; 2 rounds and a confirmation | TS2; 2 rounds and a confirmation |

## Result

All four exports convert and pass `htdo-validate` without violations. The only warnings are H12 on test-bed characterizations, which qualify no criterion by design. An independent script confirmed that links resolve, that only the completed TS changed, that factors and KPI variables are grounded, and that requirements cover every role, signal, test factor and target measure. SCM-O's rules could not run during the interviews; they were run afterwards (below).

**Against sources the agents did not see (MENB).** The benchmark publishes its own Test Specification and source code.
- *Defects in the voltage controller's form that the agent found by tracing the pseudocode*, confirmed in the source code: the setpoint holds its last value inside the ±10 % band; the rounding is asymmetric, and nothing changes when the result is a whole number of steps; the thresholds are described the wrong way round.
- *Values the agent proposed where its documents have none*: setpoint step 5 kW, tank discharge 2 kg/s and update step 1 min match the published specification. The minimum time between switching does not (15 min proposed, 30 min published). All were marked assumed.
- *Coverage*: the published specification has "N/A" for uncertainty and stopping criteria and no KPI definitions; the skill's has both. The published one supplies the input time series; the skill's only describes them.
- One week, 70 °C and Mode 2 also agree, but were in the draft the agent was given.

**Worth keeping in mind for TC01:** the test needs a settable upstream voltage (88.5 to 112 %), while the planned lab experiment only switches parts of the grid. The agent kept this as an experiment-level note, so the Test Specification stayed lab-independent.

## Gaps in `specify-test`, and the fixes

| Gap | Seen in | Fix |
|---|---|---|
| `factors.json` had no form for transitions, values held during a step, coupled values, a nominal level, several locations, two handlings, an inconclusive zone, or validity rules; each agent invented its own | both | format 0.2-draft defines them (`OUTPUT.md`) |
| Defects in control function documents were found only because the agent thought of tracing them | MENB | `CONTROL-FUNCTION.md`: check the description against itself |
| Accepted values did not work together (no source heat for the heat pump in summer) | MENB | `TEST-SYSTEM.md`: check values together before proposing them |
| Characterization offered only space-filling and variance-based designs | MENB | `STEPS.md` step 5: paired comparison for the effect of something |
| Verification KPIs near the limit, or undefined in some runs | TC01 | `STEPS.md` step 4: verdict rules |
| Up to 14 questions in one round | MENB | `SKILL.md`: number the decisions; collect the values to confirm in one table |
| Same situation, one agent recommended `draft`, the other `settled` | both | `STEPS.md` step 8: `settled` only when no open value could change a factor, KPI or limit |
| No data sheet: may typical values be used? | TC01 | `CONTROL-FUNCTION.md`: yes, from a named comparable product, marked assumed |
| Signals of a controller that is not the OuI; an OuI that contains its actuator; measurement points the TC-GSC lacks; several instances of a role; a VA that is only partly varied | both | rules in `STEPS.md` and `TEST-SYSTEM.md` |
| H12 warnings and the `.ttl` file not explained | both | `OUTPUT.md` checks |

The new format was tested once: a fresh agent wrote both factor files from the readable summaries and the format section alone. It invented no keys and arrived at the same factors, KPIs and signals. The ambiguities it reported were then fixed. The other fixes have not been re-tested.

## Findings on `grill-test-case`, and the fixes

Reported independently by both agents unless marked.

| Finding | Fix |
|---|---|
| Test-bed characterizations (`TS0`) trigger H12, unexplained; does a P cell count? | `QUALIFICATION.md`: a prerequisite-only TS earns its place; H12 is expected and reported as such |
| The `scmd:` domains are not listed; ICT and medium voltage were improvised | `EXPORT.md`: table of domains with their semantics |
| A test bed has no place in a figure cut from the SuT | `QUALIFICATION.md`: its own figure, titled `Test bed: <TS ID>` |
| A mixed draft fits no entry; a planned Experiment Specification is lost | `SKILL.md`: entry *Mixed draft*; `EXPORT.md`: a text-only ES seed |
| What may be asked in round 1 of a mostly filled draft | `SKILL.md`: a failing field is asked about once the fields it depends on are settled; more per round on request |
| Author not known | `TEMPLATE.md`: an organisation is valid; else leave it out and list it as open |
| With / without comparison: VA or parameter? (TC01) | `TEMPLATE.md`: a controllable VA with two levels |
| A QA over several metrics (MENB) | `EXPORT.md`: one node per metric, `QA2.TM1` |
| An assumed number in `result_quality` (MENB) | `EXPORT.md`: marked in the text |
| Multiplicity has no property (MENB) | `EXPORT.md`: in the component's name |

## SCM-O validation, run afterwards

`scmo.htd_alignment validate` (modules core, domains, gsc, realisation, htd) on all exports, G12 and H10 included:
- no violation or warning on both LightDimmer examples and the TS2 and TS4 interview outputs;
- no violation on TC01 and MENB. Warnings: D05 (the improvised ICT domain has no parent) and D02 (a direction on a thermal terminal, for ambient temperature). Both come from `grill-test-case` and are fixed by the domain table;
- the lab-branch output (LightDimmer TS1) was **wrong**: its E-SC reused the lab's own nodes (C15, H04). `LAB.md` now asks for E-SC nodes of their own, each `allocatedFrom` its RI-SC object.

The new rules were applied to copies of the TC01, MENB and TS1 exports. TC01 and MENB then give only the expected H12 warnings; TS1, with its E-SC and the RI-SC file, gives none. (The staged lab configuration also had terminals joined twice, C11; that was corrected in the test data.)

**Export test.** A fresh agent wrote the TC01 export from the readable Test Case and the updated instructions alone. It passes HTD-O and SCM-O validation with only the expected H12 warnings, and applied the new rules for domains, the planned experiment, the author, test beds and with / without comparisons. The ambiguities it reported were then fixed in `EXPORT.md`. The changes to the interview itself (mixed drafts, round 1) have not been re-tested in an interview.

## Test design as DoE toolbox configurations

The owner then decided that the design is written in the terms of the ERIGrid 2.0 DoE toolbox, so the `factors.json` 0.2-draft described above is superseded (`DOE.md`, `factors.json` 0.3-draft).

Every sampling strategy was run in the toolbox (`e18b38e`) with nine combinations of factor forms. `DOE.md` states the forms that work, and two traps: `extreme_points` fails on whole-number bounds, and fractional levels are silently cut to whole numbers. The LightDimmer example and first drafts of both cases ran through `toolbox_start.py` with the expected number of runs. The drafts showed a good fit: `OAT` is TC01's "one disturbance at a time", and `OAT` over facility size and dead band gives MENB's eight cases per season.

A fresh agent then rewrote both designs from the readable summaries, `DOE.md` and `OUTPUT.md`. All five configurations ran in the toolbox.
- **TC01:** three `OAT` studies, one per measurement source. All nine conditions that test the operation time are kept; the partial steps (94 and 106 %, half load, half generation) are not, because `OAT` has only the baseline and the two bounds.
- **MENB:** two paired `OAT` studies. They coded the season as a factor, which lost the size and dead-band comparisons in winter and summer. `DOE.md` now says that the criteria decide the number of studies: with one pair per season (six configurations), all 24 runs of the original design are back.

The ambiguities it reported were fixed. Step 5 was then tested in an interview (below).

## Interview on the design step (MENB TS2), with a user who disagrees

2026-12-24. A fresh agent took over at step 5, with steps 1 to 4 settled and every trace of the earlier run design removed. The slope was a varied factor again. Three rounds.

| Round | User | Agent |
|---|---|---|
| 1 | — | `OAT` pairs with and without the controller, one per season: the original design, found again, with seasons kept as separate studies. Asked whether a fixed power limit would do the same as the controller |
| 2 | wants to know what matters most and whether the best band depends on the size; seasons as 1, 2, 3; four sizes; claims that one week is too short for 300 to 900 runs | `sobol` with corners, all three factors together; corrected the budget (about 1760 runs fit); refused the seasons as a range after trying it; showed that four levels are not possible, and reports results at the four sizes instead; asked what "best" means |
| 3 | insists on the season range, rounded in a script | accepted, because the criteria are then answered; raised the samples from 16 to 48, gave the exact rounding rule, and named the costs |

**Result:** two paired configurations with 80 runs each, 148 simulated per repetition, 10 to 11 repetitions within the budget. They run in the toolbox; run k has the same factor values in both.

**One mistake:** 48 samples is not a power of two, and versions of the toolbox that round it up would have exceeded the budget. `DOE.md` gave the rule without the reason.

**Fixes:** the reason for powers of two; the budget as a question of the first round; enough runs per condition; a strategy for "what matters most, and does it depend on"; a section *When the user wants it differently* (codes with rounding, three alternatives as levels, four or more values, the best setting); a warning that two factors with levels always change together; stop rules, seeds and copied runs in `factors.json`; how to pick up a session at a later step. These fixes have not been tested again.

## Interview on the design step (TC01 TS1), with a user who disagrees

2026-12-24. Set up like the MENB interview, on a hardware test with pass/fail criteria. The fixes from the MENB interview were in place. Three rounds.

| Round | User | Agent |
|---|---|---|
| 1 | — | three questions (supply steps, load and generation steps, line loss), each with one configuration per measurement source; asked for the budget and did the sum (171 runs, 11.5 h); calculated that only 3 or 4 of 12 supply steps test the operation time |
| 2 | one day of 7 hours; 6 samples; more tests of the operation time; no line loss at full generation, "because it only lowers the voltage"; the source as a factor 0, 1, 2 | supply steps **across** 100 %, so that every one leaves the limits; refused 6 samples; corrected the claim (the voltage rises); tried the source as a factor and refused it, because the largest steps are lost; a change request for fewer repetitions; asked what voltage the equipment can take |
| 3 | equipment limits of 185 to 276 V; start at 97 and 103 %; every step must still leave the limits | changed only the smaller step, as allowed; wrote the files and named what is lost |

**Result:** nine configurations in three paired sets, 8, 5 and 2 runs per source: 93 runs with repetitions, 6.2 h. They give these run counts in both versions of the toolbox, the runs of a set are identical, and every link in `factors.json` resolves.

**Compared with the earlier design** (48 conditions, one repetition count for all): 45 conditions. The operation time is tested by 24 of them, against 9 before. The partial steps (94 and 106 %, half load, half generation) are not in it.

**Weak points**
- With local measurement, the tap ends at its last position in all (agent) or most (rough check, 5 to 7 of 8) supply steps, so they hardly test hunting, which the user had asked for. The agent said so only after writing the files, although 12 spare runs were left for it.
- "Every step leaves the limits" rests on assumed network data. In the rough check it held for two of three assumptions about the voltage drops; in the third, one step stays just inside. The agent lists this as something to confirm in the first runs.

**Fixes:** estimate how many runs really test each criterion, and report a loss before writing; equipment limits; steps across the nominal value; fewer repetitions than a QA asks for; levels only with `distribution_and_discrete` (the public toolbox drops the third value of a plain list without a warning); naming of shared entities, two VAs in one factor, conditional go-aheads and missing files of earlier steps. These fixes have not been tested again. Of the MENB fixes, the budget question, the power of two and the answer on three alternatives were used here and worked.

## The same interview again, with the fixes (TC01 TS1)

2026-12-25. A new agent, the same files and request, and a user with the same constraints and the same wrong claims. Before the run, the examples that the fixes had taken from TC01 were replaced by neutral ones, so the skill did not contain the answer. Three rounds.

| | First interview | With the fixes |
|---|---|---|
| How many runs test each criterion | for the operation time only | table per criterion, study and source, from round 1 |
| Tap at its end position hides hunting | found; the loss with local measurement was reported after writing | found in round 1; every version designed for it |
| Steps in between | dropped | 3 per source |
| Equipment limits | asked in round 2 | asked in round 1; a rule for stopping a run added |
| Supply steps that leave the limits *(calculated)* | 8 of 8, by at least 0.9 % | 8 of 8, by at least 1.5 % (the user asked for 1 %) |
| Supply steps with room to overshoot, local measurement *(calculated)* | 0 of 8 | 4 of 8 (counted before the last change of the step), plus the 3 in between |
| Runs, lab time | 93, 6.2 h | 102, 6.8 h |

Both runs corrected the wrong claims (6 samples, the line loss, the source as 0, 1, 2) and found the same main idea, supply steps across the nominal value. The skill now describes such steps, so the second agent did not find that part unaided.

**Result:** nine configurations with 12, 5 and 2 points per source. They give the same runs in both versions of the toolbox, the runs of a set are identical, and every link in `factors.json` resolves.

**Independent rough check** with three assumptions about the voltage drops: all 8 extreme steps leave the limits in each, but once by only 0.5 %, and once the highest voltage is 277 V, just above the equipment's 276 V. 5 of 8 have room to overshoot with local measurement. The agent lists the check on the real transformer as open, and a start position of the tap that would exceed the equipment's lower limit.

**Weak points:** only 12 minutes are left in the lab day, and the loads and the generator come within 3 to 4 V of their limits.

**Fixes:** the margin compared with the uncertainty, the start procedure, stopping a run, the first `sobol` point, steps given by size and midpoint, and different numbers of repetitions within a study. These are small additions and have not been tested again.

## The MENB interview again, with the fixes (MENB TS2)

2026-12-25. A new agent, the same files and request, and the same user: rejects one-at-a-time, wants the season as a number and four sizes, has the budget wrong, insists on rounding the season in a script. Three rounds. The section *When the user wants it differently* came from the first MENB interview, so this run tests whether that guidance works, not whether an agent finds it alone.

| | First interview | With the fixes |
|---|---|---|
| Do the runs test the criteria? | not asked | table per criterion and season, from round 1 |
| Slope of the controller | varied in the three season weeks | found to have almost no effect there; a summer week with 25 % of the demand added, where it can show |
| Self-consumption and export (TCR1a, TCR1b) | season weeks only | the season weeks have almost no PV surplus; tested in the added week |
| `sobol` samples | 48 (not a power of two) | 16 per condition offered, 64 written for the season version |
| Budget | corrected in round 2 | asked in round 1, corrected in round 2, warm-up included |
| Four sizes | read from the meta-model | the script sets each run to the nearest of the four sizes |
| Result | 2 configurations, 80 runs each | 4 configurations: 80 and 80, 24 and 24 runs |
| Repetitions | 10 to 11 | 10, and up to 26 in the added week; at most 1648 runs, 157 of 168 h |

**Checked:** the run counts in both versions of the toolbox, equal points within each pair, all links, the runs per season after rounding (23, 32, 25), and the lack of corner points in the transition season, which the agent had named as a cost.

**Independent rough estimate** of the PV surplus, for three assumed levels of midday demand: self-consumption is 97 to 100 % in all season weeks, with the heat pump at rated or at minimum power. The slope would move the setpoint by at least one step in at most 0.6 % of the hours, against 3 to 4 % in the added week. This supports the agent's finding. The real load profile is not in the notes.

**Weak points:** several QA3 limits (voltage spread, line loading) are expected to be missed in the season weeks with 10 repetitions; the agent wrote a change request for the cap (CR4). The season version costs 80 runs more than one study per season and has no corner points in the transition season; the user chose it knowing this.

**Fixes:** snapping to the nearest allowed value; a safe rounding rule (`sobol` gives values of exactly 2.5); counting runs per alternative after rounding; the nominal case is not among the `sobol` points; an added study where the effect can show; change requests for a VA that does not allow what the study does; different seeds for independent inputs. Not tested again.
