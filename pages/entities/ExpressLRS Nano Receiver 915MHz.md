---
title: ExpressLRS Nano Receiver 915MHz
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-expresslrs-official-docs]]"]
tags: [expresslrs, receiver, radio, 915mhz]
---

# ExpressLRS Nano Receiver 915MHz

The [[ExpressLRS Nano Receiver 915MHz]] is the aircraft-side RC receiver in the BOM. It should be wired to the flight controller over CRSF.

## Must Match

- Frequency band: 900 MHz/FCC915 receiver with a 900 MHz/FCC915 transmitter module.
- Firmware: same ExpressLRS major version as the transmitter module.
- Binding: same bind phrase or manual bind procedure.
- UART: flight controller UART configured as Serial RX with CRSF provider.

## Antenna Placement

- Keep the receiver antenna outside the carbon shadow of the frame.
- Keep it away from battery leads, ESC phase wires, and VTX antenna.
- Use strain relief so crashes do not pull the U.FL/IPEX connector off the board.
- On long-range builds, receiver antenna placement is as important as output power.

## Related

- [[RadioMaster Bandit Micro ELRS 915MHz]]
- [[RadioMaster TX12 Mark II]]
- [[ExpressLRS and Long Range Comms]]
- [[Wiring Connectors and Harnessing]]

