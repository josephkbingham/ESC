---
title: QuadBee v1.0 Excel BOM
type: source
created: 2026-06-28
updated: 2026-06-28
sources: ["raw/QuadBee_v1.0_BOM.xlsx"]
tags: [bom, excel, specs, curation]
---

# QuadBee v1.0 Excel BOM

Local source: `raw/QuadBee_v1.0_BOM.xlsx`

Derived working copy: `bom/QuadBee_v1.0_Curated_BOM.xlsx`

The raw Excel workbook has two sheets:

- `BOM`: itemized aircraft, ground station, options, hardware, filament, and tool costs.
- `Component Specs`: detailed parameters for the core electronics and airframe.

## Curation Notes

- Keep `raw/QuadBee_v1.0_BOM.xlsx` immutable as a source.
- Use `bom/QuadBee_v1.0_Curated_BOM.xlsx` as the working file for prices, vendors, order status, purchase URLs, and verification dates.
- Mirror durable spec updates into [[QuadBee Component Specs]].
- Mirror durable part-selection decisions into the relevant entity page, such as [[SpeedyBee F405 V3 Stack]] or [[RadioMaster Bandit Micro ELRS 915MHz]].

## Important Correction

The raw Excel source says the 915 MHz ELRS receiver binds to the TX12 internal ELRS or Bandit module. For this BOM, that needs correction: [[RadioMaster TX12 Mark II]] internal ELRS is 2.4 GHz, while the BOM receiver is 915 MHz. The receiver needs a matching 915 MHz transmitter such as [[RadioMaster Bandit Micro ELRS 915MHz]].

