---
title: Sensors and Lidar
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-sensor-firmware-telemetry-docs]]", "[[src-component-vendor-specs]]"]
tags: [sensors, lidar, rangefinder, flight-controller]
---

# Sensors and Lidar

Yes, you can add LiDAR or other sensors, but the right architecture depends on what you want the sensor to do.

## Where Sensors Connect

Most sensors connect to the flight controller or to a companion computer, not to the ESC.

| Destination | Good For | Notes |
| --- | --- | --- |
| Flight-controller UART | GPS, serial LiDAR/rangefinder, MAVLink devices, receiver, VTX control | UARTs are limited; plan before soldering. |
| Flight-controller I2C | compass, barometer, some distance sensors | Bus length/noise can be a problem on drones. |
| Flight-controller ADC | voltage/current/RSSI-style analog signals | Limited inputs, firmware support required. |
| CAN/DroneCAN | robust external peripherals on autopilot builds | Usually ArduPilot/PX4, not a typical Betaflight-first path. |
| Raspberry Pi / companion computer | cameras, depth cameras, mapping, computer vision, high-rate logging | Better for heavy compute than an F405 flight controller. |
| ESC | motor drive, maybe ESC telemetry | Not for general sensors. |

## Betaflight vs ArduPilot/PX4

Betaflight can support some sensors, including GPS, barometers, compasses, sonar/rangefinder options, battery/current sensors, blackbox, and telemetry. It is still primarily an FPV flight-performance firmware.

Use Betaflight first if the goal is:

- manual FPV
- GPS rescue
- OSD and radio telemetry
- simple sensor additions

Use ArduPilot or PX4 if the goal is:

- LiDAR altitude hold or precision landing
- obstacle avoidance
- optical flow
- depth cameras
- autonomous missions
- companion-computer integration
- rich MAVLink telemetry to a ground station or Raspberry Pi

## LiDAR Options

Common LiDAR/rangefinder use cases:

- downward rangefinder for low-altitude height control
- forward rangefinder for obstacle sensing
- 360 degree LiDAR for mapping/proximity
- depth camera on a Raspberry Pi or companion computer

For this BOM, a small serial/I2C rangefinder is the practical first sensor experiment. A 360 degree LiDAR or depth camera pushes the project toward ArduPilot/PX4 plus a companion computer.

## Practical Limits On The SpeedyBee F405 V3

The [[SpeedyBee F405 V3 Stack]] can accept additional inputs only if three things are true:

- there is a free physical port or pad
- the voltage and signal type match
- the firmware supports that sensor/protocol

The F405 MCU has limited CPU/RAM compared with larger autopilot boards. It is fine for a normal FPV build, but it is not the right place for heavy perception or mapping.

## Recommendation

For the first build:

- keep the flight controller simple
- use GPS, buzzer, receiver, VTX control, and battery telemetry first
- add one sensor at a time
- if LiDAR is important, pick firmware and sensor together before buying hardware

## Related

- [[Flight Controller and Firmware]]
- [[Raspberry Pi Telemetry]]
- [[Telemetry]]
- [[SpeedyBee F405 V3 Stack]]

