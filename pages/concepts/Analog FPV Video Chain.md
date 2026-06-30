---
title: Analog FPV Video Chain
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [fpv, analog-video, vtx]
---

# Analog FPV Video Chain

The BOM uses analog 5.8 GHz video: [[Caddx Ratel 2]] camera, [[AKK Race Ranger VTX]], FPV antenna, and 5.8 GHz goggles.

## Signal Path

`Camera -> flight-controller OSD/video input -> flight-controller video output -> VTX -> antenna -> goggles`

Some builds wire camera directly to VTX, but routing through the flight controller enables OSD.

## Range Factors

- VTX output power
- antenna quality and polarization
- antenna placement
- receiver/goggle diversity
- terrain and body blocking
- legal channel/power limits
- VTX heat

## Antenna Rules

- Match connector type: SMA vs RP-SMA matters.
- Match polarization: RHCP to RHCP or LHCP to LHCP.
- Keep the VTX antenna clear of carbon and battery.
- Do not power the VTX without an antenna.

## Related

- [[AKK Race Ranger VTX]]
- [[Caddx Ratel 2]]
- [[ExpressLRS and Long Range Comms]]

