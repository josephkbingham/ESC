---
title: ESCs and DShot
type: concept
created: 2026-06-28
updated: 2026-06-29
sources: ["[[src-betaflight-dshot-docs]]", "[[src-component-vendor-specs]]", "[[src-esc-design-spec]]"]
tags: [esc, dshot, motors]
---

# ESCs and DShot

The ESC turns flight-controller motor commands into three-phase drive for each motor. In this BOM, the ESC is part of the [[SpeedyBee F405 V3 Stack]].

## DShot

DShot is a digital ESC protocol. Compared with older analog protocols, it avoids throttle calibration and carries explicit command values. Betaflight supports DShot variants such as DShot300 and DShot600 depending on hardware and configuration.

## Bidirectional DShot

Bidirectional DShot sends RPM telemetry back to the flight controller over the motor signal line. Betaflight can use that data for RPM filtering. This requires compatible ESC firmware and configuration.

The vendor source for the listed SpeedyBee stack says the BLS 50A ESC has no ESC telemetry. Treat bidirectional DShot/RPM filtering as something to verify on the exact ESC firmware before assuming it works.

## First-Build Settings

- Use DShot rather than analog PWM/OneShot.
- Keep motor props removed for setup.
- Verify motor order.
- Verify motor direction.
- Check for hot motors after a short hover.
- Save a known-good CLI dump before experimenting.

## Amp Rating For This BOM

For the [[EMAX ECO II 2807 1300KV]] motors on 6S with [[HQProp 7035 7x3.5x3]] props:

- `50A per motor/channel` is the minimum practical rating.
- `60A per motor/channel` is preferred for better heat and burst margin.
- Avoid 35A-class ESCs for this powertrain.

The [[SpeedyBee F405 V3 Stack]] BLS 50A ESC is therefore acceptable for a careful first build, but keep motor/ESC temperature and battery sag in the first-flight checklist.

## Custom ESC Link

If replacing the ESC with a custom [[STM32 Custom ESC]], DShot input is the minimum interface to implement for Betaflight compatibility. The active custom ESC spec brings up DShot300 first and targets DShot600 after timing margin is proven. Bidirectional DShot and extended ESC telemetry are later features.
