---
title: ESC Rev A Verification Status
type: synthesis
created: 2026-07-12
updated: 2026-07-12
sources: ["[[STM32 Custom ESC]]", "[[src-esc-design-spec]]", "[[src-esc-power-components]]"]
tags: [esc, qspice, skidl, kicad, verification]
---

# ESC Rev A Verification Status

Rev A is electrically and mechanically defined as a bench-validation design, but it is **not released for schematic generation, PCB placement, flight, or a continuous-current claim**. The authoritative SKiDL/KiCad gate is closed because the nominal official-model GaN stress test fails and vendor-equivalence, rail, and corner evidence is incomplete.

## Controlled Package

The engineering package is `hardware/esc/`:

- `design/requirements.md` contains testable `ESC-REQ-*` requirements and identifies bench-only requirements.
- `design/circuit-definition.md` defines exact values, ratings, MPNs, stable nets, safe states, and resolved red flags.
- `design/bom.csv` lists every reference, including DNP options, with exact MPN, package, footprint, lifecycle/source note, and substitution policy.
- `design/pinouts.csv` and `design/pinouts.md` audit every semiconductor pin. The export contains all 100 physical pins of `STM32G474VET6` and every supply, ground, reserved, and unused-pin treatment.
- `sim/testbenches/` contains QSPICE `.cir` decks; `sim/criteria.json` freezes limits and criticality before execution.
- `reports/` contains one report per test group and `verification-matrix.md` as the master release view.
- `skidl/design_data.py` is the controlled component and semiconductor-connectivity metadata. Full passive connectivity and authoritative KiCad generation remain gated until the critical simulations pass.

## Current Automated Results

| Test | Status | Result or blocker |
| --- | --- | --- |
| QSPICE tool smoke | `PASS` | Batch QSPICE and QPOST measurement flow works. |
| `LMR51610` startup | `BLOCKED` | TI model is PSpice-encrypted and is not executable by QSPICE. |
| Downstream 3.3 V/reference rails | `BLOCKED` | The pessimistic behavioral load case dips `IREF_1V65` to 1.615 V versus the 1.625 V limit; a compatible regulator/reference model or bench signoff is required. |
| `INA241A2` DC gain/corners | `BLOCKED` | Nominal result exists, but every stepped tolerance/temperature corner is not yet evaluated independently. |
| `INA241A2` PWM recovery | `PASS` | Output is inside the ADC guard band at `1.5 us`; this changed the sample-delay requirement from `1.0 us` to `>=1.5 us`. |
| Overcurrent window | `BLOCKED` | Nominal trips are about `+94.1 A` and `-94.3 A` with no 60 A false trip; temperature/tolerance, delay, and noise corners remain. |
| VBUS/ADC protection | `PASS` | 40 V maps to about 3.14 V; the declared 60 V transient remains inside the simulated ADC/clamp limits and recovers. |
| Analytical loss deck | `PASS` | Declared worst-case estimate is about 40 W total, including 29.2 W hot-FET conduction and 5.4 W in the three shunts. This is not a thermal or current rating. |
| `LMG1210` PWM mode | `PASS` | Nominal model has no overlap, `7.96/6.93 ns` dead times, and bootstrap margin in the declared deck. PWM mode is provisional A. |
| `LMG1210` independent-input mode | `BLOCKED` | Optional A/B deck is not required for release if PWM mode passes all final corners; its QPOST measurement run timed out. |
| EPC2302 model sanity | `BLOCKED` | The hashed official aggregate model parses and gives 70.2 A at 0.1 V/5 V gate and a 2.03 V 1 A threshold; equivalence to the product-page V2 model/reference curve remains open. |
| EPC2302 double pulse | `FAIL` | The official aggregate model reaches about 145.5 V `VDS` at the nominal 60 A/3 nH/1 Ohm point, above the 80 V limit and 100 V rating. |
| GaN mitigation candidates | `MIXED` | 4.7 Ohm, 10 Ohm, and 10 Ohm plus 330 pF snubber each violate a voltage/gate limit. A simulation-only 10 Ohm plus 5 pF Schottky clamp passes one nominal point at 72.3 V/−0.451 V but is not a circuit selection. |

A test is `PASS` only when every required declared corner passes. Missing models, simulator incompatibility, convergence errors, and incomplete corner extraction are `BLOCKED`; they are never counted as passes.

## Release Decision

The provisional mode decision is `LMG1210` PWM mode with one `PWM_*`, one independent active-high `DRV_EN_*`, and `88.7 kOhm` on both dead-time pins. This remains provisional until the aggregate-model 145.5 V failure is remediated, V2 equivalence is resolved, and the complete layout-parasitic plus physical double-pulse work shows an adequate no-overlap and voltage-stress window.

The SKiDL release command checks the QSPICE summary, circuit revision, every critical test status, a hashed official EPC2302 model source, and full source readiness. It currently exits with `RELEASE GATE CLOSED`; therefore no authoritative KiCad schematic has been generated. A review-only semiconductor connectivity export is not permission to place or route a PCB.

## Hardware-Only Gates

- Differential-probe double-pulse testing for `VDS`, `VGS`, false turn-on, bootstrap behavior, dead time, and snubber tuning.
- Layout-parasitic and EMI validation, including DShot and current-sense immunity.
- Forced-air thermal ramp covering FETs, shunts, DC-link capacitors, copper, vias, and phase/battery terminations.
- Low-voltage/current motor identification and contained staged FOC testing before any propeller load.

These gates are mandatory because simulation cannot establish PCB parasitics, cooling performance, assembly quality, or a safe 60 A operating duration.

## Next Engineering Actions

1. Obtain the EPC2302 V2 PSpice model or written vendor equivalence for the hashed aggregate model, then reproduce an EPC reference curve. The supplied Q4 2024 KiCad cross-reference already maps EPC2302 to the hashed `D0606F_100V` footprint.
2. Obtain a QSPICE-compatible `LMR51610` model or validate the rail on an evaluation module/bench with the same input, inductor, capacitance, and load envelope.
3. Expand INA241 and overcurrent extraction so every tolerance/temperature/noise/delay corner produces its own pass/fail row.
4. Sweep loop inductance, gate resistance, snubbers, bus/current, and temperature to remediate the 145.5 V nominal failure; freeze PWM mode only if every critical corner then passes.
5. Open the SKiDL gate, add full passive connectivity and controlled local footprints, then run SKiDL ERC and KiCad 9.0.6 ERC before manual schematic review.

## Related

- [[STM32 Custom ESC]]
- [[Build Safety and Bring-Up]]
- [[ESCs and DShot]]
