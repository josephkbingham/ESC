# Loss Budget report

- Status: **PASS**
- Objective: Conduction, switching, dead-time, shunt, rail, and thermal-load estimates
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

## TB-501 — PASS

- Requirements: ESC-REQ-006, ESC-REQ-061
- Simulator/build: `QSPICE64, Build May  7 2026 10:30:10`
- Deck: [`TB-501-loss-budget.cir`](../sim/testbenches/TB-501-loss-budget.cir)
- Deck SHA-256: `1980fd296201200be534d24a83483358d03f6dc6376faa9e8eb190a6467266b8`
- Sweep matrix: single nominal run

### Setup

- TB-501 - algebraic worst-case loss envelope encoded in QSPICE
- Requirements: ESC-REQ-006, ESC-REQ-061
- One-volt behavioral nodes numerically represent watts.
- Analysis directive: `.op`
- Saved traces: `.save V(pfetcold) V(pfethot) V(pshunt) V(psw) V(pdead) V(ptotal)`

### Frozen limits and results

| Measurement | Limit | Result(s) |
| --- | --- | --- |
| `PFET_HOT` | 0…32 W | 29.16 |
| `PSHUNT` | 5.3…5.5 W | 5.4 |
| `PTOTAL` | 0…45 W | 39.9963 |

### Measurement expressions

- `.meas op PFET_COLD FIND V(pfetcold)`
- `.meas op PFET_HOT FIND V(pfethot)`
- `.meas op PSHUNT FIND V(pshunt)`
- `.meas op PSW FIND V(psw)`
- `.meas op PDEAD FIND V(pdead)`
- `.meas op PTOTAL FIND V(ptotal)`

### Plot

No waveform plot was produced.

### Anomalies

- None recorded.
