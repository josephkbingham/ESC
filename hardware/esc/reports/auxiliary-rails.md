# Auxiliary Rails report

- Status: **BLOCKED**
- Objective: 5 V, 3.3 V, analog rail, and 1.65 V reference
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

## TB-101 — BLOCKED

- Requirements: ESC-REQ-020, ESC-REQ-025, ESC-REQ-026
- Simulator/build: `not available`
- Deck: [`TB-101-lmr51610-startup.cir`](../sim/testbenches/TB-101-lmr51610-startup.cir)
- Deck SHA-256: `128870c423bcdfe4cf346b530bbcf49082f576212416fddc0d4cc90420a8f356`
- Sweep matrix: single nominal run

### Setup

- TB-101 - LMR51610 vendor-model startup and steady-state sanity
- Requirements: ESC-REQ-020, ESC-REQ-025
- Model directive: `.lib ../models/vendor/LMR51610_trans.lib`
- Analysis directive: `.tran 0 5m 0 100n`
- Saved traces: `.save V(vin) V(en) V(vout) V(sw) V(fb) I(L1)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `V5_MAX` | 0…5.5 V | missing |
| `V5_FINAL` | 4.75…5.25 V | missing |
| `V5_RIPPLE` | 0…0.1 Vpp | missing |
| `IL_MAX` | 0…1.2 A | missing |

### Measurement expressions

- `.meas tran V5_MAX MAX V(vout) FROM 0 TO 5m`
- `.meas tran V5_FINAL AVG V(vout) FROM 4.5m TO 5m`
- `.meas tran V5_RIPPLE PP V(vout) FROM 4.5m TO 5m`
- `.meas tran IL_MAX MAX I(L1) FROM 0 TO 5m`

### Plot

No waveform plot was produced.

### Anomalies

- QSPICE failed or produced no trusted raw file (exit 255). Fatal error: Unknown device type: 1

## TB-102 — BLOCKED

- Requirements: ESC-REQ-021, ESC-REQ-022, ESC-REQ-023, ESC-REQ-025, ESC-REQ-028
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-102-rails-reference.cir`](../sim/testbenches/TB-102-rails-reference.cir)
- Deck SHA-256: `05e8d5191772363214f76877ee49decbebd40eb0f99d0bf046d53ad6ef33dace`
- Sweep matrix: single nominal run

### Setup

- TB-102 - downstream LDO/analog/reference startup and load step
- Behavioral TPS7A20 macro is bounded by datasheet accuracy/dropout for topology verification.
- Requirements: ESC-REQ-021, ESC-REQ-022, ESC-REQ-023, ESC-REQ-025
- LDO: 3.3 V nominal, 200 us dominant startup; 0.25% static low corner.
- Analysis directive: `.tran 0 5m 0 100n`
- Saved traces: `.save V(five) V(3v3_logic) V(3v3_analog) V(iref)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `V33_MAX` | 0…3.5 V | 3.28423 |
| `V33_MIN_LOAD` | 3.2…3.4 V | 3.25551 |
| `V33_FINAL` | 3.2…3.4 V | 3.28423 |
| `VAN_DIFF` | 0…0.03 V | 0.00160712 |
| `VREF_MIN` | 1.625…1.675 V | 1.61505 |
| `VREF_MAX` | 1.625…1.675 V | 1.62585 |
| `VREF_FINAL` | 1.625…1.675 V | 1.64011 |

### Measurement expressions

- `.meas tran V33_MAX MAX V(3v3_logic) FROM 0 TO 5m`
- `.meas tran V33_MIN_LOAD MIN V(3v3_logic) FROM 2m TO 3m`
- `.meas tran V33_FINAL AVG V(3v3_logic) FROM 4.5m TO 5m`
- `.meas tran VAN_DIFF MAX V(3v3_logic)-V(3v3_analog) FROM 2m TO 3m`
- `.meas tran VREF_MIN MIN V(iref) FROM 2.5m TO 3m`
- `.meas tran VREF_MAX MAX V(iref) FROM 2.5m TO 3m`
- `.meas tran VREF_FINAL AVG V(iref) FROM 4.5m TO 5m`

### Plot

![TB-102 traces](../sim/plots/TB-102.png)

### Anomalies

- `VREF_MIN`=1.61505 outside [1.625, 1.675] V.
- Topology test uses a bounded behavioral TPS7A20/OPA320 representation; vendor-model and bench rail sign-off remain required.
