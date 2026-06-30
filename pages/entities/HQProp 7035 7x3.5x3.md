---
title: HQProp 7035 7x3.5x3
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [propeller, powertrain]
---

# HQProp 7035 7x3.5x3

The [[HQProp 7035 7x3.5x3]] is a 7 inch, 3.5 pitch, 3-blade propeller. It is paired in the BOM with [[EMAX ECO II 2807 1300KV]] motors.

## Pairing Assessment

This prop is a control/grip choice more than a pure endurance choice. It should work as a baseline on the 2807 1300KV motors, but it will draw more current and create more heat than a comparable 7 inch bi-blade. See [[Motors and Propellers]].

## Role

- Converts motor torque into thrust.
- Strongly affects current draw, motor temperature, efficiency, noise, and tune.

## Build Notes

- Buy multiple spare sets. Long-range 7 inch props are easy to damage during tuning.
- Balance is usually acceptable on modern props, but check vibration if blackbox logs show motor noise.
- For endurance tests, compare 2-blade and 3-blade options later; do not change prop style until the baseline build is stable.
- Remove props for every bench configuration step.

## Related

- [[Motors and Propellers]]
- [[Build Safety and Bring-Up]]
