---
title: AKK Race Ranger VTX
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [vtx, analog-video, fpv]
---

# AKK Race Ranger VTX

The [[AKK Race Ranger VTX]] is the BOM's 5.8 GHz analog video transmitter. It is listed as a high-power VTX, so thermal management, antenna quality, and legal output limits matter.

## Role

- Transmits the [[Caddx Ratel 2]] analog video feed to 5.8 GHz goggles.
- May accept SmartAudio control from the flight controller for channel and power changes.
- Needs a matched 5.8 GHz antenna before power-up.

## Build Notes

- Never power a VTX without an antenna or dummy load.
- Keep the VTX antenna away from carbon, battery mass, GPS, and ELRS antennas.
- Mount for airflow. High-power analog VTXs overheat quickly on the bench.
- Use pit mode or low power for bench setup where available.
- Verify the regional channel/power rules before transmitting.

## Related

- [[Analog FPV Video Chain]]
- [[ExpressLRS and Long Range Comms]]
- [[Build Safety and Bring-Up]]

