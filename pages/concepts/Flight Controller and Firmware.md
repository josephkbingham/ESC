---
title: Flight Controller and Firmware
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-betaflight-dshot-docs]]", "[[src-expresslrs-official-docs]]"]
tags: [flight-controller, firmware, betaflight]
---

# Flight Controller and Firmware

The BOM points most naturally to Betaflight on the [[SpeedyBee F405 V3 Stack]]. Betaflight is the practical first firmware for manual FPV and GPS rescue. ArduPilot or PX4 would be a separate autopilot-oriented branch.

## Open Source Status

Betaflight, ArduPilot, PX4, and ExpressLRS are open-source firmware projects. The [[SpeedyBee F405 V3 Stack]] hardware is a commercial board, so do not assume the board design itself is open-source hardware.

The ESC side is different. The BOM ESC is a commercial BLHeli_S-class ESC. Open-source ESC firmware exists, such as Bluejay for supported BLHeli_S/Busy Bee ESCs and AM32 for supported STM32 ESCs, but compatibility must be checked before flashing or designing around it.

## Betaflight First

Use Betaflight if the first goal is a working FPV quad:

- common target support for F405 FPV stacks
- CRSF receiver support for ExpressLRS
- analog OSD support
- DShot ESC support
- GPS rescue
- large tuning community for 7 inch FPV quads

Betaflight can accept additional sensors where supported, but it is not the best firmware if LiDAR, obstacle avoidance, mapping, or companion-computer autonomy is the main goal.

## UART Planning

Typical serial needs:

- CRSF receiver: one UART
- GPS: one UART
- VTX SmartAudio/Tramp: one UART TX
- optional peripherals: blackbox, magnetometer, telemetry, or custom sensors

Plan UART allocation before soldering.

## Firmware Choice Triggers

Use ArduPilot/PX4 later if you need:

- autonomous missions
- robust return-to-home and navigation stack
- MAVLink ground-station integration
- Raspberry Pi companion-computer integration
- LiDAR/rangefinder/proximity sensor integration
- payload automation
- more formal failsafe state machines

That change affects receiver telemetry, MAVLink bandwidth expectations, GPS/compass needs, and setup workflow.

## Related

- [[ExpressLRS and Long Range Comms]]
- [[Raspberry Pi Telemetry]]
- [[Sensors and Lidar]]
- [[Telemetry]]
- [[GPS Rescue and Buzzer]]
- [[ESCs and DShot]]
