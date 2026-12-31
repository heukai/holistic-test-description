# Both skills end to end: from a request to evaluated runs

Date: 2026-12-31. A new Test Case, taken from a short request to a verdict: `grill-test-case`, then `specify-test` for its first Test Specification, then a run script, the simulations and the evaluation. The subject is the control of a district heating source: a temperature feedback controller against two fixed set-points. The simulator and the system description are private, so this record has no files, names or results of the network.

The user's answers in both interviews were given by an agent on the user's behalf, who also wrote the run script. So the run tests the files and the method, not how a person copes with the questions.

## What was done

| Step | Result |
|---|---|
| Test Case | both validators pass, one expected warning (H08, a metric that is only reported) |
| Test Specification | nine studies (one `extreme_points`, eight `OAT` in four pairs), 60 listed and 44 different runs, six load steps in each run |
| Preparatory checks | gains and set-points calculated again from the files, all accepted |
| Runs | 44 of 44 valid, none repeated |
| Evaluation | by the rules fixed before the first run: one criterion *inconclusive* (it passes in one operating condition and not under every uncertain model value in the other), one *does not matter* |

The run script took every number from the files. The results agreed with the expectations written down before, apart from small differences.

## What the run showed about the files

| Finding | Fix |
|---|---|
| Load profile, set-points per condition, checks with their limits, constants and the simulator's settings had no key, and were hidden as JSON inside `note` | `factors.json` 0.5-draft: `profiles`, `periods`, `values`, `preparation`, `constants`, `copies`, `per_repetition`; a file of its own for the simulator, `run-map.json` |
| A power was meant in W, the simulator gives kW, and nothing said so | units on KPI variables and in the run map |
| "The source is at its limit" was only a remark, although it explained the worst result | a mark needs a rule for what it does to the outcome |
| A comparison was marked as not like for like without saying which alternative fell short; the reference had no margin | `comparable_if`, tested for both partners under every condition |
| A validity limit was below the simulator's own rounding and would have rejected every run; only a dry run from the files showed it | the dry run is a check of its own |

Other fixes in `specify-test`: how far planning calculations may go; expected results written down first; what runs a fit needs; which tables may be shortened in a round.

Fixes in `grill-test-case`: a request that comes with a finished system description; one role with several implementations; comparing a simulation with a lab; compared tests differ in one thing only; a metric must be able to respond to its factor; whether assumed limits can be met; the expected H08 warning; which fields are lists; data passed from one test to another.

## Checked

- The files of the run were converted to 0.5 and a generic script built every run from them: 44 of 44 are identical to the runs that were done.
- The LightDimmer example follows 0.5.
- **Not tested:** the new wording in an interview, and conditions, rounding rules and changing random seeds in a real run (this one had only fixed times and no random inputs).
