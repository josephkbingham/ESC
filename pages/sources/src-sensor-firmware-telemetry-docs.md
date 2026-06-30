---
title: Sensor Firmware Telemetry Docs
type: source
created: 2026-06-28
updated: 2026-06-28
tags: [sensors, lidar, telemetry, firmware, open-source]
---

# Sensor Firmware Telemetry Docs

Consulted sources:

- Betaflight repository: https://github.com/betaflight/betaflight
- Betaflight supported sensors: https://betaflight.com/docs/wiki/guides/current/Supported-Sensors
- Betaflight telemetry: https://betaflight.com/docs/wiki/guides/current/Telemetry
- Betaflight MAVLink over ELRS: https://betaflight.com/docs/wiki/guides/current/MAVLinkELRS
- Betaflight ESC telemetry: https://betaflight.com/docs/wiki/guides/current/ESC-Telemetry
- ArduPilot rangefinder landing page: https://ardupilot.org/copter/docs/common-rangefinder-landingpage.html
- PX4 distance sensors: https://docs.px4.io/main/en/sensor/rangefinders
- ArduPilot repository: https://github.com/ArduPilot/ardupilot
- PX4 repository: https://github.com/PX4/PX4-Autopilot
- ExpressLRS repository: https://github.com/ExpressLRS/ExpressLRS
- ExpressLRS signal health: https://www.expresslrs.org/info/signal-health/
- Bluejay ESC firmware: https://github.com/bird-sanctuary/bluejay
- AM32 ESC firmware: https://github.com/AlkaMotors/AM32-MultiRotor-ESC-firmware

## Takeaways

- Betaflight is open-source flight-controller firmware under GPL-3.0 and is focused on manual FPV performance.
- ArduPilot is open-source autopilot firmware under GPL-3.0 and supports many external peripherals, including many rangefinder, proximity, optical-flow, and companion-computer options.
- PX4 is open-source autopilot firmware under BSD-3-Clause and also supports distance sensors and companion-computer workflows.
- ExpressLRS is open-source radio-control-link firmware.
- The SpeedyBee flight-controller hardware is a commercial board. The firmware it runs can be open source; the hardware itself should not be assumed to be open-source hardware.
- The SpeedyBee BLS 50A ESC in the BOM is a BLHeli_S-class commercial ESC. The ESC accepts motor-control commands from the flight controller; it is not where general sensors should be connected.
- Bluejay is an open-source successor firmware for supported BLHeli_S/Busy Bee ESCs. Compatibility with any specific ESC must be verified before flashing.
- AM32 is open-source ESC firmware for supported STM32-based ESCs and is relevant to a future custom STM32 ESC path, not necessarily the BOM ESC.
- Betaflight CRSF telemetry includes link stats, GPS, battery, attitude, and flight mode fields.
- ESC telemetry can include ESC voltage/current/temperature/RPM only when the ESC hardware, ESC firmware, wiring, and flight firmware all support it.

