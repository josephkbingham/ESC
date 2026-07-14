---
title: Index
type: index
created: 2026-06-28
updated: 2026-07-12
---

# Index

_Catalog of every page in the wiki. Updated on each ingest or maintenance pass._

## Synthesis

- [[QuadBee BOM Overview]] - system-level summary of the BOM and compatibility notes.
- [[Drone Build Roadmap]] - staged assembly and bring-up path for a 7 inch FPV quad.
- [[BOM Curation Workflow]] - how to maintain the curated Excel BOM and wiki specs.
- [[QuadBee Component Specs]] - selected, decision-relevant specs from the curated BOM.
- [[ESC Rev A Verification Status]] - QSPICE evidence, blockers, release gates, and SKiDL/KiCad handoff status for the custom ESC.

## Entities

- [[QuadBee v1.0]] - the source project/BOM this wiki is scaffolded around.
- [[SpeedyBee F405 V3 Stack]] - flight controller and 50A 4-in-1 ESC stack.
- [[Caddx Ratel 2]] - analog FPV camera from the BOM.
- [[AKK Race Ranger VTX]] - analog 5.8 GHz video transmitter.
- [[ExpressLRS Nano Receiver 915MHz]] - aircraft-side 900 MHz ELRS receiver.
- [[RadioMaster Bandit Micro ELRS 915MHz]] - external 900 MHz ELRS transmitter module.
- [[RadioMaster TX12 Mark II]] - EdgeTX radio controller listed in the BOM.
- [[EMAX ECO II 2807 1300KV]] - 6S motors for the 7 inch build.
- [[HQProp 7035 7x3.5x3]] - 7 inch tri-blade propeller.
- [[Mark 4 7 Inch Frame]] - 7 inch H-frame airframe.
- [[Beitian BN-220 GPS]] - GPS module used for position and rescue features.

## Concepts

- [[ExpressLRS and Long Range Comms]] - long-range RC, telemetry, video, and legal constraints.
- [[STM32 Custom ESC]] - fully defined 6S GaN single-motor validation ESC baseline with gated QSPICE and SKiDL/KiCad engineering package.
- [[STM32G474 4 Motor ESC Pinout]] - older LQFP100 resource study for a later central 4-motor FOC ESC controller.
- [[Flight Controller and Firmware]] - Betaflight/ArduPilot/PX4 considerations for this BOM.
- [[ESCs and DShot]] - ESC role, DShot, bidirectional DShot, and telemetry.
- [[Motors and Propellers]] - motor/prop/battery matching and tuning implications.
- [[Batteries and Power Budget]] - LiPo vs Li-ion, current limits, connectors, and runtime math.
- [[Analog FPV Video Chain]] - camera, VTX, antenna, goggles, and interference hygiene.
- [[GPS Rescue and Buzzer]] - minimum recovery stack for long-range FPV.
- [[Raspberry Pi Telemetry]] - onboard or ground-side Pi telemetry architectures.
- [[Sensors and Lidar]] - adding LiDAR, rangefinders, and other sensors to the build.
- [[Telemetry]] - what data the aircraft can send back over CRSF, ELRS, ESC telemetry, or MAVLink.
- [[Wiring Connectors and Harnessing]] - power wiring, signal wiring, strain relief, and checks.
- [[3D Printed Drone Parts]] - filament choices and printed part design notes.
- [[Payload Systems]] - safe, lawful, non-harmful payload integration principles.
- [[Build Safety and Bring-Up]] - bench-test sequence and prop safety.
- [[Open Questions]] - items to verify before buying or flying.

## Sources

- [[src-quadbee-v1-bom]] - extracted and summarized local QuadBee v1.0 BOM PDF.
- [[src-quadbee-v1-excel-bom]] - raw Excel BOM and derived curated workbook.
- [[src-expresslrs-official-docs]] - ExpressLRS official docs and GitHub release checks.
- [[src-betaflight-dshot-docs]] - Betaflight DShot, bidirectional DShot, and ESC firmware docs.
- [[src-stm32-motor-control-docs]] - STMicroelectronics STM32 motor-control references.
- [[src-esc-design-spec]] - local 6S GaN single-motor ESC design spec from `raw/esc specs.md`.
- [[src-esc-power-components]] - Rev A auxiliary rail, comparator, DC-link, and TVS component selections for the custom ESC.
- [[src-faa-us-drone-rules]] - FAA recreational, registration, TRUST, and Remote ID references.
- [[src-component-vendor-specs]] - vendor/product pages for major BOM component specs.
- [[src-raspberry-pi-mavlink-docs]] - Raspberry Pi, MAVLink, ELRS, Betaflight, and ArduPilot telemetry references.
- [[src-sensor-firmware-telemetry-docs]] - sensor, LiDAR, firmware openness, and telemetry references.
