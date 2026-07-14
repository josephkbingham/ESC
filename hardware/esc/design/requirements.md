# Rev A ESC numbered requirements

Status vocabulary: `DEFINED` means the design value is frozen for Rev A; `BENCH` means acceptance requires hardware; `BLOCKED` means a missing trusted model prevents simulation sign-off. Absolute-maximum ratings are never normal pass limits.

## Electrical input and ratings

| ID | Requirement | Acceptance |
| --- | --- | --- |
| ESC-REQ-001 | The normal source is a 6S LiPo: 18.0–25.2 V at the PCB. | Functional over the range; no component recommended rating exceeded. |
| ESC-REQ-002 | The auxiliary supply shall tolerate 30.0 V continuous at `VBAT`; the power stage shall remain disabled above 30.0 V. | QSPICE and firmware test. |
| ESC-REQ-003 | `SM8S30A` shall clamp positive input transients; it is not a normal regulator and its approximate 48.4 V clamp is not applied continuously. | Stress simulation plus bench surge test. |
| ESC-REQ-004 | Reverse battery protection is not onboard. A keyed, polarity-verified external QS8 anti-spark connection and an external fuse are mandatory. | Inspection; this is a documented residual hazard. |
| ESC-REQ-005 | Hot-plug/precharge is external. The PCB shall include a 10 kΩ bleed path that discharges 940 µF from 25.2 V below 5 V within 16 s nominal. | Calculation and bench measurement. |
| ESC-REQ-006 | Normal high-current validation is 60 A RMS phase-current class for 10 s with documented forced airflow. | BENCH only; simulation cannot grant a current rating. |
| ESC-REQ-007 | 80 A is a later burst candidate; ±90 A is the hardware trip target; 100 A is sensing headroom only. | Reports preserve these distinctions. |
| ESC-REQ-008 | The external battery harness shall include the QS8 anti-spark/precharge function and a pack-side fuse/current-limited source appropriate to each test stage; neither function is present on the PCB. | Harness inspection before every energized test. |
| ESC-REQ-009 | Battery and phase current are not interchangeable rating terms; every report shall state whether a value is phase peak, phase RMS, DC input, or protection threshold. | Report review. |

## Power stage and PWM

| ID | Requirement | Acceptance |
| --- | --- | --- |
| ESC-REQ-010 | The inverter shall use three `EPC2302` half bridges and three `LMG1210RVRT` drivers. | BOM/netlist audit. |
| ESC-REQ-011 | `EPC2302` simulated `VDS` shall remain below 80 V at every declared corner, leaving margin to its 100 V continuous rating. | GaN double-pulse and envelope tests. |
| ESC-REQ-012 | Gate-source voltage shall remain 0–5.25 V in normal operation, have no sustained excursion below −0.5 V, and show no false turn-on above 1.0 V while commanded off. | Double-pulse waveform measurements. |
| ESC-REQ-013 | The release configuration shall use LMG1210 PWM mode, independent phase enable, and nominal 7.9 ns driver dead time set by 88.7 kΩ on both `DHL` and `DLH`, if every A/B corner passes. | A/B timing test; otherwise change to IIM is a controlled design revision. |
| ESC-REQ-014 | No high/low gate overlap is permitted. Effective dead time shall remain at least 2.5 ns and no more than 12 ns over declared corners. | Timing measurements at HO/LO and VGS. |
| ESC-REQ-015 | PWM shall be center-aligned, nominally 48 kHz, with the actual register-derived frequency documented. | Firmware timer test. |
| ESC-REQ-016 | Commanded duty is limited to 2–98%. Bootstrap voltage `HB-HS` shall remain above 3.8 V and below 5.25 V across that range. | Envelope simulation and bench scope. |
| ESC-REQ-017 | Driver enable shall be low by passive bias during reset, brownout, unpowered MCU, or disconnected control. | DC/startup test and inspection. |
| ESC-REQ-018 | Disable or hardware fault shall command both gates low without an intermediate overlap; hardware break assertion to inactive gates shall be ≤250 ns at the MCU timer outputs. | Protection transient simulation and bench timing. |
| ESC-REQ-019 | Per-leg local DC link is 2×4.7 µF/100 V plus 0.1 µF/100 V; bulk is 2×470 µF/50 V. | BOM/layout inspection and ripple bench test. |

## Rails and reference

| ID | Requirement | Acceptance |
| --- | --- | --- |
| ESC-REQ-020 | `5V_DRV` steady state is 4.75–5.25 V from 18–30 V and 20–500 mA; startup shall not exceed 5.50 V. | Auxiliary-rail test. |
| ESC-REQ-021 | `3V3_LOGIC` steady state is 3.20–3.40 V from 10–250 mA; startup shall not exceed 3.50 V. | Auxiliary-rail test. |
| ESC-REQ-022 | `3V3_ANALOG` is ferrite-isolated from logic and shall remain within 30 mV DC of `3V3_LOGIC` at ≤100 mA. | DC/load test. |
| ESC-REQ-023 | `IREF_1V65` shall be 1.650 V nominal, 1.625–1.675 V over line/load/tolerance, and recover within ±5 mV before the ADC sample instant. | Reference test. |
| ESC-REQ-024 | Every IC supply pin has local decoupling, and each MCU VDD/VDDA pair is represented in the connectivity source. | Pin and BOM audit. |
| ESC-REQ-025 | No simulated pin may exceed its datasheet recommended operating range. | Automated stress assertions. |
| ESC-REQ-026 | `5V_DRV` startup and shutdown shall not enable a driver outside its recommended supply range; passive `DRV_EN_*` pulldowns must dominate while the MCU is unpowered or resetting. | Startup/shutdown simulation and bench test. |
| ESC-REQ-027 | No auxiliary rail or signal path may back-power an unpowered MCU or driver above 0.3 V without a documented current-limited injection path. | Power-sequence simulation and bench current measurement. |
| ESC-REQ-028 | `IREF_1V65` load qualification is 0.1–1.0 mA at the distribution node, including the three INA241 reference inputs and ADC-monitor transients. | Reference line/load-step test. |
| ESC-REQ-029 | `AGND` shall join `PGND` only at `NT1` beside the MCU analog decoupling return; no other copper or component may create a second DC connection. | Netlist and PCB connectivity audit. |

## Current sensing and overcurrent

| ID | Requirement | Acceptance |
| --- | --- | --- |
| ESC-REQ-030 | Each phase uses a 0.5 mΩ, 1%, 9 W `WSLP3921L5000FEA` shunt and an `INA241A2IDGKR` at 20 V/V. | BOM/netlist audit. |
| ESC-REQ-031 | Nominal transfer is 10 mV/A about `IREF_1V65`; ±100 A shall remain within 0.55–2.75 V at the MCU pin including the declared error budget. | DC/tolerance sweep. |
| ESC-REQ-032 | Total calibrated gain error shall be ≤2.0% from −60 to +60 A over −20 to 100 °C board temperature; uncalibrated data is reported separately. | Model and bench calibration test. |
| ESC-REQ-033 | After a PWM common-mode edge, the ADC signal shall enter ±10 mV of its settled value within 1.5 µs and remain there for a ≥500 ns sample aperture. | PWM rejection transient; 1.5 µs was frozen after the vendor model required about 1.16 µs. |
| ESC-REQ-034 | The external window trip thresholds are +90 A and −90 A nominal; worst-case trip bands shall be +85…+95 A and −95…−85 A. | Tolerance/temperature sweep. |
| ESC-REQ-035 | A 60 A operating signal plus the declared switching-noise injection shall not assert `OC_FAULT`. | Noise-immunity test. |
| ESC-REQ-036 | From comparator threshold crossing to `OC_FAULT` valid high shall be ≤100 ns; from crossing to timer output disabled shall be ≤250 ns. | Transient test. |
| ESC-REQ-037 | Comparator hysteresis is 10–25 mV referred to `ISENSE_*`, and input filtering shall not move the trip beyond ESC-REQ-034. | DC ramp/noise test. |
| ESC-REQ-038 | `OC_FAULT` is active high and latched by HRTIM fault logic during validation; clearing requires recorded cause, zero command, and explicit action. | Firmware and fault-injection test. |
| ESC-REQ-039 | `FAULT_INJECT` shall assert the same final OR-tree and HRTIM break path as a comparator fault without driving any push-pull comparator output. | Powered-low-voltage fault-injection test. |

## ADC, temperature, and interfaces

| ID | Requirement | Acceptance |
| --- | --- | --- |
| ESC-REQ-040 | `VBUS_SENSE` nominal transfer is 33.2 kΩ/(390 kΩ+33.2 kΩ); 0–40 V shall map to 0–3.14 V. | DC sweep. |
| ESC-REQ-041 | External Schottky clamps and 10 kΩ ADC isolation shall keep the MCU pin within −0.3…3.6 V and clamp current below 1 mA for a 60 V, 1 ms injected transient. | Protection transient test. |
| ESC-REQ-042 | Firmware undervoltage warning is 19.2 V; controlled shutdown is 18.0 V after 100 ms below threshold. | Firmware injection test. |
| ESC-REQ-043 | Firmware overvoltage fault is 30.0 V with ≤100 µs response after filtered ADC detection. | Firmware injection test. |
| ESC-REQ-044 | Three `NCU18XH103FBSRB` NTC channels shall be placed at the U/V/W FET-shunt regions with 10 kΩ 0.1% pullups and 1 nF ADC filters. | BOM/layout inspection. |
| ESC-REQ-045 | Board-temperature foldback starts at 90 °C; latched shutdown occurs at 110 °C; sensor open/short is a fault. | Temperature simulation and chamber/hotplate bench test. |
| ESC-REQ-046 | DShot input uses 100 Ω series resistance, a `PESD3V3U1UL` clamp, 100 kΩ pulldown, and `SN74LVC1G17DBVR` Schmitt buffer. | Pin/BOM audit and signal test. |
| ESC-REQ-047 | DShot300 is required first; DShot600 is permitted only after capture/DMA margin passes. A 100 ms valid-frame timeout removes torque. | Firmware test. |
| ESC-REQ-048 | SWD, NRST, BOOT0, 3.3 V, GND, UART TX/RX, `OC_FAULT`, `FAULT_INJECT`, all rail monitors, all ADC channels, and each phase have accessible test points. | Schematic/layout inspection. |
| ESC-REQ-049 | Switching-node, bootstrap, and high-side gate measurements shall use rated differential/isolated probes on paired bare pads; no ground-referenced probe connection is permitted on `VBAT`, `PH_*`, `HB_*`, or `GATE_HO_*`. | Test-plan and bench-setup inspection. |

## MCU, safe state, mechanical, and release

| ID | Requirement | Acceptance |
| --- | --- | --- |
| ESC-REQ-050 | The controller is `STM32G474VET6` in LQFP-100; all 100 pins shall be present in `pinouts.csv`. | Automated pin-count assertion. |
| ESC-REQ-051 | PWM mapping is PB12/HRTIM1_CHC1, PB14/HRTIM1_CHD1, PC8/HRTIM1_CHE1; `OC_FAULT` is PC7/HRTIM1_FLT5. | Alternate-function audit and firmware test. |
| ESC-REQ-052 | Phase-current ADCs are PA0/ADC12_IN1, PA1/ADC12_IN2, and PA2/ADC1_IN3; VBUS is PA3/ADC1_IN4. | Pin audit. |
| ESC-REQ-053 | Driver enables are PE2/PE3/PE4 with 10 kΩ pulldowns; DShot capture is PD12/TIM4_CH1; SWD is PA13/PA14. | Pin audit. |
| ESC-REQ-054 | BOOT0 (PB8) is held low by 100 kΩ; NRST has 10 kΩ pullup and 100 nF to ground; an 8 MHz crystal is fitted. | Schematic and startup test. |
| ESC-REQ-055 | Unused MCU pins are explicitly `NC_SPARE`, configured analog/no-pull after reset, and never omitted from the pin table. | Pin audit and firmware review. |
| ESC-REQ-056 | PCB outline is 70×55 mm, 1.6 mm six-layer high-Tg FR-4, 2 oz outer/1 oz inner, with four 3.2 mm NPTH M3 holes at 5 mm insets. | KiCad board/mechanical audit (later stage). |
| ESC-REQ-057 | Battery is an 8 AWG soldered pigtail; motor phases are direct-solder pads. No plug connector is assumed on the PCB. | BOM and mechanical inspection. |
| ESC-REQ-058 | SKiDL 2.2.3 is the connectivity source; release target is KiCad 9.0.6. | Reproducible environment check. |
| ESC-REQ-059 | SKiDL ERC and KiCad CLI ERC shall have zero errors and zero unexplained warnings before PCB placement. | Generated reports. |
| ESC-REQ-060 | A required model failure or convergence failure is `BLOCKED`, never `PASS`; every required corner must pass. | Report checker. |
| ESC-REQ-061 | Hardware-only layout parasitics, EMI, thermals, gate probing, real double pulse, and loaded motor behavior remain pending bench validation after simulation. | Master matrix explicitly lists pending tests. |

## Inputs required before firmware tuning, not schematic TBDs

The exact motor pole pairs, phase resistance, `Ld/Lq`, flux linkage, startup alignment current/ramp, observer gains, and propeller load are measured firmware inputs. Their absence does not change Rev A connectivity and therefore does not block the schematic package, but it does block loaded FOC and propeller testing.
