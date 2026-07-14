# Rev A circuit definition

Circuit revision: `ESC-REV-A-2026-07-12`. Net spelling in this document is contractual and matches the SKiDL source.

## Safety findings resolved by this revision

- The PCB has no reverse-polarity stage and no onboard high-current fuse. Adding either at 60 A materially changes loss, size, and layout, so Rev A instead requires a keyed external QS8 anti-spark connection, polarity check, current-limited first power, and external fuse. This remains a deliberate bench-only limitation.
- Two radial electrolytics cannot be assumed to carry the full inverter ripple. Six local 100 V ceramics carry the fast loop; capacitor ripple and temperature are bench acceptance items.
- The original 1 W-class shunt candidates were thermally inadequate at 60 A. Rev A uses a 9 W `WSLP3921L5000FEA` with Kelvin PCB sense pickoffs.
- Push-pull comparator outputs may not be wire-ORed. Two `SN74LVC32APWR` devices implement the six-input tree.
- LMG1210 mode is provisionally PWM mode, one PWM plus one independent enable per phase, with 88.7 kΩ `DHL`/`DLH` resistors (about 7.9 ns nominal). The nominal A/B model run favors PWM mode, but the release lock remains blocked until EPC switching and timing corners pass; independent-input mode is the controlled B alternative.
- A read-only official EPC aggregate library is present under `raw/`, hashed, and contains an EPC2302 model; the Q4 2024 KiCad cross-reference maps EPC2302 to footprint `D0606F_100V`. The product-page V2 PSpice endpoint still rejects automated retrieval, so model equivalence remains `BLOCKED`. More importantly, the official aggregate-model nominal 60 A/3 nH/1 Ω deck reaches about 145.5 V `VDS`; the current Rev A switching loop therefore `FAILS` the 80 V acceptance limit and must be remediated with layout-inductance, gate-resistance, and snubber sweeps before release.
- Initial mitigation points at the same 60 A/3 nH condition are evidence, not circuit changes: 4.7 Ω gives 95.7 V and −0.664 V high-side `VGS`; 10 Ω gives 62.5 V but −0.709 V; adding the defined 10 Ω/330 pF phase snubber does not materially improve the negative gate transient. A simulation-only 10 Ω plus modeled 5 pF source-to-gate Schottky clamp reaches 72.3 V and −0.451 V and passes that one nominal deck. No clamp is added to the BOM until an exact device, actual LMG1210 output model, switching loss, false-turn-on behavior, and all corners are qualified.

## Stable rails and interfaces

`VBAT`, `PGND`, `5V_DRV`, `3V3_LOGIC`, `3V3_ANALOG`, `IREF_1V65`, `PH_U`, `PH_V`, `PH_W`, `ISENSE_U`, `ISENSE_V`, `ISENSE_W`, `PWM_U`, `PWM_V`, `PWM_W`, `DRV_EN_U`, `DRV_EN_V`, `DRV_EN_W`, `OC_FAULT`, `VBUS_SENSE`, `TEMP_U`, `TEMP_V`, `TEMP_W`, `DSHOT_IN`, `SWDIO`, `SWCLK`, and `NRST` are stable names. Phase-local switching, bootstrap, and Kelvin nets are named with `_U`, `_V`, or `_W` suffixes.

## Battery input and DC link

- `J101` is a two-pad custom 8 AWG pigtail land pattern: pin 1 `VBAT`, pin 2 `PGND`. `W101` red and `W102` black 8 AWG stranded silicone leads are separate mechanical BOM lines.
- `D101` `SM8S30A` is connected cathode to `VBAT`, anode to `PGND`, adjacent to `J101`.
- `C101–C102` are `EEU-FR1H471`, 470 µF, 50 V radial capacitors from `VBAT` to `PGND`.
- `R101` is 10 kΩ, 0.5 W across `VBAT`/`PGND`; nominal stored-bus decay from 25.2 V to 5 V is 15.2 s.
- Each phase has two `C3225X7S2A475K200AB` 4.7 µF/100 V ceramics and one `C3216X7R2A104K160AA` 0.1 µF/100 V ceramic directly across its local `VBAT`/`PGND` commutation loop.
- `TP_VBAT` and `TP_PGND` are 2 mm loop-compatible test pads. Never attach a grounded oscilloscope lead directly to a floating/high-current switch node.
- The external QS8 anti-spark connector performs precharge. No repeated hard hot-plug is permitted into the 940 µF onboard bank.

## U/V/W half bridges

The following circuit is repeated for U, V, and W.

| Phase | Driver | High FET | Low FET | Shunt | Sense amp | Comparator | Motor pad |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U | `U201` | `Q201` | `Q202` | `R301` | `U301` | `U401` | `J201` |
| V | `U202` | `Q203` | `Q204` | `R302` | `U302` | `U402` | `J202` |
| W | `U203` | `Q205` | `Q206` | `R303` | `U303` | `U403` | `J203` |

- High-side and low-side `EPC2302` devices connect `VBAT → PH_* → PGND`. The package top is source-connected and must not contact a heatsink tied to another net.
- `LMG1210RVRT` uses external 5 V bypass: pins `VIN` and `VDD` both connect to `5V_DRV`; VSS pins and VSS thermal pad connect to the local quiet/Kelvin `PGND` return. HS pins and HS thermal pad connect to `PH_*`. `NC1` is tied to HS; true NC pins remain open.
- `EN/HI` is `DRV_EN_*`; a 10 kΩ pulldown at the driver holds both outputs disabled. `PWM/LI` is `PWM_*` through 33 Ω, with a 100 kΩ local pulldown.
- `DHL` and `DLH` each use 88.7 kΩ, 0.1% to VSS. From TI's `Rext = 900/tdt − 25` relation, nominal dead time is 7.92 ns. The two values are separate so asymmetric tuning remains possible after double-pulse work.
- `VDD` has 4.7 µF and 0.1 µF X7R to VSS. `BAT46WJ,115` connects anode `BST`, cathode `HB`; a 2.2 Ω series resistor is included to bound negative-HS surge current. `HB-HS` has 0.47 µF X7R. The local VDD capacitance is more than five times effective bootstrap capacitance.
- HO/LO drive gates through 1.0 Ω 0402 resistors; each gate has 10 kΩ to its own source. Optional parallel turn-off diode/resistor footprints are DNP and may only be populated from measured data.
- One unpopulated series RC (`10 Ω`, `330 pF`, 100 V C0G) is provided from each `PH_*` to `PGND`; one unpopulated DC-loop RC is provided across `VBAT`/`PGND` per phase. Values are starting candidates, not release-populated parts.
- Test points expose `PWM_*`, `DRV_EN_*`, `HO_*` referred to `PH_*`, `LO_*` referred to `PGND`, `HB_*`, and `PH_*`. High-side probing requires an appropriate differential probe.

## Phase current acquisition

- `RSH_U/V/W` are `WSLP3921L5000FEA`, 0.5 mΩ, 1%, rated 9 W at 70 °C with PCB-dependent derating. Each is placed between the low-side FET source return and `PGND`. Separate inner-edge copper picks off `SHUNT_*_P` and `SHUNT_*_N`.
- Each `INA241A2IDGKR` has IN+ from `SHUNT_*_P` and IN− from `SHUNT_*_N`, each through 10 Ω. A 1 nF C0G differential capacitor sits at the amplifier pins. Pin 4 NC is tied to ground per TI guidance. REF1 and REF2 connect to `IREF_1V65`.
- The amplifier uses `3V3_ANALOG`, with 0.1 µF plus 1 µF local bypass. OUT passes through 33 Ω to `ISENSE_*`; 1 nF C0G from the MCU side to analog ground gives a 33 ns nominal output pole.
- Transfer is `1.65 V + Iphase × 0.0005 Ω × 20`, or 10 mV/A. Kelvin routing is mandatory.

## External hardware overcurrent

- One `TLV3202AIDGKR` per phase compares `ISENSE_*` with `OC_HI_REF` and `OC_LO_REF`. Comparator supply is `3V3_ANALOG`; each has 0.1 µF local decoupling.
- `OC_HI_REF` is made by 10.0 kΩ top / 34.0 kΩ bottom from 3.3 V, nominal 2.55 V. `OC_LO_REF` is 34.0 kΩ top / 10.0 kΩ bottom, nominal 0.75 V. All four divider resistors are 0.1%; each reference has 10 nF C0G to analog ground and is buffered only by its local capacitance.
- Each signal and reference enters its comparator input through 100 Ω with 220 pF C0G to ground. A 33.2 kΩ feedback resistor runs from the high output to the high-comparator signal input, and another runs from the low output to the low-comparator reference input. The 100 Ω/33.2 kΩ ratio gives about 10 mV positive hysteresis without disturbing the shared threshold nets; the exact 10–25 mV result is a QSPICE acceptance item.
- Six active-high push-pull outputs feed an OR tree in `U404` and `U405`, both `SN74LVC32APWR`. Unused OR inputs are grounded; unused outputs are left open. The final output is `OC_FAULT`, with a 10 kΩ pulldown and 100 Ω series resistor into PC7/HRTIM1_FLT5.
- `FAULT_INJECT` reaches a spare final OR input through 1 kΩ and has a 100 kΩ pulldown. A header/test pad permits comparator-independent break testing.

## Auxiliary rails and 1.65 V reference

- `U501` is `LMR51610YFDBVR`. Pin 5 VIN is `VBAT`; pin 2 is `PGND`; pin 4 `BUCK_EN` is tied to VIN through `R503` 100 kΩ and to ground through `C504` 10 nF for a modest startup delay; pin 1 CB has `C501` 100 nF to pin 6 SW. `L501` is `SRN6045-220M`, 22 µH, from SW to `5V_DRV`.
- Buck input is `C511/C512` 4.7 µF/100 V plus `C513` 0.1 µF/100 V. Output is `C502/C503` 10 µF/16 V plus `C518` 0.1 µF. `R501` is 52.3 kΩ from output to FB and `R502` is 10.0 kΩ from FB to quiet ground, nominal 4.98 V.
- `U502` `TPS7A2033PDBVR` converts `5V_DRV` to `3V3_LOGIC`. EN is tied to IN; `C505/C507` are the 10 µF/0.1 µF input pair and `C506/C508` are the 10 µF/0.1 µF output pair. NC is open.
- `FB501` `BLM18KG121TN1D` feeds `3V3_ANALOG` from `3V3_LOGIC`; `C509`, `C510`, and `C514` are the 10 µF, 1 µF, and 0.1 µF analog-side capacitors to `AGND`. `AGND` is joined to `PGND` only through `NT1` adjacent to the MCU VDDA/VSSA decoupling return.
- `R504/R505`, both 10.0 kΩ 0.1%, divide `3V3_ANALOG`; `U503` `OPA320AIDBVR` buffers the midpoint. The output passes through `R506` 10 Ω to `IREF_1V65`, with `C515` 1 µF and `C516` 0.1 µF at the distribution node. `C517` is the OPA320 0.1 µF local supply bypass. The behavioral 0.1-to-1 mA load-step deck currently reaches 1.615 V under its pessimistic LDO/output-resistance assumptions, below the 1.625 V limit; this is a release blocker pending a compatible vendor model or bench validation, not a pass.
- Divider/reference, rail, and enable nodes have dedicated test points. `R607/R608`, both 100 kΩ 0.1%, divide `5V_DRV` to `5V_MON_DIV`; `R609` 1 kΩ connects that node to `5V_MON`, with `C618` 1 nF to `AGND`. `R610` connects `3V3_LOGIC` to `3V3_MON` and `R611` connects `IREF_1V65` to `IREF_MON`; both are 1 kΩ and use `C619/C620` 1 nF respectively to `AGND` at the MCU pins.

## MCU, reset, clock, and debug

- `U601` is `STM32G474VET6`. VDD pins 24, 49, 64, 75, and 100 connect to `3V3_LOGIC`; VSS pins 23, 48, 63, 74, and 99 connect to `DGND`. `C604–C608` provide one dedicated 0.1 µF 0402 capacitor per VDD pin and `C614` is the local 4.7 µF logic bulk capacitor.
- VDDA pin 37 and VREF+ pin 36 connect to `3V3_ANALOG` through the analog island; VSSA pin 35 connects to `AGND`. `C609/C615` are the VDDA 0.1 µF/1 µF pair and `C610/C616` are the VREF+ 0.1 µF/1 µF pair. VBAT pin 6 is tied to `3V3_LOGIC` and bypassed by `C611` 0.1 µF.
- PF0/PF1 use an 8 MHz `NX3225GD-8MHZ-STD-CRA-3` crystal, two 12 pF C0G capacitors, and a DNP 1 MΩ parallel resistor. Firmware may fall back to internal clocks for first bring-up but populated hardware is defined.
- NRST has 10 kΩ to 3.3 V and 100 nF to ground. PB8/BOOT0 has 100 kΩ to ground and a test pad. SWDIO PA13, SWCLK PA14, NRST, 3.3 V, and ground use a Tag-Connect `TC2030-IDC-NL` footprint/header pattern.
- PD5/PD6 are USART2 TX/RX on the debug header. PB3 is reserved for SWO. All other unused GPIOs remain explicit `NC_SPARE` nets/pins and firmware configures them analog/no-pull.
- `R606` 1 kΩ connects `3V3_LOGIC` to `STATUS_LED_ANODE`; `D602` `LTST-C190KRKT` connects anode pin 2 there and cathode pin 1 to PE6/`STATUS_LED`. PE6 sinks current for active-low status and remains high-impedance through reset. PC13/physical pin 7 is an unused `NC_SPARE_007`, not an undefined status input.

## PWM, ADC, DShot, and protection assignments

| Function | MCU pin | Peripheral |
| --- | --- | --- |
| `PWM_U` | PB12 / physical 51 | HRTIM1_CHC1 |
| `PWM_V` | PB14 / physical 53 | HRTIM1_CHD1 |
| `PWM_W` | PC8 / physical 67 | HRTIM1_CHE1 |
| `OC_FAULT` | PC7 / physical 66 | HRTIM1_FLT5 |
| `ISENSE_U` | PA0 / physical 20 | ADC12_IN1 |
| `ISENSE_V` | PA1 / physical 21 | ADC12_IN2 |
| `ISENSE_W` | PA2 / physical 22 | ADC1_IN3 |
| `VBUS_SENSE` | PA3 / physical 25 | ADC1_IN4 |
| `TEMP_U/V/W` | PC0/PC1/PC2 / physical 15/16/17 | ADC12_IN6/7/8 |
| `5V_MON` | PC3 / physical 18 | ADC12_IN9 |
| `3V3_MON` | PC4 / physical 30 | ADC2_IN5 |
| `IREF_MON` | PC5 / physical 31 | ADC2_IN11 |
| `DRV_EN_U/V/W` | PE2/PE3/PE4 / physical 1/2/3 | GPIO outputs, passive pulldown |
| `FAULT_INJECT` | PE5 / physical 4 | GPIO output, test only |
| `DSHOT_CAPTURE` | PD12 / physical 59 | TIM4_CH1 |
| `SWDIO`, `SWCLK` | PA13/PA14 / physical 76/77 | SWD |

`DSHOT_IN` at `J602` passes through `R604` 100 Ω to a node clamped by `D601` `PESD3V3U1UL` to ground, with `R605` 100 kΩ pulldown, then into `U602` `SN74LVC1G17DBVR`. Its output is `DSHOT_CAPTURE` to PD12. `C617` is its 0.1 µF bypass. This is unidirectional Rev A DShot; bidirectional telemetry is not populated.

## VBUS and temperature channels

- The VBUS high leg is three 130 kΩ, 0.1%, 1206 resistors in series for voltage sharing. The low leg is 33.2 kΩ, 0.1%. The divider node has 1 nF/100 V to `AGND`, then 10 kΩ to `VBUS_SENSE`.
- `BAT54S` clamps the protected ADC node to `3V3_ANALOG` and `AGND`. A 60 V injected source produces less than 0.15 mA through the 390 kΩ high leg before divider effects, far below the 1 mA acceptance limit.
- `TEMP_U/V/W` each use `NCU18XH103FBSRB` from node to `AGND`, 10.0 kΩ 0.1% from `3V3_ANALOG` to node, 1 kΩ to the ADC pin, and 1 nF to ground at the ADC pin. Firmware diagnoses open and short sensors.
- Three optional phase-voltage dividers are fully specified but DNP on Rev A. `R720–R728` provide three series 130 kΩ high-side resistors per phase, `R729–R731` are the 33.2 kΩ low legs, and `R732–R734` are the 10 kΩ ADC-isolation resistors. `C720–C722` are 1 nF filters and `D720–D722` are BAT54S clamps. U/V/W land on PB0, PB1, and PB2 for observer diagnostics.

## Test access and mechanical connections

Battery and motor connections are fabricated copper pads, not catalog connectors. The controlled footprint drawings define pad size, solder-mask opening, strain-relief holes, and copper keepouts. `H1–H4` are 3.2 mm NPTH mounting holes. All `TP*` references use a controlled 1.0 mm bare probe-pad footprint and are for measurement only, never current injection.

| Test-point references | Assigned nets |
| --- | --- |
| `TP101/TP102` | `VBAT` / `PGND` differential bus pair |
| `TP201–TP206` | U: `PWM_U`, `DRV_EN_U`, `GATE_HO_U`, `GATE_LO_U`, `HB_U`, `PH_U` |
| `TP211–TP216` | V: `PWM_V`, `DRV_EN_V`, `GATE_HO_V`, `GATE_LO_V`, `HB_V`, `PH_V` |
| `TP221–TP226` | W: `PWM_W`, `DRV_EN_W`, `GATE_HO_W`, `GATE_LO_W`, `HB_W`, `PH_W` |
| `TP301–TP303` | `ISENSE_U/V/W` |
| `TP401` | `OC_FAULT` |
| `TP501–TP505` | `5V_DRV`, `3V3_LOGIC`, `3V3_ANALOG`, `IREF_1V65`, `BUCK_EN` |
| `TP601–TP604` | `NRST`, `BOOT0`, `UART_TX`, `UART_RX` |

Never attach a ground-referenced oscilloscope probe to `VBAT`, `PH_*`, `GATE_HO_*`, or `HB_*`; use appropriately rated differential or isolated probing.

## Hardware-only validation remaining

Simulation does not determine EMI, final commutation-loop inductance, junction temperature, copper/via temperature rise, capacitor ripple temperature, probe-induced gate ringing, motor desynchronization, or propeller safety. Those items remain pending in the master matrix even after every QSPICE test passes.
