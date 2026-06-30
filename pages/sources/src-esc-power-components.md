---
title: ESC Power Component Selections
type: source
created: 2026-06-29
updated: 2026-06-29
tags: [esc, power, regulator, comparator, dc-link, sourcing]
---

# ESC Power Component Selections

This source records the Rev A off-the-shelf component selections for the [[STM32 Custom ESC]] auxiliary rails, hardware overcurrent trip, and DC-link/transient clamp strategy.

Stock notes are point-in-time checks from DigiKey on 2026-06-29. Re-check distributor stock before ordering, but keep the selected electrical functions unless a substitute is explicitly reviewed.

## Consulted Product Pages

- TI `LMR51610`: https://www.ti.com/product/LMR51610
- TI `TPS7A20`: https://www.ti.com/product/TPS7A20
- TI `OPA320`: https://www.ti.com/product/OPA320
- TI `TLV3202`: https://www.ti.com/product/TLV3202
- TI `REF2033`: https://www.ti.com/product/REF2033
- DigiKey listings for `LMR51610YFDBVR`, `TPS7A2033PDBVR`, `OPA320AIDBVR`, `TLV3202AIDGK`, `SN74LVC32APWR`, `SRN6045-220M`, `RG1608P-5232-B-T5`, `RT0603BRD0710KL`, `RT0603BRD0734KL`, `C3216X7R1C106K160AC`, `C3216X7R2A104K160AA`, `C3225X7S2A475K200AB`, `EEU-FR1H471`, and `SM8S30A`.

## Takeaways

- `LMR51610YFDBVR` is the selected `5V_DRV` buck converter: `65 V` input rating, `1 A` output class, adjustable output, and SOT-23-6 package. DigiKey showed stock for the `YFDBVR` suffix when `YDBVR` was out.
- `TPS7A2033PDBVR` is the selected `3V3_LOGIC` regulator: fixed `3.3 V`, `300 mA`, low-noise/high-PSRR LDO. DigiKey showed large stock.
- `REF2033` is electrically attractive because it provides `3.3 V` and `1.65 V`, but the checked `REF2033AIDDCR`/`REF2033AIDDCT` listings were out of stock. Rev A therefore uses a ratiometric `3V3_ANALOG / 2` divider buffered by `OPA320AIDBVR`.
- `OPA320AIDBVR` is the selected `1.65 V` buffer: RRIO, low input bias, `20 MHz` class op amp, stocked in SOT-23-5.
- `TLV3202AIDGK` is the selected external comparator for the `+/-90 A` hardware trip. It is a dual `40 ns` push-pull comparator; three packages implement one high and one low threshold per phase.
- `SN74LVC32APWR` is the selected OR-gate package to combine six comparator outputs into one active-high `OC_FAULT` timer-break input.
- `Yageo RT0603BRD0710KL` (`10 kOhm`, `0.1%`) and `Yageo RT0603BRD0734KL` (`34 kOhm`, `0.1%`) are stocked thin-film divider resistors for the `0.75 V` and `2.55 V` overcurrent thresholds.
- `Bourns SRN6045-220M` is the selected `22 uH` buck inductor for the initial `5V_DRV` supply.
- `TDK C3225X7S2A475K200AB` (`4.7 uF`, `100 V`, X7S, 1210) and `TDK C3216X7R2A104K160AA` (`0.1 uF`, `100 V`, X7R, 1206) are selected local DC-link MLCCs.
- `Panasonic EEU-FR1H471` (`470 uF`, `50 V`) is the selected input bulk capacitor; use two in Rev A.
- `Littelfuse SM8S30A` is the selected input TVS: `30 V` working standoff, about `48.4 V` clamp, surface-mount high-power package. It does not replace external anti-spark/precharge handling.

## Pages Using This Source

- [[STM32 Custom ESC]]
- [[Open Questions]]