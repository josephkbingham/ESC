---
title: ESC Power Component Selections
type: source
created: 2026-06-29
updated: 2026-07-12
tags: [esc, power, regulator, comparator, dc-link, sourcing]
---

# ESC Power Component Selections

This source records the Rev A off-the-shelf component selections for the [[STM32 Custom ESC]] auxiliary rails, hardware overcurrent trip, and DC-link/transient clamp strategy.

Stock notes are point-in-time checks from DigiKey on 2026-06-29. Re-check distributor stock before ordering, but keep the selected electrical functions unless a substitute is explicitly reviewed.

## Consulted Product Pages

- EPC `EPC2302` product page and datasheet: https://epc-co.com/epc/products/gan-fets-and-ics/epc2302 and https://epc-co.com/epc/documents/datasheets/EPC2302_datasheet.pdf
- EPC `EPC2302` PSpice-model endpoint and KiCad-library endpoint: https://epc-co.com/epc/documents/spice-files/PSPICE/EPC2302_V2_PSPICE.net and https://epc-co.com/epc/documents/KiCad/EPC-KiCad-Library.zip
- TI `LMG1210` datasheet: https://www.ti.com/lit/gpn/lmg1210
- TI `INA241A2`: https://www.ti.com/product/INA241A
- TI `LMR51610`: https://www.ti.com/product/LMR51610
- TI `TPS7A20`: https://www.ti.com/product/TPS7A20
- TI `OPA320`: https://www.ti.com/product/OPA320
- TI `TLV3202`: https://www.ti.com/product/TLV3202
- TI `REF2033`: https://www.ti.com/product/REF2033
- Vishay `WSLP3921`: https://www.vishay.com/en/product/30184/
- Murata `NCU18XH103FBSRB`: https://www.murata.com/en-us/products/productdetail?partno=NCU18XH103FBSRB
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
- `EPC2302` datasheet v1.1 defines pad 1 as gate, pads 2/4/6 as source, and pads 3/5/7 as drain. The source-potential exposed top is not treated as an eighth PCB terminal. Read-only supplied EPC libraries were found after the automated endpoints rejected retrieval: the aggregate model hash is `36f8cafc...61b86`, and the Q4 2024 cross-reference maps EPC2302 to the `D0606F_100V` footprint hash `1ab6b03c...b2e3c`. Product-page V2 model equivalence remains open.
- `LMG1210` PWM mode is the provisional Rev A selection. Two `88.7 kOhm`, `0.1%` dead-time resistors per driver calculate to about `7.92 ns`; the vendor-model nominal test measured `7.96 ns` low-to-high and `6.93 ns` high-to-low at the 50% gate crossings with no overlap. EPC/layout corners and bench double-pulse validation are still required.
- `WSLP3921L5000FEA` is the locked phase shunt: `0.5 mOhm`, `1%`, `9 W at 70 C`. A four-pad project-local Kelvin footprint is required, and the board must be derated from measured terminal temperature.
- `NCU18XH103FBSRB` is the locked power-stage NTC: `10 kOhm`, `1%`, B3380 `0.5%`, `-55 to 150 C`. It replaces the earlier NRND NCP18 candidate.

## Model and Verification Caveats

- The downloaded TI `LMR51610` transient model is encrypted for PSpice and QSPICE rejects an encrypted primitive as an unknown device. Auxiliary-rail startup is therefore `BLOCKED`, not passed by substituting an ideal buck.
- The bounded behavioral downstream-rail deck reaches `1.615 V` at `IREF_1V65` during its 1 mA/maximum-load case versus the frozen `1.625 V` minimum. Because the behavioral LDO/output resistance is not authoritative, the design remains blocked for a compatible model or bench validation rather than being tuned to the placeholder.
- The hashed official aggregate EPC2302 model reaches about `145.5 V` low-side `VDS` in the nominal 60 A/3 nH/1 Ohm double-pulse deck. This is a design `FAIL` against the 80 V limit and requires loop-inductance, gate-resistance, and snubber remediation before corner or bench signoff.
- Mitigation evidence is mixed: 4.7 Ohm still overshoots to 95.7 V; 10 Ohm contains `VDS` but violates the −0.5 V gate guard band; the 330 pF phase snubber does not fix that gate transient. A modeled 5 pF source-to-gate Schottky clamp plus 10 Ohm passes one nominal point, but no diode is selected or added to the BOM until actual LMG1210 interaction and full corners are validated.
- Vendor models for `LMG1210`, `INA241A2`, and `TLV3201` are recorded by filename and SHA-256 in `hardware/esc/sim/models/manifest.json`; the TLV3201 single-comparator model is used to represent each channel of the selected dual TLV3202.
- The exact QSPICE decks, frozen limits, results, plots, and pass/block reasons are published under `hardware/esc/sim/` and `hardware/esc/reports/`. Behavioral fallback models are diagnostic only and cannot open the SKiDL release gate.

## Pages Using This Source

- [[STM32 Custom ESC]]
- [[ESC Rev A Verification Status]]
- [[Open Questions]]
