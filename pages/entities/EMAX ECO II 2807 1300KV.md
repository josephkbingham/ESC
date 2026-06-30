---
title: EMAX ECO II 2807 1300KV
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [motor, powertrain, 6s]
---

# EMAX ECO II 2807 1300KV

The [[EMAX ECO II 2807 1300KV]] motors are the BOM's 7 inch 6S powertrain choice. The 2807 stator size and 1300KV rating are common for larger FPV quads where torque and efficiency matter.

## Pairing Assessment

This is a sensible baseline motor for a 7 inch 6S build, especially with [[HQProp 7035 7x3.5x3]] props. The motor should have enough torque for 7 inch props, but tri-blades increase current draw and heat compared with endurance-oriented bi-blades. See [[Motors and Propellers]] for the full analysis.

## Role

- Convert ESC phase drive into thrust through [[HQProp 7035 7x3.5x3]] propellers.
- Set the current demand, vibration profile, and tune difficulty of the aircraft.
- Define part of the safe battery-current envelope.

## Compatibility Notes

- Check mounting pattern and screw length. Screws that are too long can damage motor windings.
- Confirm prop shaft diameter against prop hub.
- Start with conservative PID/filter settings for a 7 inch frame.
- Watch motor temperature after short hover tests.
- If the aircraft oscillates or motors heat quickly, stop and tune before long flights.

## Related

- [[Motors and Propellers]]
- [[ESCs and DShot]]
- [[Batteries and Power Budget]]
