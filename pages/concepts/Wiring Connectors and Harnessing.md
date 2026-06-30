---
title: Wiring Connectors and Harnessing
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]"]
tags: [wiring, connectors, harnessing]
---

# Wiring Connectors and Harnessing

The BOM lists XT60 connectors, 12 AWG power wire, 22 AWG signal wire, ferrules, heat shrink, and cable ties. Wiring quality is one of the biggest reliability factors in a 7 inch quad.

## Power Wiring

- Use silicone-insulated wire for vibration tolerance.
- Keep battery leads short enough to reduce inductive spikes, but long enough to avoid strain.
- Add strain relief so battery movement does not load solder joints.
- Inspect for solder bridges under magnification.
- Use heat shrink on exposed joints.

## Signal Wiring

- Twist or route receiver/GPS/video control wires cleanly.
- Keep signal wires away from motor phase wires and battery leads where possible.
- Avoid solid-core wire in final airborne harnesses unless there is a specific reason; stranded wire tolerates vibration better.
- Label UART connections in the build notes.

## Connectors

- XT60 for the main battery connection.
- U.FL/IPEX antenna connectors need strain relief and careful handling.
- JST-style connectors are convenient but should be secured against vibration.

## Pre-Power Checks

- Continuity from battery positive to battery negative should not be a short.
- Confirm polarity on every peripheral.
- Use a smoke stopper or current-limited supply for first power-up.
- Remove props before USB or battery configuration.

## Related

- [[Build Safety and Bring-Up]]
- [[Batteries and Power Budget]]

