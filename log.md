---
title: Log
type: log
created: 2026-06-28
updated: 2026-07-12
---

# Log

_Append-only, chronological record of ingests, queries, and maintenance._

## [2026-06-28] ingest | QuadBee v1.0 BOM PDF

Preserved `0003-0100-quadbee-v1_0-bom.pdf` in `raw/` and created `raw/0003-0100-quadbee-v1_0-bom.extracted.md`. Created [[src-quadbee-v1-bom]], [[QuadBee v1.0]], [[QuadBee BOM Overview]], and major component/concept pages.

## [2026-06-28] research | ExpressLRS, DShot, STM32 ESC, and US drone rules

Pulled current official source links for ExpressLRS, Betaflight DShot, ST STM32 motor-control tooling, and FAA drone rules. Created [[src-expresslrs-official-docs]], [[src-betaflight-dshot-docs]], [[src-stm32-motor-control-docs]], [[src-faa-us-drone-rules]], and updated [[ExpressLRS and Long Range Comms]], [[ESCs and DShot]], and [[STM32 Custom ESC]].

## [2026-06-28] query | TX12 Mark II and Bandit Micro value

Answered how the [[RadioMaster TX12 Mark II]] and [[RadioMaster Bandit Micro ELRS 915MHz]] work together. Updated [[ExpressLRS and Long Range Comms]], [[RadioMaster Bandit Micro ELRS 915MHz]], and [[RadioMaster TX12 Mark II]] with the control path, telemetry path, and value added by the 915 MHz external module.

## [2026-06-28] query | Raspberry Pi telemetry path

Answered whether telemetry can go to a Raspberry Pi. Created [[Raspberry Pi Telemetry]] and [[src-raspberry-pi-mavlink-docs]], then linked the page from [[ExpressLRS and Long Range Comms]] and [[Flight Controller and Firmware]].

## [2026-06-28] query | Sensors, LiDAR, firmware openness, and telemetry

Answered whether LiDAR and other sensors can be added, whether the flight-controller and ESC stack is open source, whether additional inputs are accepted, and what telemetry is sent back. Created [[Sensors and Lidar]], [[Telemetry]], and [[src-sensor-firmware-telemetry-docs]], then updated [[Flight Controller and Firmware]], [[SpeedyBee F405 V3 Stack]], [[ExpressLRS and Long Range Comms]], and [[Raspberry Pi Telemetry]].

## [2026-06-28] ingest | QuadBee Excel BOM and curated workbook

Ingested `raw/QuadBee_v1.0_BOM.xlsx` as [[src-quadbee-v1-excel-bom]]. Created the working workbook `bom/QuadBee_v1.0_Curated_BOM.xlsx` with curation columns, status dropdowns, compatibility notes, source links, and a change log. Created [[BOM Curation Workflow]] and [[QuadBee Component Specs]].

## [2026-06-28] query | Motor and 3-blade prop analysis

Answered whether the [[EMAX ECO II 2807 1300KV]] and [[HQProp 7035 7x3.5x3]] pairing makes sense. Updated [[Motors and Propellers]], [[EMAX ECO II 2807 1300KV]], and [[HQProp 7035 7x3.5x3]] with the baseline verdict, battery implications, and endurance tradeoff.

## [2026-06-28] query | ESC amp requirement for 2807 6S motors

Answered ESC sizing for [[EMAX ECO II 2807 1300KV]] motors on 6S with [[HQProp 7035 7x3.5x3]] props. Documented `50A x4` as the minimum practical ESC rating, `60A x4` as the preferred replacement/custom target, and updated [[Motors and Propellers]], [[ESCs and DShot]], [[SpeedyBee F405 V3 Stack]], [[STM32 Custom ESC]], and [[QuadBee Component Specs]].

## [2026-06-28] query | 60A FOC ESC design inputs and calibration

Expanded [[STM32 Custom ESC]] with a 60A sensorless FOC design direction, required ESC inputs and measurements, motor-specific calibration values, hardware calibration checks, and a staged FOC firmware milestone.

## [2026-06-28] query | STSPIN32G4 custom ESC controller

Documented STSPIN32G4 as the preferred controller/gate-driver core for a first custom single-channel FOC ESC. Updated [[src-stm32-motor-control-docs]] with STSPIN32G4 and EVSPIN32G4 sources, and clarified that external MOSFETs, shunts, capacitance, layout, and thermal design determine the final 60A rating.

## [2026-06-28] query | Four-motor STM32 FOC ESC architecture

Expanded [[STM32 Custom ESC]] with 4-channel FOC architecture options: four STSPIN32G4 controllers, two dual-drive STSPIN32G4 controllers, or one central STM32G474/G484-class controller with four external gate drivers. Updated [[src-stm32-motor-control-docs]] with STM32G474, EVSPIN32G4-DUAL, STDRIVE101, and MCSDK FAQ sources.

## [2026-06-28] query | STM32H7 tradeoff for ESC control

Added an H7-class MCU tradeoff note to [[STM32 Custom ESC]]. Clarified that H7 clock speed can help a central 4-motor FOC controller when CPU headroom is the bottleneck, but ESC performance is usually limited by PWM/ADC timing, gate drive, current sensing, MOSFET losses, layout, and thermal behavior. Updated [[src-stm32-motor-control-docs]] with STM32H7 sources.

## [2026-06-28] query | STM32G474 central ESC pinout

Chose `STM32G474VET6` LQFP100 for the one-MCU four-motor FOC concept and created [[STM32G474 4 Motor ESC Pinout]]. The pinout assumes four external 3-PWM gate drivers, two amplified phase-current ADC inputs per motor, DShot inputs, HRTIM fault inputs, SWD, UART debug, and optional FDCAN.

## [2026-06-29] ingest | 6S GaN single-motor ESC spec

Ingested `raw/esc specs.md` as [[src-esc-design-spec]] and updated [[STM32 Custom ESC]] around the active single-channel validation design: STM32G474VET6, six EPC2302 GaN FETs, three TI LMG1210 half-bridge drivers, three 0.5 mOhm inline shunts, INA241A2 current amplifiers, 48 kHz center-aligned PWM, 48 kHz FOC current loop, DShot300-first/DShot600-target interface, 70 mm x 55 mm 6-layer PCB, 8 AWG battery pigtail, and direct-solder motor pads. Added derived timing, current-sense, shunt-dissipation, bus-power, and motor-speed parameters plus open design items.

## [2026-06-29] query | Custom ESC prototype defaults

Answered and filed initial [[STM32 Custom ESC]] decisions: treat `60 A` as a `10 s` forced-airflow validation target rather than a proven continuous rating, make bidirectional DShot a later feature, create/import `INA241A2` instead of falling back to `INA240A2`, use a 6S-to-5 V driver/aux buck plus quiet 3.3 V logic/analog rails, and start hardware timer-break overcurrent at `+/-90 A` phase current.

## [2026-06-29] query | ESC power component selections

Created [[src-esc-power-components]] and updated [[STM32 Custom ESC]] with exact Rev A component selections: `LMR51610YFDBVR` for `5V_DRV`, `TPS7A2033PDBVR` for `3V3_LOGIC`, ferrite-isolated `3V3_ANALOG`, `OPA320AIDBVR` buffered `1.65 V` current-sense reference, `TLV3202AIDGK` window comparators with `0.75 V`/`2.55 V` thresholds, `SN74LVC32APWR` ORed timer-break fault, `940 uF` bulk DC link, per-half-bridge `100 V` MLCCs, and `SM8S30A` input TVS clamp.

## [2026-06-29] query | ESC PCBA size and stackup

Defined the [[STM32 Custom ESC]] Rev A PCBA as a `70.0 mm x 55.0 mm` board with `2.0 mm` corner radii, four M3 NPTH mounting/tooling holes, `22 mm` top-side assembly height target, `1.6 mm` 6-layer high-Tg FR-4 stackup, `2 oz` outer copper, `1 oz` inner copper, ENIG finish, solid ground/reference planes, inner `VBAT/DC+` distribution, and compact outer-layer switch-node routing.

## [2026-07-12] query | ESC Rev A circuit verification package

Implemented the gated [[STM32 Custom ESC]] engineering package under `hardware/esc/`: numbered testable requirements, exact circuit definitions, a complete per-reference BOM, semiconductor pin tables including all 100 STM32G474VET6 pins, QSPICE batch testbenches and reports, a master verification matrix, and SKiDL `2.2.3` / KiCad `9.0.6` release checks. Created [[ESC Rev A Verification Status]]. A supplied official aggregate EPC2302 model and `D0606F_100V` footprint were identified and hashed; the nominal 60 A/3 nH/1 Ohm deck failed at about 145.5 V `VDS`. The release gate remains closed on that failure, model-equivalence/rail blockers, and incomplete critical corners; no authoritative KiCad schematic or current/flight rating was claimed.
