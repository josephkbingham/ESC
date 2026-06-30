---
title: Payload Systems
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-faa-us-drone-rules]]"]
tags: [payload, safety, mounts]
---

# Payload Systems

The BOM lists payload system options without specifying the payload. This wiki only covers lawful, non-harmful payload integration such as sensors, cameras, lighting, trackers, or small inert cargo.

## Integration Questions

- What is the payload mass?
- Where is the center of gravity after mounting?
- Does the payload need power, signal, or isolation?
- Can it detach during vibration or crash?
- Does it block props, GPS, antennas, airflow, or battery ejection paths?
- Does it change Remote ID, registration, waiver, or local-rule requirements?

## Design Rules

- Keep payloads mechanically captive.
- Do not place mass near prop arcs.
- Recheck hover throttle and motor temperature after adding payload.
- Update battery reserve assumptions.
- Do not add hazardous, harmful, or unlawful payloads.

## Related

- [[Batteries and Power Budget]]
- [[3D Printed Drone Parts]]
- [[Build Safety and Bring-Up]]

