---
title: Open Questions
type: concept
created: 2026-06-28
updated: 2026-06-29
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]", "[[src-esc-design-spec]]"]
tags: [todo, verification, purchasing]
---

# Open Questions

Verify these before buying or flying.

## BOM/Product Verification

- Is "Caddx Ratel 2 12000 TVL" a typo for 1200TVL?
- Which exact 915 MHz ExpressLRS nano receiver is intended?
- Is the AKK Race Ranger VTX the US-compliant or international version?
- Which FPV goggles are intended, and do they support diversity?
- Does the purchased SpeedyBee ESC firmware support bidirectional DShot/RPM filtering?
- Is the Mark 4 frame an original GEPRC/TBS part, clone, or 3D-printed derivative?
- What is the actual battery weight for the intended 6S LiPo and 6S2P Li-ion packs?

## Build Decisions

- Betaflight first, or autopilot firmware from the start?
- Analog video only, or later digital FPV?
- Endurance priority, payload priority, or general FPV priority?

## Custom ESC Design Items

- What steady-state continuous current rating can the 6S GaN single-motor ESC prove after the initial `60 A`, `10 s`, forced-airflow validation target?
- Does the Rev A DC-link selection (`940 uF` bulk, per-half-bridge `4.7 uF`/`0.1 uF` ceramics, `SM8S30A` TVS, external QS8 anti-spark) keep scoped 6S bus transients inside margin during double-pulse and loaded tests?
- What final LMG1210 gate resistors, bootstrap components, rail monitoring details, and dead time should be used after schematic and switching validation?
- What ADC pin map and trigger schedule should the STM32G474VET6 use for three inline phase currents, VBUS, NTC, and optional phase-voltage/DC-current sensing?
- What VBUS divider full-scale should be used: high-resolution 6S measurement, transient measurement, or 100 V survivability?
- What exact pole-pair count, phase resistance, phase inductance, and back-EMF constant should be measured for the 1300 KV motor?
- After scoped validation, should the initial `+/-90 A` external `TLV3202` hardware overcurrent timer-break threshold or `100 ohm`/`220 pF` comparator input filter be changed?
- What NTC part, placement, foldback threshold, and shutdown threshold should be used near the GaN power stage?

## Measurements To Add Later

- all-up weight
- hover throttle
- cruise current
- motor temperature
- VTX temperature
- GPS lock time
- link quality at low-power range test
- battery sag under climb
