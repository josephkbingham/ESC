---
title: GPS Rescue and Buzzer
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]", "[[src-faa-us-drone-rules]]"]
tags: [gps, failsafe, rescue]
---

# GPS Rescue and Buzzer

GPS and a buzzer are minimum recovery tools for a long-range FPV quad. They do not make an unreliable build safe, but they reduce the chance of losing the aircraft after a link or video problem.

## GPS Setup

- Wire [[Beitian BN-220 GPS]] to a UART.
- Confirm baud rate, protocol, and satellite lock.
- Mount with sky view and distance from VTX/ESC noise.
- Wait for home point before arming for any distance flight.

## Rescue/Failsafe

For Betaflight GPS Rescue:

- Configure angle, altitude, throttle, return speed, and sanity checks.
- Test at short distance and safe altitude.
- Treat first tests as emergency-mode tests, not normal navigation.

For ArduPilot/PX4:

- Return-to-home is more central to the autopilot stack, but setup is also more involved.

## Buzzer

- Use a self-powered buzzer if possible.
- Put beeper activation on a radio switch.
- Confirm it still works after main battery disconnect if it is self-powered.

## Related

- [[ExpressLRS and Long Range Comms]]
- [[Flight Controller and Firmware]]
- [[Build Safety and Bring-Up]]

