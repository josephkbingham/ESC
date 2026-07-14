# Overcurrent report

- Status: **BLOCKED**
- Objective: Window thresholds, noise immunity, delay, and fault assertion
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

## TB-301 — BLOCKED

- Requirements: ESC-REQ-034, ESC-REQ-035, ESC-REQ-036, ESC-REQ-037
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-301-overcurrent-window.cir`](../sim/testbenches/TB-301-overcurrent-window.cir)
- Deck SHA-256: `f37b9a89b64118a4d9bdf7ccddd658ea06b283120d673c53bd2e6a93cb275bb4`
- Sweep matrix: single nominal run

### Setup

- TB-301 - TLV3201 vendor-model channels implementing one TLV3202 window
- Requirements: ESC-REQ-034, ESC-REQ-035, ESC-REQ-036, ESC-REQ-037
- 0 A to +110 A in 110 us, then to -110 A over 220 us.
- Behavioral OR represents the LVC32 tree; 3 ns RC approximates gate delay/loading.
- Model directive: `.lib ../models/vendor/tlv3201.lib`
- Analysis directive: `.tran 0 350u 0 10n`
- Saved traces: `.save V(raw) V(sig) V(oc_hi) V(oc_lo) V(oc_fault)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VTRIP_HI` | 2.5…2.6 V | 2.59109 |
| `VTRIP_LO` | 0.7…0.8 V | 0.707069 |
| `OC_AT_60` | 0…0.4 V | 0 |

### Measurement expressions

- `.meas tran VTRIP_HI FIND V(sig) WHEN V(oc_fault)=1.65 RISE=1`
- `.meas tran TTRIP_HI FIND time WHEN V(oc_fault)=1.65 RISE=1`
- `.meas tran VTRIP_LO FIND V(sig) WHEN V(oc_fault)=1.65 RISE=2`
- `.meas tran TTRIP_LO FIND time WHEN V(oc_fault)=1.65 RISE=2`
- `.meas tran OC_AT_60 FIND V(oc_fault) WHEN V(sig)=2.25 RISE=1`

### Plot

![TB-301 traces](../sim/plots/TB-301.png)

### Anomalies

- Nominal ramp behavior passes, but resistor/comparator tolerance and temperature variants have not all been evaluated as separate QPOST result sets.
