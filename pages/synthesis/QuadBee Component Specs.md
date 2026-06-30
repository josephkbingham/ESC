---
title: QuadBee Component Specs
type: synthesis
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-excel-bom]]", "[[src-component-vendor-specs]]"]
tags: [specs, components, bom]
---

# QuadBee Component Specs

This is the durable specs page for the curated BOM. The editable spreadsheet lives at `bom/QuadBee_v1.0_Curated_BOM.xlsx`; this page should hold the selected, verified, and decision-relevant specs.

## Core Specs Snapshot

| Component | Key specs to preserve |
| --- | --- |
| [[Caddx Ratel 2]] | Analog CVBS camera; 1200TVL; 1/1.8 in Starlight Super-WDR CMOS; 2.1 mm lens; about 165 deg FOV; 5-40 V input; 19 x 19 x 20 mm; about 5.9 g. |
| [[SpeedyBee F405 V3 Stack]] | STM32F405 flight controller; ICM-42688-P gyro; barometer; OSD; Bluetooth app config; microSD blackbox; 5 UARTs; 5 V/2 A and 9 V/2 A BEC outputs; 30.5 x 30.5 mm mounting. |
| SpeedyBee BLS 50A ESC | 4-in-1 BLHeli_S-class ESC; 3-6S; 50 A continuous per channel and 55 A burst per vendor source; DShot300/600; current sensor support; no ESC telemetry per source. Minimum acceptable rating for this 2807/7 in tri-blade build. |
| [[EMAX ECO II 2807 1300KV]] | 2807 stator; 1300 KV; 3-6S; 4 mm shaft with M5 prop thread; 19 x 19 mm motor mount; about 47.6 g with leads. |
| [[HQProp 7035 7x3.5x3]] | 7 in diameter; 3.5 in pitch; 3 blades; polycarbonate; 5 mm shaft bore; about 8.8 g each. |
| [[Mark 4 7 Inch Frame]] | 7 in H-type long-range/freestyle frame; about 295 mm wheelbase; 5 mm arms; 30.5 mm and 20 mm FC mounting support. |
| [[AKK Race Ranger VTX]] | 5.8 GHz analog VTX; SmartAudio; MMCX antenna connector; 7-28 V input; high-power versions require legal and thermal checks before use. |
| [[ExpressLRS Nano Receiver 915MHz]] | 915 MHz/FCC915-class ExpressLRS receiver; CRSF over UART; T-style antenna; exact model, voltage, firmware target, and MAVLink support must be verified. |
| [[RadioMaster TX12 Mark II]] | EdgeTX radio; internal ELRS version is 2.4 GHz; external module bay; use external 915 MHz module for this BOM receiver. |
| [[RadioMaster Bandit Micro ELRS 915MHz]] | 915 MHz/FCC915 ExpressLRS external TX module; SX1276-class radio; up to 1 W class output; 25-200 Hz packet-rate class; micro module bay. |
| [[Beitian BN-220 GPS]] | GPS/GLONASS-class UART GPS module; ceramic patch antenna; verify exact voltage, baud, protocol, and wiring before install. |
| 6S LiPo battery | 22.2 V nominal; 7000-10000 mAh range in BOM; high discharge for punch and heavier loads. |
| 6S2P Li-ion battery | 22.2 V nominal; 7000-10000 mAh class; endurance-focused; current limit and voltage sag must be validated. |

## Compatibility Specs That Matter

- 915 MHz ELRS receiver requires a 915 MHz ELRS transmitter module. The TX12 internal 2.4 GHz ELRS radio will not bind to it.
- The 5 in Mark 4 alternative changes prop, motor, battery, tune, and frame geometry assumptions. Treat it as a separate build variant.
- The BLS 50A ESC source says no ESC telemetry. Do not assume ESC RPM, ESC temperature, or per-motor current telemetry.
- VTX power levels must be chosen for legal compliance and heat management.
- Li-ion packs should be selected by measured continuous current capability, not just mAh.

## How To Maintain This Page

When the BOM changes:

1. Update `bom/QuadBee_v1.0_Curated_BOM.xlsx`.
2. Add the source URL and verified date in the workbook.
3. Update this specs page only for durable selected specs or important compatibility findings.
4. Update the relevant component page if the spec changes how the drone should be built.
5. Add a short entry to [[log]].
