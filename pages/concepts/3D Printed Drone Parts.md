---
title: 3D Printed Drone Parts
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]"]
tags: [3d-printing, filament, mounts]
---

# 3D Printed Drone Parts

The BOM lists PLA, TPU, PETG, ABS, ASA, PC, and fiber-filled engineering filaments. Use filament based on part function, not convenience.

## Material Guidance

| Material | Good For | Avoid For |
| --- | --- | --- |
| TPU | Antenna mounts, camera bumpers, battery pads, soft mounts | High-precision structural parts |
| PETG | General mounts and prototypes | Hot VTX-adjacent parts or high-stiffness arms |
| ASA/ABS | Heat-tolerant mounts, outdoor parts | Poorly ventilated printing spaces without filtration |
| PC/PC-CF/PA-CF | Stiffer engineering mounts | Thin crash-sacrificial parts without testing |
| PLA | Fit checks and templates | Final parts near heat, sun, or sustained load |

## Design Notes

- Avoid sharp internal corners around screw holes.
- Use heat inserts where screws will be removed repeatedly.
- Keep antenna mounts flexible enough to survive crashes.
- Do not use printed parts as primary structural arms for a high-energy 7 inch build unless the design has been validated.

## Related

- [[Mark 4 7 Inch Frame]]
- [[Payload Systems]]

