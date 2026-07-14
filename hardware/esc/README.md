# Rev A single-channel GaN ESC

This directory is the controlled engineering package for the `STM32G474VET6` / `LMG1210` / `EPC2302` 6S validation ESC described by [[STM32 Custom ESC]]. It is a bench prototype, not flight-qualified hardware.

## Release gates

| Gate | Required state | Current state |
| --- | --- | --- |
| G0 requirements | No circuit-level TBDs; every requirement testable | Defined; motor-identification parameters are explicitly hardware inputs rather than schematic TBDs |
| G1 circuit definition | Exact values, MPNs, footprints, nets, safe states | Defined in `design/` and SKiDL metadata |
| G2 pin audit | Every semiconductor pin assigned; all 100 MCU pins accounted for | Generated from controlled metadata and checked by `generate.py` |
| G3 QSPICE | All design-critical electrical tests pass every declared corner | **FAIL/BLOCKED**: official aggregate EPC model gives about 145.5 V nominal `VDS`; V2 equivalence, rail models, sensing/protection corners, and the 1.615 V behavioral reference result remain blocked |
| G4 schematic release | SKiDL and KiCad ERC have no errors or unexplained warnings | Source is prepared; authoritative KiCad generation is intentionally blocked by G3 |
| G5 PCB | Manual schematic review complete | Not started |

`skidl/generate.py` refuses a release build unless the verification matrix reports all design-critical tests as `PASS`, the official EPC model is present, and full passive/mechanical SKiDL connectivity is explicitly marked complete. Metadata documentation can be exported before that point, but it is `NOT_RELEASED` and cannot be used to start PCB placement.

## Reproduce

1. Install QSPICE in `C:\Program Files\QSPICE`.
2. Run `python sim/fetch_models.py`; it verifies the read-only aggregate EPC model and reports the still-missing product-page V2 package separately.
3. Run `python sim/run_qspice.py --all`.
4. Review `reports/verification-matrix.md` and every group report.
5. Create the pinned SKiDL environment with `python -m venv .venv`, activate it, and run `pip install -r skidl/requirements.txt`.
6. After G3 passes, encode and review full passive/mechanical connectivity and controlled local footprints, then run `python skidl/generate.py --release`.

The authoritative tool targets are QSPICE using `QSPICE64.exe` and `QPOST.exe`, SKiDL `2.2.3`, and KiCad `9.0.6`. KiCad 10 installed on the workstation is not the release target.

## Directory map

- `design/requirements.md` — numbered specification and acceptance criteria.
- `design/circuit-definition.md` — circuit values, safe states, interfaces, and red flags.
- `design/bom.csv` and `design/pinouts.csv` — generated controlled exports.
- `sim/` — QSPICE decks, model manifest, runner, raw results, and plots.
- `reports/` — per-group reports and master verification matrix.
- `skidl/` — connectivity source of truth and release-gated generator.
- `symbols/`, `footprints/` — project-local KiCad assets.
- `generated/` — release outputs only; currently empty except for its ignore rule.
