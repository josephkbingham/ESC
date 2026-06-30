---
title: QuadBee v1.0 BOM
type: source
created: 2026-06-28
updated: 2026-06-28
sources: ["raw/0003-0100-quadbee-v1_0-bom.pdf", "raw/0003-0100-quadbee-v1_0-bom.extracted.md"]
tags: [bom, quadbee, drone]
---

# QuadBee v1.0 BOM

Local source: `raw/0003-0100-quadbee-v1_0-bom.pdf`

Extracted text: `raw/0003-0100-quadbee-v1_0-bom.extracted.md`

The BOM is for [[QuadBee v1.0]], revised 2025-11-19. It describes a 7 inch analog FPV quad built around a [[SpeedyBee F405 V3 Stack]], [[EMAX ECO II 2807 1300KV]] motors, [[HQProp 7035 7x3.5x3]] props, [[Mark 4 7 Inch Frame]], 6S battery, 5.8 GHz analog video, and 915 MHz [[ExpressLRS Nano Receiver 915MHz]] control through a [[RadioMaster Bandit Micro ELRS 915MHz]] transmitter module.

## Key Takeaways

- This is a 7 inch 6S build, not a 5 inch freestyle build. The frame, motor KV, prop size, battery mass, and tune should be treated as one system.
- The BOM mixes long-range-friendly parts with analog FPV video. The RC link may exceed the practical video and legal visual-line-of-sight constraints.
- The [[RadioMaster TX12 Mark II]] internal ELRS option is 2.4 GHz. The listed 915 MHz receiver requires the external [[RadioMaster Bandit Micro ELRS 915MHz]] module.
- The listed [[SpeedyBee F405 V3 Stack]] already includes a 4-in-1 ESC. A custom ESC based on STM32 should be treated as a separate bench project before it replaces an airborne ESC.
- The payload entries are not specific. This wiki treats payload integration only as lawful, non-harmful sensor/cargo mounting and power budgeting.

## Created Pages

- [[QuadBee BOM Overview]]
- [[Drone Build Roadmap]]
- [[ExpressLRS and Long Range Comms]]
- [[STM32 Custom ESC]]
- [[Build Safety and Bring-Up]]
- [[Open Questions]]

