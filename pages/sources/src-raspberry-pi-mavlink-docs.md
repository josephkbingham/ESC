---
title: Raspberry Pi MAVLink Telemetry Docs
type: source
created: 2026-06-28
updated: 2026-06-28
tags: [raspberry-pi, mavlink, telemetry, ground-station]
---

# Raspberry Pi MAVLink Telemetry Docs

Consulted sources:

- ExpressLRS MAVLink mode: https://www.expresslrs.org/software/mavlink/
- ExpressLRS AirPort mode: https://www.expresslrs.org/software/airport/
- Betaflight MAVLink over ELRS: https://betaflight.com/docs/wiki/guides/current/MAVLinkELRS
- ArduPilot Raspberry Pi via MAVLink: https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html
- ArduPilot Crossfire and ELRS RC systems: https://ardupilot.org/copter/docs/common-tbs-rc.html

## Takeaways

- ExpressLRS MAVLink mode can carry bidirectional MAVLink telemetry downlink and RC/control uplink over one ELRS radio link.
- ExpressLRS MAVLink mode is the preferred MAVLink path over AirPort on current ELRS; AirPort is a transparent serial bridge and replaces the normal RC link unless you use a separate ELRS pair.
- ExpressLRS MAVLink requires compatible ESP-based ELRS hardware. STM32-based ELRS hardware cannot run MAVLink mode.
- TX modules with a TX Backpack can forward MAVLink over WiFi/UDP to a ground-control device. USB serial is also possible for compatible external modules.
- ExpressLRS documentation warns that legacy single-band 900 MHz hardware is slow for MAVLink compared with 2.4 GHz or dual-band/LR1121 hardware.
- Betaflight has a MAVLink-over-ELRS path for connecting to ground-control software, but plain CRSF is still the simpler normal FPV setup.
- ArduPilot documents Raspberry Pi companion-computer telemetry over UART using MAVProxy, mavlink-router, mavp2p, or related tools.

