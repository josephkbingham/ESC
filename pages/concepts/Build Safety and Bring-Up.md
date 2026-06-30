---
title: Build Safety and Bring-Up
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-faa-us-drone-rules]]"]
tags: [safety, checklist, bring-up]
---

# Build Safety and Bring-Up

This page is the working safety checklist for the build.

## Non-Negotiables

- Remove props for all bench configuration.
- Use a smoke stopper or current-limited supply for first power-up.
- Do not power VTX without an antenna.
- Do not arm indoors with props installed.
- Treat 6S packs as fire hazards.
- Keep a clear disarm switch and test it.

## Bring-Up Sequence

1. Dry-fit frame, stack, motors, camera, VTX, GPS, RX, battery, and antennas.
2. Solder main power, capacitor if required, and motor leads.
3. Continuity check battery pads.
4. First power with current limit or smoke stopper.
5. Flash/configure flight firmware.
6. Configure receiver UART and bind ELRS.
7. Configure OSD, VTX control, GPS UART, and modes.
8. Check gyro orientation and accelerometer response.
9. Check motor order and direction with props off.
10. Configure failsafe and test with props off.
11. Install props only for outdoor hover test.
12. Short hover, land, check motors, ESC, VTX, battery, and fasteners.
13. Expand flight envelope gradually.

## First-Flight Limits

- Stay close.
- Use a fresh battery.
- Avoid wind.
- Do not test range, payload, or endurance on first hover.
- Land immediately on oscillation, hot motors, video breakup, or unexpected GPS behavior.

## Related

- [[Drone Build Roadmap]]
- [[ExpressLRS and Long Range Comms]]
- [[STM32 Custom ESC]]

