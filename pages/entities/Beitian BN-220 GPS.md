---
title: Beitian BN-220 GPS
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [gps, navigation, rescue]
---

# Beitian BN-220 GPS

The [[Beitian BN-220 GPS]] provides position data for OSD, home direction, rescue behavior, and post-flight analysis.

## Role

- Supplies latitude, longitude, speed, and satellite data to the flight controller.
- Enables GPS rescue behavior in Betaflight or return-to-home in autopilot firmware.
- Helps locate the aircraft after a forced landing when paired with a buzzer.

## Build Notes

- Mount with a clear sky view, usually at the rear/top of the frame.
- Keep away from VTX, ESC phase wires, and carbon shielding.
- Wire to a free UART with correct voltage.
- Verify satellite lock and home position before arming for long flights.
- Do not trust rescue behavior until it has been configured and tested conservatively.

## Related

- [[GPS Rescue and Buzzer]]
- [[Flight Controller and Firmware]]
- [[ExpressLRS and Long Range Comms]]

