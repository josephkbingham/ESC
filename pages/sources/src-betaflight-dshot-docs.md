---
title: Betaflight DShot and ESC Docs
type: source
created: 2026-06-28
updated: 2026-06-28
tags: [betaflight, esc, dshot, rpm-filter]
---

# Betaflight DShot and ESC Docs

Consulted sources:

- ESC firmware overview: https://betaflight.com/docs/wiki/getting-started/hardware/esc-firmware
- DShot API/development notes: https://betaflight.com/docs/development/API/Dshot
- DShot guide: https://betaflight.com/docs/wiki/guides/current/Dshot
- DShot RPM Filtering: https://betaflight.com/docs/wiki/guides/current/DSHOT-RPM-Filtering
- ESC telemetry: https://betaflight.com/docs/wiki/guides/current/ESC-Telemetry

## Takeaways

- [[ESCs and DShot]] covers the ESC side of the powertrain.
- DShot is the preferred digital ESC protocol for modern Betaflight builds.
- DShot does not require throttle calibration.
- Bidirectional DShot lets the flight controller receive RPM telemetry over the ESC signal line.
- RPM filtering uses ESC RPM telemetry to notch motor noise with lower latency than broader filtering.
- Extended DShot telemetry can carry additional ESC data such as voltage, current, temperature, and fault/status data if both FC and ESC firmware support it.
- A custom [[STM32 Custom ESC]] intended for Betaflight should support at least DShot command input. Bidirectional DShot/EDT is a later milestone, not the first bench milestone.

