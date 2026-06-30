---
title: ExpressLRS Official Docs
type: source
created: 2026-06-28
updated: 2026-06-28
tags: [expresslrs, elrs, radio, telemetry]
---

# ExpressLRS Official Docs

Consulted sources:

- ExpressLRS home: https://www.expresslrs.org/
- Hardware selection: https://www.expresslrs.org/hardware/hardware-selection/
- FAQ: https://www.expresslrs.org/faq/
- Firmware options and regulatory domains: https://www.expresslrs.org/quick-start/firmware-options/
- Getting started and supported targets: https://www.expresslrs.org/quick-start/getting-started/
- Signal health: https://www.expresslrs.org/info/signal-health/
- Dynamic transmit power: https://www.expresslrs.org/software/dynamic-transmit-power/
- Gemini mode: https://www.expresslrs.org/software/gemini/
- AirPort note: https://www.expresslrs.org/software/airport/
- MAVLink mode: https://www.expresslrs.org/software/mavlink/
- ExpressLRS GitHub latest release API check: https://github.com/ExpressLRS/ExpressLRS/releases/latest
- ExpressLRS Configurator latest release API check: https://github.com/ExpressLRS/ExpressLRS-Configurator/releases/latest

## Current Release Check

As checked on 2026-06-28:

- ExpressLRS firmware latest release: `3.6.4`, published 2026-06-08.
- ExpressLRS Configurator latest release: `v1.7.11`, published 2025-10-23.

## Takeaways

- [[ExpressLRS and Long Range Comms]] is an open source RC link focused on range, speed, and throughput.
- ELRS hardware is band-specific. A 900 MHz transmitter module only works with 900 MHz receivers; a 2.4 GHz transmitter only works with 2.4 GHz receivers.
- Receivers and transmitter modules should use the same major ELRS version, matching binding phrase, and correct regulatory domain.
- 2.4 GHz is popular because of cost, small antennas, high packet rates, and large practical range.
- 900 MHz is still useful for high-Wi-Fi-noise environments and slightly better penetration, but packet rates and data throughput are lower on legacy 900 MHz hardware.
- Gemini uses true-diversity hardware to improve link quality. Xrossband Gemini needs appropriate dual-band LR1121-class hardware; it is not implied by ordinary single-band 900 MHz modules.
- ELRS signal health should be judged with link quality, RSSI dBm, and SNR together. Do not rely only on a percent-style RSSI display.
- AirPort is no longer the preferred path for MAVLink after ELRS 3.5. Use ELRS MAVLink mode when MAVLink is the goal, and avoid MAVLink mode on single-band legacy 900 MHz hardware unless very low throughput is acceptable.

