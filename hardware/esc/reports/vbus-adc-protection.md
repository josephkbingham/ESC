# Vbus Adc Protection report

- Status: **PASS**
- Objective: VBUS transfer, clamp current, ADC stress, and recovery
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

## TB-401 — PASS

- Requirements: ESC-REQ-040, ESC-REQ-041
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-401-vbus-protection.cir`](../sim/testbenches/TB-401-vbus-protection.cir)
- Deck SHA-256: `fc92bc4fd22dd74746befe0eb1b156aa0e61f576f323a2c1bbddce19bbddcc76`
- Sweep matrix: single nominal run

### Setup

- TB-401 - VBUS divider, clamp current, ADC voltage, and recovery
- Requirements: ESC-REQ-040, ESC-REQ-041
- Analysis directive: `.tran 0 4m 0 50n`
- Saved traces: `.save V(vbus) V(div) V(adc) I(Dhi) I(Dlo)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `ADC_40` | 3.1…3.17 V | 3.13779 |
| `ADC_MAX` | 0…3.6 V | 3.37602 |
| `CLAMP_MAX` | 0…0.001 A | 3.07863e-05 |
| `ADC_RECOVER` | 1.95…2.01 V | 1.97694 |

### Measurement expressions

- `.meas tran ADC_40 AVG V(adc) FROM 0.8m TO 1m`
- `.meas tran ADC_MAX MAX V(adc) FROM 1m TO 2.1m`
- `.meas tran CLAMP_MAX MAX I(Dhi) FROM 1m TO 2.1m`
- `.meas tran ADC_RECOVER AVG V(adc) FROM 3.5m TO 4m`

### Plot

![TB-401 traces](../sim/plots/TB-401.png)

### Anomalies

- None recorded.
