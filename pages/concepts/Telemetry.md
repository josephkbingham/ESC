---
title: Telemetry
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-sensor-firmware-telemetry-docs]]", "[[src-expresslrs-official-docs]]", "[[src-betaflight-dshot-docs]]"]
tags: [telemetry, crsf, mavlink, expresslrs]
---

# Telemetry

Telemetry is data sent back from the aircraft to the pilot radio, OSD, ground station, or Raspberry Pi. Control goes uplink from pilot to drone; telemetry comes downlink from drone to pilot/ground.

## Typical Betaflight CRSF Telemetry

With [[ExpressLRS and Long Range Comms]] in normal CRSF mode, the radio can receive:

| Category | Examples |
| --- | --- |
| Link health | RSSI dBm, link quality, SNR, RF mode/update rate, transmit power |
| Battery | voltage, current, consumed mAh, battery percent if configured |
| GPS | coordinates, ground speed, heading, altitude, satellites |
| Attitude | pitch, roll, yaw |
| State | armed/disarmed, flight mode, failsafe state |

These values can be shown on the [[RadioMaster TX12 Mark II]], used for voice alerts, displayed in OSD, or logged by a ground-side device if the link path supports it.

## ESC Telemetry

ESC telemetry is separate from normal flight-controller telemetry. Depending on ESC hardware and firmware, it can include:

- motor RPM
- ESC temperature
- ESC voltage
- ESC current
- status/fault data

The BOM's [[SpeedyBee F405 V3 Stack]] source says the BLS 50A ESC has no ESC telemetry. Treat ESC temperature/RPM/current telemetry as not available until verified on the exact ESC and firmware. DShot motor commands still work without ESC telemetry.

## MAVLink Telemetry

MAVLink is the richer telemetry/control protocol normally used by ArduPilot, PX4, Mission Planner, QGroundControl, and companion computers such as a Raspberry Pi.

Use MAVLink when you want:

- ground-station maps
- mission upload/download
- parameter management
- rich sensor data
- companion-computer control
- onboard/ground-side logging

Betaflight has a MAVLink-over-ELRS path, but ArduPilot/PX4 are the natural choice when MAVLink is central to the build.

## What Telemetry Does Not Do

- It does not replace the video feed.
- It does not guarantee failsafe recovery.
- It does not make a long-range flight legal by itself.
- It does not mean every connected sensor will be forwarded automatically; firmware must know how to publish the data.

## Related

- [[ExpressLRS and Long Range Comms]]
- [[Raspberry Pi Telemetry]]
- [[Sensors and Lidar]]
- [[ESCs and DShot]]

