---
title: 6S GaN Single-Motor ESC Design Spec
type: source
created: 2026-06-29
updated: 2026-06-29
tags: [esc, gan, stm32, motor-control, source]
---

# 6S GaN Single-Motor ESC Design Spec

Local source: `raw/esc specs.md`

This source captures the current draft/schematic-ready constraints for the custom ESC bench project.

## Takeaways

- The active custom ESC scope is a single-channel validation ESC for one 3-phase BLDC quadcopter motor.
- The input target is 6S LiPo, with `25.2 V` full-charge bus voltage before switching spikes.
- The power-stage target is a 3-phase inverter using six `EPC2302` 100 V GaN FETs.
- The gate-drive target is three `TI LMG1210` half-bridge drivers.
- The controller target is `STM32G474VET6` in LQFP-100, not a generic STM32G4 and not STSPIN32G4.
- The current-sense target is three `0.5 mOhm` inline phase shunts with three `INA241A2` current-sense amplifiers at `20 V/V` gain.
- The control target is `48 kHz` center-aligned PWM and a `48 kHz` sensorless FOC current loop.
- The flight-controller command interface should bring up DShot300 first, then target DShot600.
- The PCB target is `70 mm x 55 mm`, 6 layers, with a soldered 8 AWG battery pigtail and direct-solder motor phase pads.
- DC-link layout, current-sense routing, hardware fault shutdown, and thermal design are first-order constraints.

## Derived Parameters

| Parameter | Value |
| --- | ---: |
| PWM period at `48 kHz` | `20.833 us` |
| Half-carrier interval for center-aligned planning | `10.417 us` |
| DShot300 bit time | `3.333 us` |
| DShot300 16-bit frame time | `53.333 us` |
| DShot600 bit time | `1.667 us` |
| DShot600 16-bit frame time | `26.667 us` |
| Current-sense transfer | `10 mV/A` |
| INA output swing at `60 A` | `0.6 V` from reference |
| INA output swing at `80 A` | `0.8 V` from reference |
| INA output swing at `100 A` | `1.0 V` from reference |
| Shunt dissipation at `60 A RMS` | `1.8 W` per shunt |
| Shunt dissipation at `80 A RMS` | `3.2 W` per shunt |
| Shunt dissipation at `100 A RMS` | `5.0 W` per shunt |
| 6S full-charge bus power at `60 A` | `1.51 kW` |
| 6S full-charge bus power at `80 A` | `2.02 kW` |
| 6S full-charge bus power at `100 A` | `2.52 kW` |
| 1300 KV no-load speed at `25.2 V` | `32,760 rpm` |

## Open Specification Items

- Continuous and burst current rating after thermal validation.
- Gate-driver rail values and rail sequencing.
- Gate resistors, dead time, bootstrap components, snubbers, and switching-speed targets.
- DC-link capacitance, capacitor voltage ratings, TVS/clamp strategy, and hot-plug/inrush handling.
- DC bus voltage divider range, input protection, and ADC calibration.
- Optional DC bus current sense and phase-voltage feedback.
- NTC part, placement, foldback threshold, and shutdown threshold.
- Hardware overcurrent comparator topology and threshold.
- STM32G474 pin map, ADC trigger timing, timer-break routing, and debug/test-point map.
- Motor pole-pair count and FOC motor parameters for the exact 1300 KV motor.

## Pages Using This Source

- [[STM32 Custom ESC]]
- [[ESCs and DShot]]
- [[Open Questions]]
