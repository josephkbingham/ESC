---
title: QuadBee v1.0
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]"]
tags: [quadbee, drone, build]
---

# QuadBee v1.0

[[QuadBee v1.0]] is the source project in the local BOM. The listed configuration is a 7 inch 6S analog FPV quad with 915 MHz [[ExpressLRS and Long Range Comms]], GPS, and optional payload hardware.

## System Stack

| Subsystem | BOM Part | Wiki Page |
| --- | --- | --- |
| Airframe | Mark 4 7 inch frame | [[Mark 4 7 Inch Frame]] |
| Flight control / ESC | SpeedyBee F405 V3 Stack BLS 50A | [[SpeedyBee F405 V3 Stack]] |
| Motors | EMAX ECO II 2807 6S 1300KV | [[EMAX ECO II 2807 1300KV]] |
| Props | HQProp 7035 7x3.5x3 | [[HQProp 7035 7x3.5x3]] |
| Camera | Caddx Ratel 2 | [[Caddx Ratel 2]] |
| Video | AKK Race Ranger VTX plus FPV antenna/goggles | [[Analog FPV Video Chain]] |
| RC link | 915 MHz ELRS receiver plus Bandit module | [[ExpressLRS Nano Receiver 915MHz]], [[RadioMaster Bandit Micro ELRS 915MHz]] |
| Radio | RadioMaster TX12 Mark II | [[RadioMaster TX12 Mark II]] |
| Navigation/recovery | Beitian BN-220 GPS and buzzer | [[Beitian BN-220 GPS]], [[GPS Rescue and Buzzer]] |
| Battery | 6S LiPo or 6S2P Li-ion | [[Batteries and Power Budget]] |

## Build Intent

The parts point toward a long-range 7 inch FPV platform rather than a small freestyle quad. The engineering priorities are:

- low vibration and solid mechanical assembly
- clean power distribution
- correct radio-band matching
- reliable GPS rescue or return-to-home setup
- conservative battery current limits
- careful antenna placement

## Important Mismatch

The BOM includes a [[RadioMaster TX12 Mark II]] and a 915 MHz receiver. The TX12 Mark II ELRS internal module is 2.4 GHz. The 915 MHz receiver needs the external [[RadioMaster Bandit Micro ELRS 915MHz]] module.

