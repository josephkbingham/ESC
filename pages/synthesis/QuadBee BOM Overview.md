---
title: QuadBee BOM Overview
type: synthesis
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]", "[[src-expresslrs-official-docs]]"]
tags: [overview, bom, drone]
---

# QuadBee BOM Overview

The BOM describes a 7 inch 6S analog FPV quad with 915 MHz ExpressLRS control, GPS, and optional payload hardware.

## Major Systems

| System | Parts | Notes |
| --- | --- | --- |
| Airframe | [[Mark 4 7 Inch Frame]], M3 hardware, standoffs, printed parts | 7 inch frame assumptions drive the rest of the build. |
| Flight stack | [[SpeedyBee F405 V3 Stack]] | Commercial FC/ESC stack should be used for first airworthy build. |
| Powertrain | [[EMAX ECO II 2807 1300KV]], [[HQProp 7035 7x3.5x3]] | 7 inch 6S setup; tune conservatively. |
| Battery | 6S LiPo or 6S2P Li-ion | LiPo for current, Li-ion for endurance if current limits are respected. |
| RC link | [[RadioMaster TX12 Mark II]], [[RadioMaster Bandit Micro ELRS 915MHz]], [[ExpressLRS Nano Receiver 915MHz]] | Bandit module is required for the listed 915 MHz receiver. |
| Video | [[Caddx Ratel 2]], [[AKK Race Ranger VTX]], FPV antenna, goggles | Analog 5.8 GHz may be the practical range limiter. |
| Recovery | [[Beitian BN-220 GPS]], buzzer | Required before long-range testing. |
| Payload | Payload system / dual payload system | Treat only as lawful, non-harmful sensor/cargo integration. |
| Fabrication | TPU, PETG, ASA/ABS, PC/CF materials | Use TPU for mounts; avoid PLA for final heat/load parts. |

## Main Compatibility Notes

- The 915 MHz receiver needs the 915 MHz Bandit module; the TX12 Mark II internal 2.4 GHz ELRS is a different band.
- The 5 inch frame alternative is not a drop-in version of the same drone.
- A custom STM32 ESC should not be on the critical path for the first flight.
- Long-range radio capability must not be confused with legal beyond-visual-line-of-sight operation.

## Next Pages

- [[Drone Build Roadmap]]
- [[Build Safety and Bring-Up]]
- [[ExpressLRS and Long Range Comms]]
- [[STM32 Custom ESC]]
- [[Open Questions]]

