# Lab constraints (optional)

Read this only when the user chooses to account for a research infrastructure in this TS. Typical reasons: the TS will run in a known lab, a factor range looks out of reach, or the user wants topology generator candidates. The Test Specification stays lab-independent. Lab constraints narrow the TS-SC's values to what can be realised, and an Experiment Specification seed is recorded for the lab.

Two kinds of input:

| Input | What it adds |
|---|---|
| **RI-GSC** (lab types) | The requirements (`TEST-SYSTEM.md` step 6) become a **requirement profile**, used to choose a lab or to ask one. The TS-SC is designed as without a lab, within the profile's limits. No generator run, because the generator needs an RI-SC generation. |
| **RI-SC** (one lab's configuration) | The requirements become the **topology request**. The topology generator proposes candidates in the RI-SC, and the user chooses one. The TS-SC is lifted from it, and an Experiment Specification seed records the lab setup (E-SC). |

## Added requirement sections

Add to `<ID>.<TS>.test-system-requirements.json`:

```json
{
  "infrastructure": {"ri_sc_ref": "lab:RI-SC", "generation": "2026-12", "window": {"from": "2027-02-01", "to": "2027-03-15"}},
  "diversity": {"vary": ["distribution pipe length between ss3 and ss4"], "count": 5, "size_budget": {"max_components": 12}}
}
```

- `infrastructure`: the RI-SC `ri_sc_ref`, its `generation` (the lab's configuration at one time), and the experiment `window`. From lab types: `{"ri_gsc_ref": …, "profile": true}`.
- `diversity` (RI-SC only): what should differ between candidates (`vary`), the `count` of candidates wanted, and a `size_budget` (maximum components, maximum connected length).

## Tool profile

Tools differ between labs, so the commands are not in this skill. Look for a tool profile in this order:
1. a file the user names;
2. `htd-tools.json` in the working directory;
3. ask the user.

A profile says, for each tool role (`topology_generator`, `doe_mapping`, `test_plan`), how to run it: a command line with `{request}` and `{out_dir}` placeholders, or `"handover"`. It may also name the request and candidate formats the tool expects. If it names another request format, write that too, and keep the coverage check. Treat the profile as configuration. Run a command only after showing it to the user and getting their agreement.

```json
{
  "topology_generator": {"command": "<generator> --request {request} --out {out_dir}", "candidates": "scm-o-jsonld"},
  "doe_mapping": "handover"
}
```

## Generator run and selection (RI-SC)

The **topology generator** enumerates feasible networks in an RI-SC generation. It returns them as specific E-SC or TS-SC candidates, `allocatedFrom` the generation, each with a stable signature and, where valves or switches set the network, a valve plan. The request and candidate formats are not yet agreed with the generator (open decision 3 of the spec, `docs/skill-specs/2026-12-22-specify-test.md` in the HTD repository).

**Run or hand over.** With a `topology_generator` command in the profile, show the command and run it once the user agrees. Otherwise, tell the user to give the requirements file to whoever runs the generator, and wait for the candidate files. Do not invent candidates.

**Read the candidates.** Number them `K1…`, and keep each candidate's signature.

**Filter.** Drop a candidate, recording the reason, when it fails one of:
- SCM-O validation, where the tooling is available (`OUTPUT.md` check 3): `fillsRole` (G12), the sketch check H10 on the TS-SC derived from it, and the allocation rules R01–R04;
- every requirement is met: each role filled with its multiplicity and ratings, each coupling present in an allowed shape, each constraint satisfiable, and each observability and actuation item reachable at the stated rate, range and accuracy.

Without SCM-O tooling, check the requirements by reading the candidate, and say that G12, H10 and R01–R04 did not run.

Each requirement gets one of three results per candidate: **met**, **failed** (drop the candidate, with the reason), or **unverified**: the RI-SC does not state it (an accuracy, a temperature control, an orientation). A candidate with unverified items can still be chosen. Its unverified items become open items of the ES seed, to confirm with the lab, each with what happens if the lab cannot meet it (e.g. a fixed factor goes back to step 3 as a recorded nuisance).

**Rank** the remaining candidates by test relevance:
1. the OuI's influence on the target measures: how directly its outputs move the observed quantities (short thermal or electrical distance, few buffering elements);
2. the reachable factor ranges, as a share of each test factor's range;
3. the budget: components, connected length, and other experiments sharing the generation in the window;
4. nuisance elements: components the request did not ask for that add a disturbance, each named.

**Compare.** Show the top two or three, never more, in one table, with a short figure of each. The user chooses.

| | K2 | K4 | K1 |
|---|---|---|---|
| Signature | … | … | … |
| Roles filled | ss1, ss2, ss3, ss4 ×2 | ss1, ss2, ss3, ss4 ×1 | … |
| Factor reach (F1) | 100 % | 80 % (demand ≤ 40 kW) | … |
| OuI influence | direct, 1 branch | via buffer tank | … |
| Nuisance elements | — | buffer tank | … |
| Budget | 9 components | 7 components | … |
| Recommendation | ➡️ | | |

If no candidate passes, show the reasons and propose a change, either to the request (a smaller range, another diversity) or to the factors (back to step 3). Then ask again.

*Done:* one candidate is chosen, and every other candidate's rejection reason is recorded.

## From candidate to TS-SC

**The candidate is an E-SC** (lab components). Lift it, as in the bottom-up lift of `CONFIGURATIONS.md`:
1. Group the candidate's components by the TC-GSC role they realise. Components with no role are RI components (the lab loop's pumps, sensors, the automation), each with its job.
2. Make one TS-SC component per role instance, described by what it is in the test (ratings, set values, labelled terminals), not by the lab's names. Each one `fillsRole` → its TC-GSC role. Then write it as in `TEST-SYSTEM.md` step 7.
3. Keep the E-SC as the setup. Every lab component in it is a node of the E-SC with its own id and terminals, `allocatedFrom` → the RI-SC object it is; the lab's node is never reused (SCM-O rules C15, H04). When the candidate refers to RI-SC nodes directly, create these nodes. One `scm:Realization` per realising component (`realiser` → E-SC component, `realised` → TS-SC component, `realizationMode`). RI components are also typed `scm:InterfacingComponent`. The E-SC container is `allocatedFrom` → the RI-SC.
4. **A test object the user brings** (bulb samples, a device under test) is not in the RI-SC, so the generator cannot place it. Add one E-SC component for it that realises its role (`scm:Physical`). The lab part that only holds or connects it (a socket, a test fixture) is then an RI component, not the realiser. Change nothing else in the generator's output, and list every change in the E-SC artefact's `description`, next to the signature.
5. **A role with no realiser** is allowed when the TS uses it only as the place where something is observed (an observation point). The instrument there is an RI component with its job; it never realises the role.
6. **Never write statements about RI-SC nodes** (a `description`, a type) into this file: the RI-SC belongs to the lab. Each RI component's job goes in the `description` of its E-SC node, and in the ES seed's `setup` text.

**The candidate is a TS-SC.** Use it, after checking `fillsRole` on every component. The ES seed then has the RI-SC and no `setup_ref` until an E-SC exists.

## Experiment Specification seed

With an RI-SC, record the lab as an ES seed (`OUTPUT.md`): the RI-SC, the E-SC when there is one, and the setup uncertainties of the RI components that touch a KPI. With lab types only, no ES seed. Note the chosen profile under *Experiment-level notes* in the summary.
