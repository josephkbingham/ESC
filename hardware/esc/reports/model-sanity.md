# Model Sanity report

- Status: **BLOCKED**
- Objective: Vendor model parse/reference behavior before design use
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

## Vendor-model qualification status

- `TB-000` qualifies the QSPICE/QPOST batch and measurement path only.
- INA241A2, TLV3201-as-TLV3202-channel, and LMG1210 functional sanity evidence is recorded in the reference-sensing, overcurrent, and half-bridge reports.
- LMR51610 qualification is `BLOCKED` because the TI transient model is encrypted for PSpice and QSPICE cannot execute it.
- The hashed official aggregate EPC library parses and its EPC2302 DC sanity values are recorded by `TB-700`; qualification remains `BLOCKED` until equivalence to the product-page V2 model and a vendor reference curve are demonstrated.
- The project-local EPC2302 fallback remains explicitly non-authoritative.

## TB-000 — PASS

- Requirements: tool-chain qualification
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-000-qspice-smoke.cir`](../sim/testbenches/TB-000-qspice-smoke.cir)
- Deck SHA-256: `f45556b50c0895f3d1632c91ab7b0f8f9947f5aa5812ae0a554080fbf9458b57`
- Sweep matrix: single nominal run

### Setup

- TB-000 - QSPICE batch and QPOST smoke test
- Analysis directive: `.tran 0 30u 0 5n`
- Saved traces: `.save V(in) V(out)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `VOUT_MAX` | 4.9…5.05 V | 4.96655 |
| `VOUT_MIN` | -0.001…0.001 V | 0 |
| `T_RISE` | 1e-06…3e-06 s | 2.19722e-06 |

### Measurement expressions

- `.meas tran VOUT_MAX MAX V(out) FROM 0 TO 30u`
- `.meas tran VOUT_MIN MIN V(out) FROM 0 TO 30u`
- `.meas tran T_RISE TRIG V(out)=0.5 RISE=1 TARG V(out)=4.5 RISE=1`

### Plot

![TB-000 traces](../sim/plots/TB-000.png)

### Anomalies

- None recorded.

## TB-700 — BLOCKED

- Requirements: ESC-REQ-010, ESC-REQ-011, ESC-REQ-012
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-700-epc2302-model-sanity.cir`](../sim/testbenches/TB-700-epc2302-model-sanity.cir)
- Deck SHA-256: `9f4275b903bf0fa15f4b0dfe752a009d8626fcced0954ed00a780194a4d519be`
- Sweep matrix: single nominal run

### Setup

- TB-700 - official EPC GaN library EPC2302 DC model sanity
- Official raw library version history extends through 1.105 (2026-06-10); EPC2302 entry introduced in 1.80 (2022-01-31).
- Requirements: ESC-REQ-010, ESC-REQ-011, ESC-REQ-012
- Model directive: `.lib ../../../../raw/EPCGaNLibrary/EPCGaNLibrary.lib`
- Analysis directive: `.dc VGS 0 5 0.05`
- Saved traces: `.save V(gate) I(VDS)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `ID_OFF` | -0.001…0.1 A | 2.15741e-08 |
| `ID_AT_5` | 40…120 A | 70.1568 |
| `VTH_1A` | 1.5…2.8 V | 2.02834 |

### Measurement expressions

- `.meas dc ID_OFF FIND -I(VDS) WHEN V(gate)=0`
- `.meas dc ID_AT_5 FIND -I(VDS) WHEN V(gate)=5`
- `.meas dc VTH_1A FIND V(gate) WHEN -I(VDS)=1 RISE=1`

### Plot

![TB-700 traces](../sim/plots/TB-700.png)

### Anomalies

- The official EPCGaNLibrary EPC2302 entry parses and is hashed, but equivalence to the product-page V2 PSpice model and a vendor reference curve are not yet demonstrated.
