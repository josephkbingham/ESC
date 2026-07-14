# Reference Sensing report

- Status: **BLOCKED**
- Objective: INA241 gain/range and PWM common-mode recovery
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

## TB-201 — BLOCKED

- Requirements: ESC-REQ-030, ESC-REQ-031, ESC-REQ-032
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-201-ina241a2-dc.cir`](../sim/testbenches/TB-201-ina241a2-dc.cir)
- Deck SHA-256: `c4139a2b48001746023325a5467f681a50d828b4b6d287a29bbc73f6e59c662f`
- Sweep matrix: `.step param CURRENT list -100 -60 0 60 100`

### Setup

- TB-201 - INA241A2 vendor-model DC gain, range, and clipping sanity
- Requirements: ESC-REQ-030, ESC-REQ-031, ESC-REQ-032
- Model directive: `.lib ../models/vendor/INA241A2.lib`
- Analysis directive: `.op`
- Saved traces: `.save V(isense) V(out) V(inpa) V(inna)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VERROR` | -0.02…0.02 V | -0.00313855 |

### Measurement expressions

- `.meas op VOUT FIND V(isense)`
- `.meas op VERROR FIND V(isense)-(1.65+CURRENT*RSH*20)`

### Plot

![TB-201 traces](../sim/plots/TB-201.png)

### Anomalies

- The deck contains the declared current sweep, but this QPOST build reports only the final .step measurement. Per-corner automated acceptance is not yet demonstrated.

## TB-202 — PASS

- Requirements: ESC-REQ-033, ESC-REQ-035
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-202-ina241a2-pwm-recovery.cir`](../sim/testbenches/TB-202-ina241a2-pwm-recovery.cir)
- Deck SHA-256: `42f61f322e6eb8fb72fc30616075b5e0ea0878b060f6bcaf383127bcddc0dcda`
- Sweep matrix: single nominal run

### Setup

- TB-202 - INA241A2 vendor-model PWM common-mode transient recovery
- Requirements: ESC-REQ-033, ESC-REQ-035
- Model directive: `.lib ../models/vendor/INA241A2.lib`
- Analysis directive: `.tran 0 30u 0 1n`
- Saved traces: `.save V(cm) V(isense) V(out)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VREC_MIN` | 2.24…2.26 V | 2.2479 |
| `VREC_MAX` | 2.24…2.26 V | 2.25285 |
| `VREC_FINAL` | 2.24…2.26 V | 2.24936 |
| `VEDGE_MAX` | 0…3.25 V | 2.50537 |
| `VEDGE_MIN` | 0.05…3.3 V | 2.1797 |

### Measurement expressions

- `.meas tran VREC_MIN MIN V(isense) FROM 3.5u TO 12u`
- `.meas tran VREC_MAX MAX V(isense) FROM 3.5u TO 12u`
- `.meas tran VREC_FINAL AVG V(isense) FROM 9u TO 12u`
- `.meas tran VEDGE_MAX MAX V(isense) FROM 2u TO 3u`
- `.meas tran VEDGE_MIN MIN V(isense) FROM 2u TO 3u`

### Plot

![TB-202 traces](../sim/plots/TB-202.png)

### Anomalies

- None recorded.
