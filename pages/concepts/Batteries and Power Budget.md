---
title: Batteries and Power Budget
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]"]
tags: [battery, lipo, li-ion, power]
---

# Batteries and Power Budget

The BOM lists both 6S LiPo and 6S2P Li-ion packs in the 7000-10000 mAh range. They are not interchangeable in flight behavior.

## LiPo

Best when the build needs high burst current:

- aggressive throttle
- heavier props
- high climb rates
- racing/freestyle style loads

Tradeoffs:

- lower energy density than Li-ion
- heavier for same Wh in many cases
- still requires strict charge/storage/fire discipline

## Li-ion

Best when the build is tuned for efficient cruise:

- long-range cruising
- lower throttle transients
- careful current limiting
- conservative prop choice

Tradeoffs:

- lower discharge current than LiPo for many cells
- voltage sag can be severe if overloaded
- cell choice and pack construction matter a lot

## Basic Runtime Math

Use watt-hours, not just mAh:

`Wh = cell_count * nominal_cell_voltage * Ah`

For 6S:

`Wh ~= 6 * 3.7 V * Ah`

Example:

- 6S 7000 mAh: about 155 Wh before usable-capacity limits.
- 6S 10000 mAh: about 222 Wh before usable-capacity limits.

Actual flight time depends on cruise watts, reserve, wind, props, payload, tune, and battery age.

## Build Notes

- Use XT60 for the main battery connection unless measured current requires a different connector.
- Add a low-ESR capacitor near the ESC battery pads if the stack documentation recommends it.
- Set OSD voltage and mAh warnings conservatively.
- Land with reserve. Long-range flights need turn-around margin, not just endpoint voltage.

