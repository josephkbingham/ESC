---
title: STM32 Custom ESC
type: concept
created: 2026-06-28
updated: 2026-07-12
sources: ["[[src-esc-design-spec]]", "[[src-stm32-motor-control-docs]]", "[[src-betaflight-dshot-docs]]", "[[src-component-vendor-specs]]", "[[src-esc-power-components]]"]
tags: [stm32, esc, motor-control, dshot, gan]
---

# STM32 Custom ESC

The active custom ESC design is a single-channel 6S GaN validation ESC for one 3-phase BLDC quadcopter motor. It is a bench validation project, not the first aircraft ESC. The [[SpeedyBee F405 V3 Stack]] should still be used for the initial airworthy [[QuadBee v1.0]] build.

The design goal is to de-risk GaN switching, high-current current sensing, STM32G4 PWM/ADC timing, DShot input, sensorless FOC firmware, protection behavior, and thermal/layout strategy before any multi-motor scaling.

## Current Design Baseline

| Area | Baseline |
| --- | --- |
| Device scope | Single-channel validation ESC for one 3-phase BLDC motor |
| Input | 6S LiPo, `25.2 V` fully charged |
| Motor target | `1300 KV` quadcopter motor, aligned with [[EMAX ECO II 2807 1300KV]] class |
| Power target | `60 A` motor-channel validation target; not yet a proven continuous rating |
| Power stage | Six `EPC2302` 100 V GaN FETs in a 3-phase inverter |
| Gate drivers | Three `TI LMG1210` half-bridge drivers |
| Controller | `STM32G474VET6`, LQFP-100 |
| Current sensing | Three `0.5 mOhm` inline phase shunts, one per phase |
| Current amplifiers | Three `INA241A2`, `20 V/V` gain, PWM-rejection current-sense amplifiers |
| Control target | Sensorless FOC with synchronized phase-current sampling |
| PWM | `48 kHz` center-aligned PWM |
| Current loop | `48 kHz` FOC current loop |
| ESC protocol | DShot300 first; DShot600 target after bring-up |
| Board | `70.0 mm x 55.0 mm` PCBA, `1.6 mm` 6-layer PCB, 2 oz outer copper / 1 oz inner copper |
| Battery connection | Soldered `8 AWG` pigtail; external QS8 anti-spark connector assumed |
| Motor connection | Direct-solder U/V/W motor phase pads |

## Architecture

`Flight controller DShot -> STM32G474VET6 FOC firmware -> 3x LMG1210 half-bridge drivers -> 6x EPC2302 GaN inverter -> motor`

Feedback and protection flow back into the STM32 through:

- three amplified inline phase-current signals
- DC bus voltage feedback
- optional DC bus current feedback
- optional phase-voltage feedback for observer diagnostics
- NTC thermal monitoring near the power stage
- gate-driver and comparator fault inputs

## Defined Parameters

These parameters are either directly specified by `raw/esc specs.md` or calculated from those values.

### Timing

| Parameter | Value | Note |
| --- | ---: | --- |
| PWM frequency | `48 kHz` | Center-aligned complementary PWM |
| PWM period | `20.833 us` | `1 / 48000` |
| Half-carrier interval | `10.417 us` | Useful for center-aligned sampling planning |
| FOC current-loop interval | `20.833 us` | One current-loop update per PWM period |
| DShot300 bit time | `3.333 us` | `1 / 300000` |
| DShot300 16-bit frame time | `53.333 us` | Before any inter-frame gap or telemetry handling |
| DShot600 bit time | `1.667 us` | `1 / 600000` |
| DShot600 16-bit frame time | `26.667 us` | Before any inter-frame gap or telemetry handling |

The `48 kHz` figure is nominal. From the STM32G474 `170 MHz` timer clock, exactly `48.000 kHz` center-aligned PWM is not integer-divisible: `170 MHz / (2 x 48 kHz) = 1770.83` counts. An ARR of `1770` gives `48.023 kHz`. Pick the timer configuration first, then derive every firmware timing constant from the actual register values, not from the nominal `48 kHz`.

### Current Sense Amplifier Selection

Use `INA241A2` for the three inline phase-current channels. This part is a current-sense amplifier, not a gate driver; the gate driver remains `LMG1210`.

If the Flux library does not include `INA241A2`, create or import the `INA241A2` symbol/footprint/model rather than substituting `INA240A2`. `INA240A1` can be used only as a temporary analysis placeholder for the same nominal gain; it is still not the preferred design part.

| Part | Gain | Common-mode range | Bandwidth and slew | Fit |
| --- | ---: | --- | --- | --- |
| `INA241A2` | `20 V/V` | `-5 V to 110 V` | `1.1 MHz`, `8 V/us` | Preferred for this 6S GaN phase-current sense path |
| `INA240A2` | `50 V/V` | `-4 V to 80 V` | `400 kHz`, `2 V/us` | Not a drop-in choice for the current scaling |
| `INA240A1` | `20 V/V` | `-4 V to 80 V` | `400 kHz`, `2 V/us` | Same nominal gain as the target, but lower voltage, speed, and accuracy margin |

`INA240A2` would make the existing `0.5 mOhm` shunt transfer `25 mV/A`, so `+/-60 A` would swing `+/-1.5 V` around the reference and `+/-100 A` would demand `+/-2.5 V`. That is too much for a `3.3 V` ADC mid-reference design. The selected `INA241A2` keeps the intended `10 mV/A` transfer and has better common-mode, CMRR, accuracy, bandwidth, and slew-rate margin for high-dV/dt PWM current sensing.

### Current Sense Scaling

| Parameter | Value | Calculation |
| --- | ---: | --- |
| Shunt resistance | `0.5 mOhm` | From spec |
| Amplifier gain | `20 V/V` | From spec |
| Amplifier transfer | `10 mV/A` | `0.0005 ohm x 20` |
| Output at `60 A` | `0.6 V` from reference | `60 A x 10 mV/A` |
| Output at `80 A` | `0.8 V` from reference | `80 A x 10 mV/A` |
| Output at `100 A` | `1.0 V` from reference | `100 A x 10 mV/A` |
| Nominal zero-current reference | `1.65 V` | Mid-supply reference assumption from raw spec |
| `+/-60 A` ADC span | `1.05 V` to `2.25 V` | With `1.65 V` offset |
| `+/-80 A` ADC span | `0.85 V` to `2.45 V` | With `1.65 V` offset |
| `+/-100 A` ADC span | `0.65 V` to `2.65 V` | With `1.65 V` offset |
| 12-bit ADC current step | about `0.0806 A/count` | `3.3 V / 4096 / 10 mV/A`; before noise/filtering/error |

The ADC range has theoretical headroom beyond `+/-100 A`, but that is not a safe operating limit. Real limits come from shunt pulse rating, amplifier behavior, comparator threshold, FET SOA-like switching stress, PCB copper, connector heating, and thermal validation.

### Shunt Thermal Load

| Current | Dissipation per shunt |
| ---: | ---: |
| `60 A RMS` | `1.8 W` |
| `80 A RMS` | `3.2 W` |
| `100 A RMS` | `5.0 W` |

The shunt package, copper area, airflow, and pulse rating must be selected around these numbers. The `60 A` target should not be called continuous until the shunt and board temperature rise are tested.

### Power Stress

| Condition | DC bus power estimate |
| --- | ---: |
| 6S nominal, `22.2 V x 60 A` | `1.33 kW` |
| 6S full, `25.2 V x 60 A` | `1.51 kW` |
| 6S full, `25.2 V x 80 A` | `2.02 kW` |
| 6S full, `25.2 V x 100 A` | `2.52 kW` |

These are board stress estimates, not propeller output guarantees. Battery current, phase current, RMS phase current, and mechanical output power are not identical in a 3-phase inverter.

### Prototype Current Rating Assumptions

Treat `60 A` as the normal high-current validation target, not as a published continuous, burst, or peak rating. The first explicit qualification target should be `60 A RMS` phase-current-class operation for `10 s` with measured forced airflow across the FETs, shunts, and DC-link region, representative of propwash. Do not claim a continuous rating until the board reaches thermal equilibrium at a documented airflow and ambient temperature.

Still-air bench operation is for low-current functional testing only. Loaded `60 A` tests need containment, active cooling, thermal instrumentation on the shunts/FETs/capacitors/phase pads, and firmware current limiting already validated at lower voltage and lower current.

Use `80 A` only as a later burst-validation candidate after the `60 A` condition is stable. Treat `100 A` as current-sense and protection headroom, not as an operating target.

### Motor Speed Estimate

| Battery state | No-load speed estimate |
| --- | ---: |
| 6S nominal, `22.2 V x 1300 KV` | `28,860 rpm` |
| 6S full, `25.2 V x 1300 KV` | `32,760 rpm` |

Loaded speed will be lower. Electrical frequency depends on the motor pole-pair count, which still needs to be verified for the exact motor. 2807-class FPV stators are almost always 12N14P, i.e. `7` pole pairs; with that assumption:

| Condition | Electrical frequency | Current-loop updates per electrical cycle |
| --- | ---: | ---: |
| `28,860 rpm`, 7 pole pairs | `3.37 kHz` | about `14.3` |
| `32,760 rpm`, 7 pole pairs | `3.82 kHz` | about `12.6` |

Roughly 12-13 current-loop updates per electrical cycle at absolute no-load top speed is workable for sensorless FOC but not generous. Loaded operating points sit lower and are comfortable. Verify the pole count on the physical motor before locking observer gains, and treat top-speed discretization margin as a firmware design constraint, not an afterthought.

## Power-Path Efficiency Review

The selected power-path components are close to optimal for a 6S, 60 A-class GaN validation board. Rough loss estimates at the `60 A RMS` phase-current validation condition, to be verified against datasheet curves and thermal measurements:

| Loss element | Estimate at `60 A RMS` | Basis |
| --- | ---: | --- |
| FET conduction, all 3 legs | `15 - 19 W` cold, up to about `29 W` hot | `3 x 60^2 x R_DS(on)`; EPC2302 is about `1.4 mOhm` typical / `1.8 mOhm` max at `25 C`, rising roughly `1.5x` at high junction temperature |
| Phase shunts | `5.4 W` | `3 x 1.8 W` from the shunt thermal table |
| Dead-time reverse conduction | about `1 W` class | GaN third-quadrant drop is `2 V+` with the channel off; scales directly with dead time at `48 kHz` |
| Switching and output-charge loss | low single-digit W | `100 V` GaN at a `25.2 V` bus and `48 kHz`; no reverse-recovery charge |
| Gate drive | negligible, `mW` class | nC-class gate charge at `5 V` and `48 kHz` |
| DC-link ESR and board copper | layout-dependent, potentially several W | must come from thermal validation, not calculation |

At `25.2 V x 60 A` (about `1.5 kW` bus power) this puts the power stage in the roughly `97 - 98 %` efficiency class if the layout is good. Component-level conclusions:

- `EPC2302` is a strong choice and should stay. The `100 V` rating gives clean margin over the 6S bus plus switching transients, and low-mOhm `R_DS(on)` keeps conduction loss small for this current class.
- `LMG1210` is the right driver class for 5 V-gate eGaN, and its nanosecond-scale adjustable dead time is a major design-time efficiency lever: every excess nanosecond of dead time is spent in lossy third-quadrant GaN conduction instead of channel conduction. Minimize `DEADTIME_NS` from double-pulse scope data rather than padding it for comfort.
- The three `0.5 mOhm` shunts are the largest fixed sensing overhead (`5.4 W` total at `60 A`). Keep them for Rev A signal quality. A Rev B efficiency option is a lower shunt value with a higher-gain INA241 variant (`50 V/V` class with `0.2 mOhm` preserves the `10 mV/A` transfer) for roughly proportionally lower shunt loss, at the cost of SNR and offset-drift margin. Only revisit after Rev A noise data exists.
- `48 kHz` PWM is a sensible efficiency/control compromise. Halving it saves little because switching loss is already small, while hurting current-loop bandwidth and current ripple. Raising it toward `96 kHz` would improve top-speed discretization margin but pay real switching and dead-time loss. Keep `48 kHz` unless observer-margin testing forces a change.
- The auxiliary-rail topology is already efficiency-correct: buck first (`LMR51610` from `VBAT`), then a low-noise LDO (`TPS7A2033`) only for the low-current logic domain. The LDO drop from `5 V` to `3.3 V` wastes about a third of logic-rail power, but at LDO-class load currents that is well under a watt and buys ADC-grade noise performance.
- The remaining efficiency risk is layout, not part selection: pour width, via stitching, and copper spreading at the FETs and shunts. That is what the thermal-validation escalation path in the stackup section exists for.

## Schematic Requirements

### Board Mechanical And Stackup

Use a `70.0 mm x 55.0 mm` rectangular board outline for Rev A. Treat this as the fabricated PCB outline and the maximum XY PCBA envelope, excluding soldered 8 AWG pigtails and motor leads. Use `2.0 mm` corner radii and four `3.2 mm` non-plated M3 mounting/tooling holes with centers at `(5.0, 5.0)`, `(65.0, 5.0)`, `(5.0, 50.0)`, and `(65.0, 50.0)` from the lower-left board datum.

Target assembled height is `22 mm` above the top side and `2 mm` below the bottom side. The top-side height is dominated by the radial input bulk capacitors; do not place tall parts on the bottom side unless the bench fixture is updated.

Fabrication target:

| Item | Rev A definition |
| --- | --- |
| Layer count | `6` |
| Finished thickness | `1.6 mm +/-10%` |
| Material | High-Tg FR-4, Tg `170 C` class or better |
| Outer copper | `2 oz` finished on L1/L6 |
| Inner copper | `1 oz` on L2-L5 |
| Finish | ENIG preferred for GaN, shunt, and fine-pitch STM32 assembly |
| Minimum trace/space | `6/6 mil` target; relax high-voltage/high-current areas manually |
| Minimum drilled via | `0.30 mm` drill, `0.60 mm` pad target for general stitching |
| Solder mask | Standard mask; remove mask only where intentional solder-thickened copper or pads are needed |

Layer roles:

| Layer | Copper | Primary role |
| --- | ---: | --- |
| L1 Top | `2 oz` | GaN FETs, shunts, gate drivers, local DC-link ceramics, short high-current top pours, critical gate loops |
| L2 | `1 oz` | Continuous `PGND` reference plane under the power stage and control area; do not split under fast return paths |
| L3 | `1 oz` | `VBAT/DC+` distribution plane and quiet auxiliary power islands; keep switch-node copper out of inner layers |
| L4 | `1 oz` | Quiet analog/current-sense/DShot/control signals referenced to adjacent ground; no phase-node routing |
| L5 | `1 oz` | Continuous ground/reference plane for logic and analog shielding, stitched to L2 with via fences |
| L6 Bottom | `2 oz` | Bottom-side high-current reinforcement, pigtail/phase-pad copper, bulk-cap return, test pads, low-speed routing |

Keep phase/switch-node copper compact and mostly on outer layers. Do not flood large internal phase planes. Stitch L1/L6 high-current `VBAT`, phase, and `PGND` copper with dense via arrays near FETs, shunts, capacitors, pigtail pads, and motor pads. Route INA241 inputs as Kelvin pairs from each shunt, away from phase-node copper, and cross no splits in the reference plane.

This stackup is a prototype-fabrication target, not proof of the `60 A` rating. If thermal validation shows copper or via heating, the first escalation is wider outer pours, more via stitching, heavier copper, or an IMS/copper-inlay style board, not a higher current claim.

### Power Input And DC Link

- Use a soldered 8 AWG battery pigtail.
- Assume the QS8 anti-spark connector is external to the PCB.
- Place `2 x TDK C3225X7S2A475K200AB` `4.7 uF`, `100 V`, X7S, 1210 MLCCs at each half-bridge, directly across the local high-current DC bus and power ground. This gives `28.2 uF` nominal ceramic DC-link capacitance before DC-bias derating.
- Add `1 x TDK C3216X7R2A104K160AA` `0.1 uF`, `100 V`, X7R, 1206 MLCC at each half-bridge for high-frequency local decoupling.
- Place `2 x Panasonic EEU-FR1H471` `470 uF`, `50 V` radial low-ESR aluminum electrolytics near the battery pigtail input for `940 uF` nominal bulk capacitance. Leave board space/footprint margin for a third bulk capacitor if scoped bus ripple demands it.
- Use `1 x Littelfuse SM8S30A` unidirectional TVS across `VBAT` and power ground near the pigtail/capacitor entry point. Its `30 V` working standoff and about `48.4 V` clamp point are a first transient clamp target for a `25.2 V` full-charge 6S bus.
- Keep the external QS8 anti-spark/precharge assumption. The onboard TVS is transient insurance, not a hot-plug energy dump for repeatedly charging nearly `1000 uF` from a low-impedance 6S pack.
- Expect large DC-link ripple current at high modulation: worst-case inverter DC-link RMS ripple current can approach half the phase current, far beyond the ripple rating of two radial electrolytics. The ceramic bank and the battery/pigtail impedance must absorb the `48 kHz` component; the electrolytics see the residual. Scope bus ripple and measure electrolytic can temperature during current ramp-up before extending run times.
- Add unpopulated RC snubber footprints from each switch node to power ground and across each half-bridge DC loop. Populate only after double-pulse/scope data, because GaN snubbers are layout- and edge-rate-dependent.

### Auxiliary Rails

- Convert 6S `VBAT` to `5V_DRV` with `TI LMR51610YFDBVR`, a `65 V`, `1 A` synchronous buck in SOT-23-6. Use `Bourns SRN6045-220M` `22 uH` as the initial inductor, `2 x TDK C3225X7S2A475K200AB` on the buck input, and `2 x TDK C3216X7R1C106K160AC` `10 uF`, `16 V`, X7R on the buck output.
- Set the `LMR51610YFDBVR` feedback divider for about `4.98 V` with `Susumu RG1608P-5232-B-T5` `52.3 kOhm`, `0.1%` high-side feedback and `Yageo RT0603BRD0710KL` `10 kOhm`, `0.1%` low-side feedback. Use short feedback routing and a quiet Kelvin return to the buck output capacitor ground.
- Give each `LMG1210` local `5V_DRV` decoupling and bootstrap components placed at the driver. Keep noisy driver supply loops out of the STM32 analog/reference area.
- Generate `3V3_LOGIC` from `5V_DRV` with `TI TPS7A2033PDBVR`, a fixed `3.3 V`, `300 mA`, ultra-low-noise/high-PSRR LDO in SOT-23-5. Use `TDK C3216X7R1C106K160AC` on the LDO input/output plus local `0.1 uF` decoupling at the MCU and logic loads.
- Create `3V3_ANALOG` from `3V3_LOGIC` through `Murata BLM18KG121TN1D`, a `120 ohm @ 100 MHz`, `3 A`, 0603 ferrite bead, with local `10 uF` and `0.1 uF` ceramic capacitors on the analog side.
- Generate `IREF_1V65` from `3V3_ANALOG` with two `Yageo RT0603BRD0710KL` `10 kOhm`, `0.1%` resistors as a midpoint divider, buffered by `TI OPA320AIDBVR` in unity gain. Use `10 Ohm` output isolation with local `1 uF`/`0.1 uF` filtering at the INA241 reference distribution point. The behavioral rail deck reaches `1.615 V` in its pessimistic 1 mA/maximum-load case, so compatible-model or bench validation of the reference budget remains a release blocker.
- Do not use `REF2033` for Rev A unless stock improves; the checked `REF2033AIDDCR`/`REF2033AIDDCT` listings were out of stock, while the ratiometric divider plus `OPA320AIDBVR` path uses stocked parts and tracks the ADC/reference domain.
- Hold gate-driver enables in the safe state until `5V_DRV`, `3V3_LOGIC`, and firmware are valid. Monitor driver and logic rails in firmware if ADC/resource budget allows.

### Hardware Overcurrent Timer-Break Path

Implement the initial `+/-90 A` phase-current trip as an external window comparator path using `3 x TI TLV3202AIDGK`, one dual comparator per phase-current signal.

| Trip net | Threshold | Divider from `3V3_ANALOG` | Current meaning |
| --- | ---: | --- | --- |
| `OC_HI_REF` | `2.55 V` | `10 kOhm` high-side, `34 kOhm` low-side | `+90 A` from `1.65 V` at `10 mV/A` |
| `OC_LO_REF` | `0.75 V` | `34 kOhm` high-side, `10 kOhm` low-side | `-90 A` from `1.65 V` at `10 mV/A` |

Use `Yageo RT0603BRD0710KL` for the `10 kOhm`, `0.1%` resistors and `Yageo RT0603BRD0734KL` for the `34 kOhm`, `0.1%` resistors. Add `10 nF` local filtering on each threshold node.

Filter each INA241 output into the comparator with an initial `100 ohm` series resistor and `220 pF` capacitor to analog ground at the comparator input. Treat those values as bring-up defaults; scope phase-current amplifier recovery and switching-noise false trips before locking them.

Add `33.2 kOhm` positive feedback from each high-trip output to its filtered signal input and from each low-trip output to its local filtered reference input. This produces a designed `10-25 mV` hysteresis window without feeding one phase comparator into another through the shared threshold nodes. QSPICE nominal ramps trip at about `+94.1 A` and `-94.3 A`, inside the declared `+85...+95 A` and `-95...-85 A` bands; the tolerance/temperature matrix is still required before release.

Combine the six active-high comparator outputs with `2 x TI SN74LVC32APWR` quad 2-input OR gates into `OC_FAULT`, then route `OC_FAULT` to a STM32 timer break/HRTIM fault input and a test point. Configure the timer break as latched during power-stage tests so a hardware trip disables PWM until firmware explicitly records and clears the fault.

The STM32G474 also has internal comparators and DACs that could implement a similar window trip into the same timer-break logic with no external parts. The external TLV3202 path remains the primary Rev A protection because it is observable at test points, independent of MCU analog-configuration mistakes, and testable before firmware exists. Once bring-up reaches FOC work, configure the internal comparators as a second, firmware-owned trip layer, for example at a slightly lower threshold than the external `+/-90 A` path.

### GaN Power Stage

- Use six EPC2302 100 V GaN FETs.
- Use three LMG1210 half-bridge drivers.
- Rev A is provisionally pinned for LMG1210 PWM mode: one `PWM_*` input, one independent `DRV_EN_*`, and separate `88.7 kOhm`, `0.1%` resistors from `DHL` and `DLH` to VSS. The TI equation gives `7.92 ns` nominal; the QSPICE vendor model measured `7.96 ns` low-to-high and `6.93 ns` high-to-low at the 50% gate points with no overlap. Independent-input mode remains the B alternative. The release lock is still blocked until official EPC2302 switching/parasitic corners pass.
- Keep gate loops compact.
- Use Kelvin source routing where the FET package/layout allows it.
- Keep bootstrap and driver decoupling physically tight to each driver.
- Keep DC-link loops short and wide.
- Keep motor phase pads mechanically robust and away from sensitive analog routing.

### STM32G474 Control

- Use `STM32G474VET6`, not a generic unspecified STM32G4.
- Use advanced timer/HRTIM resources for complementary center-aligned PWM.
- Route hardware break/fault paths so firmware does not have to be alive for first-line shutdown.
- Trigger ADC injected conversions at deterministic PWM points.
- Reserve SWD, NRST, BOOT0 strap/test access, and debug UART/test points.

### DShot Interface Decision

DShot command input is required for the first revision. Bring up DShot300 first and move to DShot600 only after timer/DMA timing margin is proven.

Bidirectional DShot and extended DShot telemetry are not required for the initial bench ESC. Reserve the input hardware, timer/DMA resources, and firmware architecture so bidirectional DShot can be added later if the custom ESC replaces an aircraft ESC and Betaflight RPM filtering becomes a requirement.

## ADC And Telemetry Signals

Required ADC signals:

| Signal | Purpose |
| --- | --- |
| Phase current U | FOC current loop, current limit, diagnostics |
| Phase current V | FOC current loop, current limit, diagnostics |
| Phase current W | FOC current loop, current limit, diagnostics |
| DC bus voltage | voltage compensation, undervoltage, overvoltage, logging |
| Power-stage NTC | thermal foldback and shutdown |

Preferred if ADC/resource/layout budget allows:

| Signal | Purpose |
| --- | --- |
| DC bus current | battery power limiting and telemetry |
| Phase voltage U/V/W | sensorless observer support and diagnostics |
| Driver rail voltage | gate-drive supply health |
| Board/controller temperature | separates MCU/ambient temperature from FET temperature |

## Locked Design Parameters

These are not fully constrained by the raw spec, but they should be named now so schematic, firmware, and test work converge on the same interfaces.

| Parameter | Initial definition |
| --- | --- |
| `I_PHASE_TARGET` | `60 A RMS` phase-current-class validation target; first explicit target is `10 s` with measured forced airflow, not a continuous rating |
| `I_PHASE_BURST` | `80 A` later burst-validation candidate only after 60 A thermal and protection validation |
| `I_PHASE_HW_TRIP` | Initial `+/-90 A` absolute phase-current timer-break trip using `3 x TLV3202AIDGK`; thresholds are `0.75 V` and `2.55 V` from `10 kOhm`/`34 kOhm` dividers |
| `I_PHASE_FW_LIMIT` | Initial `60 A RMS` or filtered phase-current limit for normal control; derate with temperature and bus conditions |
| `SHUNT_PART` | `Vishay WSLP3921L5000FEA`, `0.5 mOhm`, `1%`, `9 W` at `70 C`; use a project-local four-pad Kelvin land pattern and derate by measured terminal temperature |
| `NTC_PART` | `Murata NCU18XH103FBSRB`, `10 kOhm`, `1%`, B3380 `0.5%`, `-55 to 150 C`; one at each U/V/W FET-shunt region with a `10.0 kOhm 0.1%` pullup, `1 kOhm` ADC isolation, and `1 nF` C0G filter |
| `5V_DRV_REGULATOR` | `TI LMR51610YFDBVR` buck, `65 V`, `1 A`, set to about `4.98 V` |
| `3V3_LOGIC_REGULATOR` | `TI TPS7A2033PDBVR` low-noise LDO from `5V_DRV` |
| `IREF_1V65` | `3V3_ANALOG` midpoint from `2 x 10 kOhm 0.1%`, buffered by `OPA320AIDBVR` |
| `PCB_OUTLINE` | `70.0 mm x 55.0 mm`, `2.0 mm` corner radius, four `3.2 mm` NPTH M3 holes on `5.0 mm` corner insets |
| `PCB_STACKUP` | `1.6 mm` 6-layer high-Tg FR-4, `2 oz` outer copper, `1 oz` inner copper, ENIG finish |
| `PCBA_HEIGHT` | Target `22 mm` top-side height and `2 mm` bottom-side height, excluding pigtails/leads |
| `DC_LINK_BULK` | `2 x Panasonic EEU-FR1H471`, `470 uF`, `50 V`, near pigtail input |
| `DC_LINK_LOCAL` | Per half-bridge: `2 x 4.7 uF 100 V` MLCC plus `1 x 0.1 uF 100 V` MLCC |
| `VBUS_ADC_FULL_SCALE` | `42.1 V` nominal ADC rail crossing from `390 kOhm` high side (`3 x 130 kOhm 0.1%`) and `33.2 kOhm 0.1%` low side; `40 V` maps to about `3.14 V`; external `BAT54S` clamp and `10 kOhm` ADC isolation |
| `VBUS_UV_CUTOFF` | Warning at `19.2 V`; controlled shutdown at `18.0 V` after `100 ms` below threshold |
| `VBUS_OV_TRIP` | Initial firmware fault around `30 V`; hardware TVS is `SM8S30A` with `30 V` working standoff and about `48.4 V` clamp |
| `TEMP_FOLDBACK` | Begin current derating at `90 C` measured board NTC temperature |
| `TEMP_SHUTDOWN` | Latched power-stage shutdown at `110 C` board NTC temperature; open/short sensor is also a fault |
| `DEADTIME_NS` | Provisional PWM-mode setting: `88.7 kOhm` on both LMG1210 dead-time pins, `7.92 ns` calculated; nominal model result `7.96/6.93 ns`. Release remains blocked on EPC/layout corners and bench double pulse |
| `PWM_MIN_DUTY` | `2%` commanded minimum while switching |
| `PWM_MAX_DUTY` | `98%` commanded maximum; bootstrap must remain above `3.8 V` across the full range |
| `ADC_SAMPLE_POINT` | At least `1.5 us` after the most recent phase-node edge, followed by a `>=500 ns` quiet aperture; convert this to HRTIM ticks from the final clock/register configuration |
| `DShot input filter` | `100 Ohm` series, `PESD3V3U1UL` ESD clamp, `100 kOhm` pulldown, and `SN74LVC1G17DBVR` Schmitt buffer into PD12/TIM4_CH1; DShot timeout is `100 ms` |
| `FOC startup profile` | Bring-up default: ramp alignment current to `5 A` over `10 ms`, hold `200 ms`, then open-loop ramp from `20` to `500 electrical Hz` over `500 ms`; hand off only after observer confidence is valid for `20 ms`; all values are current-limited commissioning settings |
| `Motor parameters` | Hardware-identification inputs, not circuit TBDs: verify pole pairs, then measure phase resistance, Ld/Lq, and flux linkage with the unloaded motor before closing the FOC loop. The 2807 baseline assumes `7` pole pairs only until measured |

## Firmware Path

First bring-up:

- no prop
- current-limited bench supply
- reduced bus voltage before 6S
- rail verification
- SWD/programming verification
- gate-driver enable/disable and fault-line checks
- PWM generation with outputs disabled first
- ADC offset and current-sense noise capture

Power-stage validation:

- scope gate signals and phase nodes
- verify dead time and bootstrap behavior
- validate hardware break shutdown
- run open-loop low-current motor spin
- verify DShot300 input decoding separately from motor drive
- log VBUS, current, NTC, and fault state

FOC validation:

- calibrate current-sensor offsets and gains
- identify motor pole pairs, resistance, inductance, and back-EMF/KV relationship
- tune current-loop PI gains
- tune observer/PLL and startup handoff
- validate current limiting before loaded prop tests
- move from DShot300 to DShot600 only after timing margin is proven

High-power validation:

- test short loaded runs with containment
- monitor shunt, FET, capacitor, connector, and board temperatures
- validate thermal foldback before thermal shutdown
- test undervoltage, overvoltage response, desync/stall detection, open-phase behavior, and DShot failsafe

## Rev A Verification Package

The controlled engineering package is under `hardware/esc/`. [[ESC Rev A Verification Status]] is the durable review summary; the package itself contains the numbered requirements, exact circuit definition, generated BOM, complete semiconductor pin audit, QSPICE testbenches, per-group reports, and release-gated SKiDL source.

Current QSPICE evidence supports the VBUS/ADC clamp, loss calculation, INA241 PWM recovery at a `1.5 us` sample delay, and the provisional LMG1210 PWM-mode timing. It does not release the design. The hashed official EPC aggregate model produces about `145.5 V` low-side `VDS` in the nominal 60 A/3 nH/1 Ohm double-pulse deck, so the current switching loop fails the `80 V` acceptance limit. The product-page V2 model still needs equivalence/reference-curve confirmation. Separately, the encrypted `LMR51610` model is not executable in QSPICE, the behavioral maximum-load rail deck dips `IREF_1V65` to `1.615 V` against a `1.625 V` minimum, several tolerance/temperature sweeps are incomplete, and physical layout, EMI, thermal, and double-pulse tests require hardware.

The first mitigation sweep does not justify a schematic change yet. `4.7 Ohm` gate resistance still reaches `95.7 V`; `10 Ohm` controls `VDS` to `62.5 V` but produces about `-0.71 V` on the modeled off gate; the `10 Ohm/330 pF` phase snubber is ineffective for that gate transient. A simulation-only 5 pF source-to-gate Schottky clamp with `10 Ohm` gates passes the single nominal point at `72.3 V` and `-0.451 V`, but it is not in the BOM pending exact-device and complete-driver/corner validation.

The SKiDL/KiCad release gate is therefore **closed**. No authoritative `.kicad_sch` or PCB-placement package is generated until every design-critical simulation is `PASS`, the official EPC2302 model is present, and the pin/BOM/circuit revision audits agree. Simulation remains evidence for a bench prototype; it does not establish a continuous-current or flight rating.

## Firmware State Machine

The bring-up firmware should be an explicit top-level state machine so that every phase in the firmware path maps to a state, every protection has a defined landing state, and PWM can never be enabled as a side effect. Two rules sit underneath all states:

- The hardware protections (`OC_FAULT` timer break, gate-driver faults) act in silicon regardless of software state. The state machine reacts to them; it is not responsible for making them work.
- The independent watchdog is fed only from the state-machine step running at its expected rate. Any hang resets to `BOOT`, which holds outputs safe.

### States

| State | Drivers / PWM | Purpose | Exit |
| --- | --- | --- | --- |
| `BOOT` | disabled | clocks, watchdog, peripherals, safe pin states | init complete -> `SELF_TEST` |
| `SELF_TEST` | disabled | rail checks, driver fault-line checks, reference sanity | pass -> `CALIBRATE`; fail -> `FAULT` |
| `CALIBRATE` | disabled | phase-current ADC offset capture at guaranteed zero current | offsets in window -> `DISARMED`; fail -> `FAULT` |
| `DISARMED` | disabled | wait for sustained valid zero-throttle DShot frames | arm sequence seen -> `ARMED` |
| `ARMED` | enabled, zero torque | outputs active in a safe zero-current state | throttle > deadband -> `ALIGN`; DShot timeout -> `DISARMED` |
| `ALIGN` | enabled | fixed-vector alignment current ramp to park the rotor | align time elapsed -> `OPEN_LOOP` |
| `OPEN_LOOP` | enabled | forced-commutation ramp to observer handoff speed | observer converged -> `CLOSED_LOOP`; throttle low -> `STOPPING` |
| `CLOSED_LOOP` | enabled | sensorless FOC under DShot throttle | throttle zero or DShot timeout -> `STOPPING` |
| `STOPPING` | enabled | controlled current/speed ramp-down | motor at rest -> `ARMED` |
| `FAULT` | disabled, latched | record fault flags, hold safe state | explicit clear at zero throttle -> `DISARMED` |

Any state can enter `FAULT`. During power-stage validation `FAULT` never auto-clears: exiting requires the fault cause recorded, throttle at zero, and an explicit clear action.

```text
BOOT -> SELF_TEST -> CALIBRATE -> DISARMED <-> ARMED -> ALIGN -> OPEN_LOOP -> CLOSED_LOOP
                                                ^                    |             |
                                                +----- STOPPING <----+-------------+

any state --(latched fault)--> FAULT --(explicit clear, zero throttle)--> DISARMED
```

### Skeleton Code

```c
typedef enum {
    ESC_BOOT = 0,     /* clocks, watchdog, peripherals; outputs held safe  */
    ESC_SELF_TEST,    /* rail/driver/fault-line checks, outputs disabled   */
    ESC_CALIBRATE,    /* ADC offset capture, drivers disabled              */
    ESC_DISARMED,     /* drivers off; waiting for DShot arm sequence       */
    ESC_ARMED,        /* drivers on, zero-torque safe output               */
    ESC_ALIGN,        /* fixed-vector alignment current                    */
    ESC_OPEN_LOOP,    /* forced commutation ramp to handoff speed          */
    ESC_CLOSED_LOOP,  /* sensorless FOC under DShot throttle               */
    ESC_STOPPING,     /* controlled ramp-down back to ARMED                */
    ESC_FAULT,        /* latched safe state; explicit clear required       */
} esc_state_t;

typedef enum {
    FAULT_NONE        = 0u,
    FAULT_OC_HW       = 1u << 0,  /* OC_FAULT timer break fired            */
    FAULT_OC_FW       = 1u << 1,  /* filtered current > I_PHASE_FW_LIMIT   */
    FAULT_BUS_UV      = 1u << 2,  /* below VBUS_UV_CUTOFF                  */
    FAULT_BUS_OV      = 1u << 3,  /* above VBUS_OV_TRIP                    */
    FAULT_OVERTEMP    = 1u << 4,  /* above TEMP_SHUTDOWN                   */
    FAULT_DESYNC      = 1u << 5,  /* observer confidence lost              */
    FAULT_DRIVER      = 1u << 6,  /* LMG1210 / rail supervision            */
    FAULT_SELF_TEST   = 1u << 7,
    FAULT_CALIBRATION = 1u << 8,
} esc_fault_t;

typedef struct {
    esc_state_t state;
    uint32_t    faults;          /* latched esc_fault_t bits               */
    uint32_t    state_ticks;     /* current-loop ticks in current state    */
    uint16_t    dshot_throttle;  /* last decoded DShot value, 0 = off      */
    uint32_t    dshot_age;       /* ticks since last valid frame           */
    /* FOC context: phase currents, angle, observer, PI states, ...        */
} esc_ctx_t;

/* Runs at the 48 kHz current-loop rate, PWM-synchronized, immediately
 * after the injected-ADC phase-current read-back. Keep it branch-light;
 * telemetry, thermal filtering, and logging belong in lower-priority
 * tasks, not here. */
void esc_step(esc_ctx_t *c)
{
    c->state_ticks++;
    c->dshot_age++;

    esc_check_protections(c);           /* sets bits in c->faults */
    if (c->faults != FAULT_NONE && c->state != ESC_FAULT) {
        esc_pwm_hard_off(c);            /* redundant with hardware break */
        esc_set_state(c, ESC_FAULT);
    }

    switch (c->state) {
    case ESC_BOOT:
        /* left via the main() init path, not from this ISR */
        break;

    case ESC_SELF_TEST:
        if (esc_self_test_done(c))
            esc_set_state(c, esc_self_test_ok(c) ? ESC_CALIBRATE
                                                 : ESC_FAULT);
        break;

    case ESC_CALIBRATE:
        esc_offset_accumulate(c);
        if (esc_offset_done(c))
            esc_set_state(c, esc_offset_ok(c) ? ESC_DISARMED
                                              : ESC_FAULT);
        break;

    case ESC_DISARMED:
        if (esc_arm_sequence_seen(c)) { /* N valid zero-throttle frames */
            esc_pwm_enable_zero(c);
            esc_set_state(c, ESC_ARMED);
        }
        break;

    case ESC_ARMED:
        if (c->dshot_age > DSHOT_TIMEOUT_TICKS) {
            esc_pwm_hard_off(c);
            esc_set_state(c, ESC_DISARMED);  /* stationary: not a fault */
        } else if (c->dshot_throttle > DSHOT_DEADBAND) {
            esc_set_state(c, ESC_ALIGN);
        }
        break;

    case ESC_ALIGN:
        esc_run_align(c);                    /* ramped fixed vector */
        if (c->state_ticks > ALIGN_TICKS)
            esc_set_state(c, ESC_OPEN_LOOP);
        break;

    case ESC_OPEN_LOOP:
        esc_run_open_loop(c);                /* forced commutation ramp */
        if (esc_observer_converged(c))
            esc_set_state(c, ESC_CLOSED_LOOP);
        else if (c->dshot_throttle <= DSHOT_DEADBAND)
            esc_set_state(c, ESC_STOPPING);
        break;

    case ESC_CLOSED_LOOP:
        esc_run_foc(c);                      /* full sensorless FOC */
        if (c->dshot_throttle <= DSHOT_DEADBAND ||
            c->dshot_age > DSHOT_TIMEOUT_TICKS)
            esc_set_state(c, ESC_STOPPING);
        break;

    case ESC_STOPPING:
        esc_run_ramp_down(c);
        if (esc_motor_at_rest(c)) {
            esc_pwm_enable_zero(c);
            esc_set_state(c, ESC_ARMED);
        }
        break;

    case ESC_FAULT:
        /* Stay here: fault bits recorded, PWM off, drivers disabled.
         * esc_fault_clear() (UART/debug command) validates zero
         * throttle, logs the cause, clears bits, returns to DISARMED. */
        break;
    }

    esc_watchdog_feed_if_on_time(c);
}
```

### State Machine Notes

- `esc_set_state()` must reset `state_ticks` and perform entry actions in one place; states must never write PWM enables directly outside the entry/exit helpers.
- The `OC_FAULT` break ISR sets `FAULT_OC_HW` and forces `ESC_FAULT`, but the timer break has already disabled PWM in hardware before that ISR runs. The software transition is bookkeeping, not the protection.
- `CALIBRATE` runs with gate drivers disabled so true zero current is guaranteed. That is why it sits before `DISARMED` rather than after arming.
- `FAULT_DESYNC` is intentionally a latched fault during bench validation so every observer loss gets investigated. Production ESCs auto-restart on desync; that can be relaxed later.
- Bring-up defaults, to revisit before any aircraft use: `DSHOT_TIMEOUT_TICKS` equivalent to about `100 ms`, and an arm sequence on the order of tens of consecutive valid zero-throttle frames.

## Relationship To Four-Motor ESC Work

The latest spec is single-channel. Do not start with a 4-in-1 60A GaN board.

A future aircraft ESC would need four independent versions of this motor channel or a new central-controller architecture. The older [[STM32G474 4 Motor ESC Pinout]] remains useful as a resource-budget study for a one-MCU four-motor concept, but it is not the active schematic target for this GaN validation board.

## Key Risks

- shoot-through from dead-time, bootstrap, or firmware mistakes
- GaN overvoltage from DC-link inductance or hot-plug transients
- current-sense corruption from high dV/dt phase nodes
- insufficient shunt thermal margin
- insufficient bulk or ceramic capacitance
- ground bounce resetting or corrupting the STM32
- observer desync during fast throttle changes
- thermal runaway during sustained high-current operation
- unsafe prop testing before current limits and shutdown paths are proven

## Related

- [[ESCs and DShot]]
- [[Motors and Propellers]]
- [[STM32G474 4 Motor ESC Pinout]]
- [[Build Safety and Bring-Up]]
