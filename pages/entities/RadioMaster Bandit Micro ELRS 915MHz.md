---
title: RadioMaster Bandit Micro ELRS 915MHz
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]", "[[src-expresslrs-official-docs]]"]
tags: [radiomaster, expresslrs, transmitter-module, 915mhz]
---

# RadioMaster Bandit Micro ELRS 915MHz

The [[RadioMaster Bandit Micro ELRS 915MHz]] is the external module that makes the BOM's 915 MHz receiver usable with the [[RadioMaster TX12 Mark II]].

## Role

- Provides the 900 MHz ExpressLRS transmitter side.
- Installs in the TX12 Mark II micro module bay.
- Sends CRSF commands and receives telemetry from the aircraft.

## Value Added

Without this module, the TX12 Mark II ELRS model is a 2.4 GHz ELRS radio and will not bind to the BOM's 915 MHz receiver. The Bandit adds the correct 915 MHz RF front end while still using the TX12's sticks, switches, EdgeTX model setup, screen, and alerts.

In practical terms, it turns the TX12 into a dual-band-capable setup across different aircraft: internal 2.4 GHz for 2.4 GHz receivers, external Bandit for 915 MHz receivers.

## Build Notes

- Use the correct regional firmware domain, such as FCC915 in the US.
- Confirm receiver and module firmware major version match.
- Use a fan or temperature-aware power setting for high-output bench work.
- Long range usually benefits more from clean antennas and lower packet rate than from blindly increasing transmit power.

## Related

- [[ExpressLRS Nano Receiver 915MHz]]
- [[ExpressLRS and Long Range Comms]]
- [[RadioMaster TX12 Mark II]]
