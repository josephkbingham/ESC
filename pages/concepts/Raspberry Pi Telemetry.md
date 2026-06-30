---
title: Raspberry Pi Telemetry
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-raspberry-pi-mavlink-docs]]", "[[src-expresslrs-official-docs]]"]
tags: [raspberry-pi, telemetry, mavlink, companion-computer]
---

# Raspberry Pi Telemetry

Yes, telemetry can go to a Raspberry Pi. The right design depends on where the Pi is located.

## Option A - Pi On The Drone

Use this when the Pi is a companion computer for logging, computer vision, LTE/WiFi relay, MAVSDK, MAVROS, or onboard scripts.

Path:

`flight controller UART/USB -> Raspberry Pi -> logs/scripts/network`

Best firmware fit:

- ArduPilot or PX4: normal companion-computer architecture using MAVLink.
- Betaflight: possible for limited data through MSP or Betaflight MAVLink features, but less natural than ArduPilot/PX4.

Typical Pi software:

- `mavlink-router`
- `MAVProxy`
- `mavp2p`
- `pymavlink`
- MAVSDK
- ROS/MAVROS if the project needs it

This does not require telemetry to travel over ELRS first. The Pi reads the flight controller directly.

## Option B - Pi On The Ground

Use this when the Pi is a ground station, logger, relay, or small field computer.

Path with ExpressLRS MAVLink:

`flight controller MAVLink -> ELRS receiver -> 915 MHz ELRS link -> Bandit/TX module -> USB or WiFi/UDP -> Raspberry Pi`

This can let a Pi run ground-station tools, log MAVLink, or forward data to another machine. With a TX Backpack, MAVLink can be forwarded over WiFi/UDP; with a compatible external TX module, USB serial may also be used.

## Important ELRS Caveats

- MAVLink mode is different from normal CRSF mode.
- Current ExpressLRS docs prefer MAVLink mode over AirPort for MAVLink telemetry.
- AirPort acts like a transparent serial bridge and replaces the normal RC link unless you use a second ELRS link.
- Single-band legacy 900 MHz ELRS hardware can be slow for MAVLink. It is fine for basic telemetry, but parameter downloads and mission uploads can be painful.
- 2.4 GHz or dual-band/LR1121 hardware is better if MAVLink ground-station throughput is a major goal.

## Recommendation For This BOM

For a first Betaflight FPV build:

- Use normal CRSF telemetry to the [[RadioMaster TX12 Mark II]] first.
- Put key data in OSD and radio voice alerts: battery, GPS sats, LQ/RSSI dBm, failsafe, and beeper.
- Add Raspberry Pi telemetry later after the aircraft is stable.

For a serious Pi/autonomy/ground-station build:

- Consider ArduPilot/PX4 instead of plain Betaflight.
- Use MAVLink as the main telemetry protocol.
- Decide whether the Pi is onboard, ground-side, or both.

## Related

- [[ExpressLRS and Long Range Comms]]
- [[Flight Controller and Firmware]]
- [[Sensors and Lidar]]
- [[Telemetry]]
- [[RadioMaster Bandit Micro ELRS 915MHz]]
