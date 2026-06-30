---
title: ExpressLRS and Long Range Comms
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-expresslrs-official-docs]]", "[[src-faa-us-drone-rules]]", "[[src-component-vendor-specs]]"]
tags: [expresslrs, long-range, telemetry, fpv]
---

# ExpressLRS and Long Range Comms

ExpressLRS is the control and telemetry link in the BOM. It is separate from the 5.8 GHz analog video link. A long-range build needs both links to be reliable, plus GPS recovery and a legal flight plan.

## BOM-Specific Architecture

| Function | BOM Parts | Notes |
| --- | --- | --- |
| Pilot radio | [[RadioMaster TX12 Mark II]] | Internal ELRS is 2.4 GHz on the ELRS model. |
| 915 MHz TX | [[RadioMaster Bandit Micro ELRS 915MHz]] | Required for the listed 915 MHz receiver. |
| 915 MHz RX | [[ExpressLRS Nano Receiver 915MHz]] | Wire to FC UART using CRSF. |
| Video | [[AKK Race Ranger VTX]], [[Caddx Ratel 2]], goggles | Analog 5.8 GHz; range depends heavily on antennas, output, terrain, and legality. |
| Recovery | [[Beitian BN-220 GPS]], buzzer | Needed before treating the aircraft as long-range capable. |

## 900 MHz vs 2.4 GHz

900 MHz/FCC915:

- longer wavelength and generally better penetration around obstacles
- larger antennas
- lower packet rates on common SX127x hardware
- useful in congested 2.4 GHz environments
- requires matching 900 MHz transmitter and receiver hardware

2.4 GHz:

- smaller antennas
- higher packet-rate options on common hardware
- often enough range for most legal visual-line-of-sight FPV
- more Wi-Fi and Bluetooth noise in some locations

The important rule: band must match band. A 2.4 GHz internal TX cannot bind to a 915 MHz receiver.

## How The TX12 And Bandit Work Together

The [[RadioMaster TX12 Mark II]] is the handheld radio: sticks, switches, screen, model memory, EdgeTX mixer, and battery. The [[RadioMaster Bandit Micro ELRS 915MHz]] is an external RF module that plugs into the radio's module bay.

Control path:

`sticks/switches -> EdgeTX model -> external CRSF module output -> Bandit Micro 915 MHz radio link -> 915 MHz ELRS receiver -> flight controller UART -> motor commands`

Telemetry path:

`flight controller sensors -> ELRS receiver -> Bandit Micro -> TX12 screen/voice alerts`

The TX12 internal ELRS radio and the Bandit are separate transmitters. For this BOM, use the Bandit because the aircraft receiver is 915 MHz. The TX12 internal 2.4 GHz ELRS radio is useful only when flying a 2.4 GHz ELRS receiver.

## Value Added By The Bandit Module

- Makes the TX12 compatible with the BOM's 915 MHz receiver.
- Adds a 900 MHz control link without replacing the whole radio.
- Lets one radio support multiple aircraft: 2.4 GHz ELRS with the internal module, 915 MHz ELRS with the Bandit.
- Can improve link margin in some long-range or high-2.4-GHz-noise environments.
- Gives telemetry back to the radio for link warnings, battery warnings, GPS data, and failsafe awareness.
- Keeps the expensive/user-facing part, the radio controller, separate from the RF-band choice.

## Link Health

Track these together:

- Link Quality (LQ): how many expected packets are arriving.
- RSSI dBm: received signal strength in dBm, not a generic percent value.
- SNR: signal-to-noise ratio.
- Telemetry ratio: too much telemetry can reduce control-link margin.
- Packet rate: lower rates usually improve range margin.

Good long-range practice is to set voice warnings for LQ/RSSI dBm and turn back before the link is marginal.

See [[Telemetry]] for the aircraft data that can come back over CRSF, ESC telemetry, or MAVLink.

## MAVLink and Telemetry

For Betaflight, CRSF telemetry is usually enough: battery, GPS, link stats, and basic sensors. For ArduPilot/PX4, MAVLink becomes more important.

Current ExpressLRS docs say AirPort is not the preferred MAVLink path after ELRS 3.5. Use ELRS MAVLink mode when MAVLink is required, and avoid expecting high throughput from single-band legacy 900 MHz hardware.

If the telemetry endpoint is a Raspberry Pi, see [[Raspberry Pi Telemetry]]. The Pi can either sit onboard and read the flight controller directly, or sit on the ground and receive MAVLink through an ELRS MAVLink link.

## Video Is Usually The Limiter

The 915 MHz ELRS link can be stronger than the analog 5.8 GHz video link. That does not make the aircraft safe to fly farther. Plan around the weakest practical link:

- video clarity
- legal visual line of sight
- battery reserve
- GPS rescue confidence
- failsafe behavior
- terrain masking

## US Legal Baseline

For US recreational flying, the FAA rules page is the baseline source. Key implications for this build:

- Long-range radios do not grant beyond-visual-line-of-sight permission.
- Pass TRUST and keep proof available.
- Register if required and comply with Remote ID unless operating under an accepted exception such as a FRIA.
- Follow airspace restrictions and local rules.

## Setup Checklist

- Flash TX module and RX to matching ELRS major version.
- Set correct regulatory domain, such as FCC915 in the US.
- Use a bind phrase and confirm the receiver binds.
- Configure flight-controller UART as CRSF Serial RX.
- Confirm telemetry appears on the radio.
- Set dynamic power thoughtfully.
- Do a low-power range test before first real flight.
- Test failsafe with props removed.
