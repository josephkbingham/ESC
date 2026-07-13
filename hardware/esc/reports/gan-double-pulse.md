# Gan Double Pulse report

- Status: **FAIL**
- Objective: GaN voltage/gate stress and parasitic sweeps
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

## TB-701 — FAIL

- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-014, ESC-REQ-061
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-701-gan-double-pulse-official.cir`](../sim/testbenches/TB-701-gan-double-pulse-official.cir)
- Deck SHA-256: `57b5a9b1cd9cb292107f061c7b54155f3feff3135accee9fdf50922d384d4fbb`
- Sweep matrix: single nominal run

### Setup

- TB-701 - official aggregate-library EPC2302 double-pulse diagnostic
- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-014, ESC-REQ-061
- This nominal point can FAIL the present circuit; V2 equivalence and declared parasitic/temperature sweeps remain separate blockers.
- Model directive: `.lib ../../../../raw/EPCGaNLibrary/EPCGaNLibrary.lib`
- Analysis directive: `.tran 0 10u 0 50p UIC`
- Saved traces: `.save V(vbat) V(phase) V(gh) V(gl) I(Lload)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VDS_LS_MAX` | 0…80 V | 145.47 |
| `VGS_H_MAX` | 0…5.25 V | 5.00189 |
| `VGS_H_MIN` | -0.5…0.5 V | -0.460843 |
| `VGS_L_MAX` | 0…5.25 V | 5.00385 |
| `VGS_L_MIN` | -0.5…0.5 V | -0.248124 |

### Measurement expressions

- `.meas tran VDS_LS_MAX MAX V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MAX MAX V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MIN MIN V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_L_MAX MAX V(gl) FROM 0 TO 10u`
- `.meas tran VGS_L_MIN MIN V(gl) FROM 0 TO 10u`
- `.meas tran ILOAD_MAX MAX I(Lload) FROM 0 TO 10u`

### Plot

![TB-701 traces](../sim/plots/TB-701.png)

### Anomalies

- `VDS_LS_MAX`=145.47 outside [0, 80] V.

## TB-710 — FAIL

- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-710-gan-rg4p7.cir`](../sim/testbenches/TB-710-gan-rg4p7.cir)
- Deck SHA-256: `e265b225f9d4652aca1ea0a1d7bd98c5ec3551c29c966cbe715e1c0547a9b368`
- Sweep matrix: single nominal run

### Setup

- TB-710 - EPC2302 mitigation candidate: 4.7 Ohm external gate resistance at 60 A / 3 nH
- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Model directive: `.lib ../../../../raw/EPCGaNLibrary/EPCGaNLibrary.lib`
- Analysis directive: `.tran 0 10u 0 50p UIC`
- Saved traces: `.save V(vbat) V(phase) V(gh) V(gl) I(Lload)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VDS_LS_MAX` | 0…80 V | 95.6948 |
| `VGS_H_MAX` | 0…5.25 V | 4.99883 |
| `VGS_H_MIN` | -0.5…0.5 V | -0.664032 |
| `VGS_L_MAX` | 0…5.25 V | 5.00148 |
| `VGS_L_MIN` | -0.5…0.5 V | -0.281173 |

### Measurement expressions

- `.meas tran VDS_LS_MAX MAX V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MAX MAX V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MIN MIN V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_L_MAX MAX V(gl) FROM 0 TO 10u`
- `.meas tran VGS_L_MIN MIN V(gl) FROM 0 TO 10u`

### Plot

![TB-710 traces](../sim/plots/TB-710.png)

### Anomalies

- `VDS_LS_MAX`=95.6948 outside [0, 80] V.
- `VGS_H_MIN`=-0.664032 outside [-0.5, 0.5] V.

## TB-711 — FAIL

- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-711-gan-rg10.cir`](../sim/testbenches/TB-711-gan-rg10.cir)
- Deck SHA-256: `5cfa7203e2098f3c4854a70008eaa8217176ba2d2aeb916727429f550829efe8`
- Sweep matrix: single nominal run

### Setup

- TB-711 - EPC2302 mitigation candidate: 10 Ohm external gate resistance at 60 A / 3 nH
- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Model directive: `.lib ../../../../raw/EPCGaNLibrary/EPCGaNLibrary.lib`
- Analysis directive: `.tran 0 10u 0 50p UIC`
- Saved traces: `.save V(vbat) V(phase) V(gh) V(gl) I(Lload)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VDS_LS_MAX` | 0…80 V | 62.4613 |
| `VGS_H_MAX` | 0…5.25 V | 4.98988 |
| `VGS_H_MIN` | -0.5…0.5 V | -0.70878 |
| `VGS_L_MAX` | 0…5.25 V | 4.99491 |
| `VGS_L_MIN` | -0.5…0.5 V | -0.0853671 |

### Measurement expressions

- `.meas tran VDS_LS_MAX MAX V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MAX MAX V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MIN MIN V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_L_MAX MAX V(gl) FROM 0 TO 10u`
- `.meas tran VGS_L_MIN MIN V(gl) FROM 0 TO 10u`

### Plot

![TB-711 traces](../sim/plots/TB-711.png)

### Anomalies

- `VGS_H_MIN`=-0.70878 outside [-0.5, 0.5] V.

## TB-712 — FAIL

- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-712-gan-rg10-snubber.cir`](../sim/testbenches/TB-712-gan-rg10-snubber.cir)
- Deck SHA-256: `58acb905209f78cf99bb70c3951f8a948b6f9375ce6ea48ccd6ee3375faefa92`
- Sweep matrix: single nominal run

### Setup

- TB-712 - EPC2302 mitigation candidate: 10 Ohm gate and 10 Ohm/330 pF phase snubber at 60 A / 3 nH
- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Model directive: `.lib ../../../../raw/EPCGaNLibrary/EPCGaNLibrary.lib`
- Analysis directive: `.tran 0 10u 0 50p UIC`
- Saved traces: `.save V(vbat) V(phase) V(gh) V(gl) I(Lload)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VDS_LS_MAX` | 0…80 V | 62.4983 |
| `VGS_H_MAX` | 0…5.25 V | 4.98848 |
| `VGS_H_MIN` | -0.5…0.5 V | -0.708711 |
| `VGS_L_MAX` | 0…5.25 V | 4.99493 |
| `VGS_L_MIN` | -0.5…0.5 V | -0.0860297 |

### Measurement expressions

- `.meas tran VDS_LS_MAX MAX V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MAX MAX V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MIN MIN V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_L_MAX MAX V(gl) FROM 0 TO 10u`
- `.meas tran VGS_L_MIN MIN V(gl) FROM 0 TO 10u`

### Plot

![TB-712 traces](../sim/plots/TB-712.png)

### Anomalies

- `VGS_H_MIN`=-0.708711 outside [-0.5, 0.5] V.

## TB-713 — PASS

- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-713-gan-rg10-gsclamp.cir`](../sim/testbenches/TB-713-gan-rg10-gsclamp.cir)
- Deck SHA-256: `929d99a97d43d68bff45bc7d3e66d3c9193bb64ae350fff7fc956d82187efd58`
- Sweep matrix: single nominal run

### Setup

- TB-713 - EPC2302 mitigation candidate: 10 Ohm gate resistance plus low-capacitance source-to-gate Schottky clamps
- Requirements: ESC-REQ-011, ESC-REQ-012, ESC-REQ-061
- Model directive: `.lib ../../../../raw/EPCGaNLibrary/EPCGaNLibrary.lib`
- Analysis directive: `.tran 0 10u 0 50p UIC`
- Saved traces: `.save V(vbat) V(phase) V(gh) V(gl) I(Lload)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VDS_LS_MAX` | 0…80 V | 72.265 |
| `VGS_H_MAX` | 0…5.25 V | 4.99047 |
| `VGS_H_MIN` | -0.5…0.5 V | -0.45102 |
| `VGS_L_MAX` | 0…5.25 V | 4.99493 |
| `VGS_L_MIN` | -0.5…0.5 V | -0.0858914 |

### Measurement expressions

- `.meas tran VDS_LS_MAX MAX V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MAX MAX V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_H_MIN MIN V(gh)-V(phase) FROM 0 TO 10u`
- `.meas tran VGS_L_MAX MAX V(gl) FROM 0 TO 10u`
- `.meas tran VGS_L_MIN MIN V(gl) FROM 0 TO 10u`

### Plot

![TB-713 traces](../sim/plots/TB-713.png)

### Anomalies

- None recorded.
