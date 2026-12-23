# LightDimmer.TS3: Characterize dimming range and flicker across bulb types

Test Specification of Test Case **LightDimmer**, version 1.0, status **draft**. Completed with the `specify-test` agent skill from the `grill-test-case` seed, without lab constraints. Machine-readable: `LightDimmer.test-description.json` (node `ld:TS3`), `LightDimmer.configurations.jsonld` (TS-SC `ld:TS3-SC`), `LightDimmer.TS3.doe.incandescent.json` and `LightDimmer.TS3.doe.led.json` (DoE toolbox configurations), `LightDimmer.TS3.factors.json`, `LightDimmer.TS3.test-system-requirements.json`.

Values marked _(assumed)_ are not in the Test Case; they were set in the session.

## 1. Test Specification

| Field | Content |
|---|---|
| Reference to Test Case | LightDimmer; PoI2 (characterization). Qualifies TCR2 (Q), contributes to TCR1b (C, with the TS1 baselines). After TS2. |
| Title of Test | Characterize dimming range and flicker across bulb types |
| Test Rationale | Characterizes how the dimmer's dimming range and the resulting light flicker depend on the bulb type (PoI2). Runs after TS2 has verified the dimmer's functions. |
| Specific Test System | TS-SC `LightDimmer.TS3`, figure below |
| Target measures | TM1 Brightness [lm], TM2 Relative dimming range [%], TM3 Pst_LM [1] (KPI table) |
| Input and output parameters | Inputs: hold sequences on the button (`S:button_contact`), F1 bulb type, F2 dimming level. Outputs: luminous flux and light waveform of the bulb, the dimmer's output RMS voltage (`S:dimmed_output`), supply voltage and ambient light (recorded nuisances). |
| Test Design | Two paired studies, one per bulb type (F1); in each, the dimming level (F2) is sampled over its whole range, and every bulb sample (F3) gets every level; 3 repetitions _(assumed)_; study, factor and KPI tables below |
| Initial system state | Supply on at 230 V / 50 Hz, bulb sample installed, dimmer off, room darkened and the ambient light recorded; the bulb warmed up at 100 % until its flux changes by less than 0.5 % over 15 min _(assumed)_ |
| Evolution of system state and test signals | Per sample and repetition: on at 100 %, then hold to each level of the study in turn, from high to low; at each level settle 60 s, record the flux over 10 s and the light waveform over the Pst_LM observation interval; off |
| Other parameters | Dimmer as delivered, no configuration; LED samples marked dimmable for phase-cut dimmers |
| Temporal resolution | 1 s for flux, output RMS voltage, supply voltage, ambient light; light waveform as IEC TR 61547-1 requires (open), well below the dimmer's 10 ms half-cycle |
| Source of uncertainty | F3 bulb sample (VA4), F4 supply voltage (VA1), F5 ambient light (VA2); the level is reached by holding the button without a level readout, so it varies between runs, checked by the output RMS voltage _(assumed limitation)_ |
| Suspension / Stopping criteria | Stop when all samples, levels and repetitions are recorded. Suspend if the bulb fails to turn on or to dim, the supply is outside 230 V ± 10 % (C2), or the bulb exceeds the dimmer's rated load (C1). |

```mermaid
---
title: "TS-SC: LightDimmer.TS3"
---
flowchart LR
  ss1["ss1: LV supply 230 V / 50 Hz"] -- "electrical: 230 V AC" --> ss2
  ss2[["ss2: Light dimmer (OuI)"]] -- "electrical: dimmed AC, 0-230 V RMS" --> ss3["ss3: Bulb sample: incandescent 60 W or dimmable LED 8 W"]
  ss4(["ss4: Operator"]) -- "haptic: hold sequences" --> ss2
  ss3 -- "photometric: light (flux, waveform)" --> ss4
  ss5(["ss5: Ambient light, darkened room"]) -- "photometric: ambient light" --> ss4
```

## 2. Signals, factors, KPIs

There is no control function description for the dimmer. The signals are read from the Test Case's FuI specifications and the SuT figure, so every rate and range is _(assumed)_.

| Signal | In/out | Unit | Range | Update rate | Bound to | Class | Note |
|---|---|---|---|---|---|---|---|
| `S:button_contact` | in | 1 | released / pressed | event, ~10 ms | ss2: Light dimmer, t3 | test signal | hold sequences set F2 |
| `S:mains_voltage` | in | V | 207–253 | 50 Hz | ss1: LV supply, t1 | observed | recorded for F4 |
| `S:dimmed_output` | out | V | 0–230 | half-cycle, 10 ms | ss2: Light dimmer, t2 | observed | sets and checks F2 |
| `S:stored_level` | internal | % | 0–100 | on switch-off | — | internal | level memory; FuI3 is verified in TS2 |

| Factor | From | Variable (grounded) | Range / levels / distribution | Ctrl | Role | Handling | Provenance |
|---|---|---|---|---|---|---|---|
| F1 | VA3 | bulb type at ss3 | {incandescent 60 W, dimmable LED 8 W} | controllable | test factor | — | stated_in_source (ratings assumed) |
| F2 | — (CR1) | dimming level: output RMS voltage at ss2.t2 between the lowest reachable (0) and undimmed (100) | [0, 100] % | controllable | test factor | — | assumed |
| F3 | VA4 | bulb sample at ss3 | 5 samples per type | uncontrollable | nuisance | block | assumed |
| F4 | VA1 | supply voltage at ss1.t1 [V] | normal(230, 11.5) | uncontrollable | nuisance | record | stated_in_source |
| F5 | VA2 | ambient light at ss5.t1 [W/m² eq.] | [100, 1000] | uncontrollable | nuisance | record | stated_in_source |

| KPI | For TM | Expression | Over time | Over runs | Unit | Direction | QA |
|---|---|---|---|---|---|---|---|
| KPI1 | TM1 Brightness | `Phi` at ss3.t2 | mean over 10 s steady window | mean per type and level, 95 % CI | lm | none | QA2 |
| KPI2 | TM2 Relative dimming range | `100 * Phi(level 0) / Phi_baseline_TS1` | mean over 10 s | mean per type, 95 % CI | % | none | QA2 |
| KPI3 | TM3 Pst_LM | Pst_LM of the light waveform, IEC TR 61547-1 | per observation interval, per level | mean per type and level, 95 % CI | 1 | none | QA4 |

| Study | Question | Varied (form) | `doe_type`, samples | Runs × repetitions | Baseline | Paired with |
|---|---|---|---|---|---|---|
| `incandescent` | TCR2, TCR1b for the incandescent bulb | F2 [0, 100] % | `sobol`, 8, with extreme points | 10 × 3, per bulb sample | level 100 %, TS1 baselines | `led` |
| `led` | the same for the LED bulb | F2 [0, 100] % | `sobol`, 8, with extreme points | 10 × 3, per bulb sample | level 100 %, TS1 baselines | `incandescent` |

A dependency on one continuous factor is sampled over its range rather than at chosen levels; the extreme points add the lowest level, which KPI2 needs, and the undimmed one. Bulb type is a name, so each type is its own study, with the same levels in both. Result quality: 95 % confidence intervals per bulb type and level (QA2, QA4).

## 3. Test system

Designed from `LightDimmer.TS3.test-system-requirements.json`, without lab constraints, so there is no candidate comparison and no Experiment Specification seed. Every role, signal, test factor and target measure is covered by a requirement, and every requirement is met by the TS-SC.

## 4. Open questions, change requests, experiment-level notes

**Open questions**
- Rated load of the dimmer (constraint C1), from its datasheet.
- Sampling rate and observation interval of Pst_LM, from IEC TR 61547-1 (temporal resolution, KPI3).
- Whether 5 samples per type is enough for the 95 % CI of QA2 and QA4, once TS1 gives the spread of the baselines.

**Test Case change requests**
- **CR1**: add a controllable VA *Dimming level* (lowest reachable to undimmed) for PoI2, acting on ss2. TCR2 judges flicker per dimming level, but no VA carries the level. Until it is added, F2 is varied without a VA.

**Experiment-level notes**
- Flux and light waveform need a photometric setup that can measure both on one bulb (e.g. an integrating sphere with a fast photodiode); the light flickermeter of IEC TR 61547-1 for Pst_LM.
- A stable, regulated supply narrows F4; then record it rather than leave it free.
