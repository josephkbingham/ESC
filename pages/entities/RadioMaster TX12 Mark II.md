---
title: RadioMaster TX12 Mark II
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [radiomaster, radio, edgetx]
---

# RadioMaster TX12 Mark II

The [[RadioMaster TX12 Mark II]] is the radio controller in the BOM. The ELRS model has an internal 2.4 GHz ExpressLRS module; the listed 915 MHz receiver needs the external [[RadioMaster Bandit Micro ELRS 915MHz]] module.

## Practical Setup

- Use EdgeTX model profiles for arming, flight modes, beeper, turtle mode if configured, and failsafe checks.
- Set the external module protocol for the 915 MHz Bandit module when flying the BOM receiver.
- Keep the internal 2.4 GHz ELRS module off unless you are binding a 2.4 GHz receiver.
- Configure telemetry warnings for low link quality, low battery, GPS status, and failsafe.

## With The Bandit Module

The TX12 still does the pilot-interface work: stick reading, switch logic, model setup, mixes, trims, timers, voice alerts, and telemetry display. The Bandit does the 915 MHz radio work. EdgeTX sends control data to the external module using CRSF, and the Bandit transmits it to the aircraft receiver.

## Checklist

- Correct model selected before arming.
- External module active and bound.
- Channel map matches Betaflight.
- Failsafe tested with props removed.
- Switches labeled or memorized before first flight.

## Related

- [[ExpressLRS and Long Range Comms]]
- [[RadioMaster Bandit Micro ELRS 915MHz]]
- [[Build Safety and Bring-Up]]
