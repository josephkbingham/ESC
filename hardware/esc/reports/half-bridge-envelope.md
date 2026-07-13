# Half Bridge Envelope report

- Status: **BLOCKED**
- Objective: Driver mode, dead time, bootstrap, duty, and disable behavior
- Circuit revision: `ESC-REV-A-2026-07-12`
- Generated: `2026-07-13T06:25:35+00:00`
- Acceptance rule: every declared corner and every predeclared measurement must pass; model/convergence problems are `BLOCKED`.

## Model provenance

- `LMG1210`: `LMG1210_TRANS.lib` SHA-256 `f4442e8fb5745e5470c397a6dd2185424f466f186fa2341f824052b3fbc27087`
- `INA241A2`: `INA241A2.lib` SHA-256 `247208a3a5e2c653897bd75b2305ee1ea2e9a4a4eb163be53e1a78dc1c69e314`
- `LMR51610`: `LMR51610_trans.lib` SHA-256 `44ef153c5652b82faf5ecc529399025c33253ffee36c5a51f869b6cc6cc96db5`
- `TLV3201 model used for each TLV3202 channel`: `tlv3201.lib` SHA-256 `5d65bdba03bae84be5207cb9151597e1815f96174cebcb5915d982596186f3b9`
- `EPC2302 official EPC GaN aggregate library`: `EPCGaNLibrary.lib` SHA-256 `36f8cafc0b80db8c7bfbffd21a15890306891319c37938aa276aa738fa521ef8`
- `EPC2302`: `EPC2302_V2_PSPICE.net` SHA-256 `MISSING`
- `EPC2302 non-authoritative diagnostic fallback`: `EPC2302_FALLBACK.lib` SHA-256 `8c921442e7b94b54fe3317818af038f14d5641f6ab077dc628f8508c29661b86`

## TB-601 — PASS

- Requirements: ESC-REQ-013, ESC-REQ-014, ESC-REQ-016, ESC-REQ-017
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-601-lmg1210-pwm-mode.cir`](../sim/testbenches/TB-601-lmg1210-pwm-mode.cir)
- Deck SHA-256: `858b58f90ecb440fe7660f1c2f6d56bc46f5828ce4d441be33b7e66747f8a83c`
- Sweep matrix: single nominal run

### Setup

- TB-601A - LMG1210 PWM mode, nominal 7.9 ns dead-time setting
- Requirements: ESC-REQ-013, ESC-REQ-014, ESC-REQ-016, ESC-REQ-017
- Model directive: `.lib ../models/vendor/LMG1210_TRANS.lib`
- Analysis directive: `.tran 0 30u 0 200p`
- Saved traces: `.save V(pwm) V(ho) V(lo) V(hb) V(overlap)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `OVERLAP_MAX` | 0…0.01 logic | 0 |
| `HO_MAX` | 4…5.25 V | 4.65063 |
| `HO_MIN` | -0.5…0.5 V | -0.0083101 |
| `LO_MAX` | 4…5.25 V | 5.02111 |
| `LO_MIN` | -0.5…0.5 V | -0.00780298 |
| `BOOT_MIN` | 3.8…5.25 V | 4.59208 |
| `DT_LH` | 2.5e-09…1.2e-08 s | 7.9565e-09 |
| `DT_HL` | 2.5e-09…1.2e-08 s | 6.93279e-09 |

### Measurement expressions

- `.meas tran OVERLAP_MAX MAX V(overlap) FROM 3u TO 30u`
- `.meas tran HO_MAX MAX V(ho) FROM 3u TO 30u`
- `.meas tran HO_MIN MIN V(ho) FROM 3u TO 30u`
- `.meas tran LO_MAX MAX V(lo) FROM 3u TO 30u`
- `.meas tran LO_MIN MIN V(lo) FROM 3u TO 30u`
- `.meas tran BOOT_MIN MIN V(hb) FROM 3u TO 30u`
- `.meas tran DT_LH TRIG V(lo)=2.5 FALL=1 TARG V(ho)=2.5 RISE=1`
- `.meas tran DT_HL TRIG V(ho)=2.5 FALL=1 TARG V(lo)=2.5 RISE=2`

### Plot

![TB-601 traces](../sim/plots/TB-601.png)

### Anomalies

- None recorded.

## TB-602 — BLOCKED

- Requirements: ESC-REQ-013, ESC-REQ-014, ESC-REQ-017
- Simulator/build: `not available`
- Deck: [`TB-602-lmg1210-independent-mode.cir`](../sim/testbenches/TB-602-lmg1210-independent-mode.cir)
- Deck SHA-256: `not run`
- Sweep matrix: single nominal run

### Setup

- TB-602B - LMG1210 independent-input alternative with MCU-generated 8 ns dead time
- Requirements: ESC-REQ-013, ESC-REQ-014, ESC-REQ-017
- Explicit one-cycle complementary inputs with 8 ns command dead time.
- Model directive: `.lib ../models/vendor/LMG1210_TRANS.lib`
- Analysis directive: `.tran 0 30u 0 200p`
- Saved traces: `.save V(hi) V(li) V(ho) V(lo) V(hb) V(overlap)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `OVERLAP_MAX` | 0…0.01 logic | missing |
| `DT_LH` | 2.5e-09…1.5e-08 s | missing |
| `DT_HL` | 2.5e-09…1.5e-08 s | missing |

### Measurement expressions

- `.meas tran OVERLAP_MAX MAX V(overlap) FROM 3u TO 30u`
- `.meas tran HO_MAX MAX V(ho) FROM 3u TO 30u`
- `.meas tran LO_MAX MAX V(lo) FROM 3u TO 30u`
- `.meas tran BOOT_MIN MIN V(hb) FROM 3u TO 30u`
- `.meas tran DT_LH TRIG V(lo)=2.5 FALL=1 TARG V(ho)=2.5 RISE=1`
- `.meas tran DT_HL TRIG V(ho)=2.5 FALL=1 TARG V(lo)=2.5 RISE=2`

### Plot

No waveform plot was produced.

### Anomalies

- Timeout: Command '['/mnt/c/Program Files/QSPICE/QPOST.exe', 'TB-602-lmg1210-independent-mode.cir']' timed out after 60 seconds
