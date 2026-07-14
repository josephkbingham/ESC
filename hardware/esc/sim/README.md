# QSPICE verification workflow

QSPICE is the authoritative electrical simulator for Rev A. The local syntax and command-line authority is `C:\Program Files\QSPICE\QSPICE.chm`, checked on 2026-07-12 for `.tran`, `.step`, `.temp`, `.meas`, `.save`, `.lib`, `QSPICE64.exe` batch execution, and `QPOST.exe` measurement processing.

Run the complete suite from `hardware/esc/`:

```bash
python sim/fetch_models.py
python sim/run_qspice.py --all
```

The first command is expected to return blocked status until the EPC2302 model is manually supplied. The second returns exit code 0 only when every selected test is `PASS`, 1 when any test is `FAIL`, and 2 when any test is `BLOCKED`.

`run_qspice.py` invokes `QSPICE64.exe` directly with a parameterized `.cir` deck, an explicit log, ASCII `.qraw` output, and restricted `.save` traces. It stages a same-stem raw file beside the deck because this QPOST build derives the raw filename from the netlist filename. QPOST output is parsed into numerical measurements, checked against `criteria.json`, plotted, and published into the per-group reports.

Raw waveforms, logs, measurements, and plots are reproducible working files and are ignored by Git. Testbenches, criteria, model provenance/hashes, scripts, and Markdown reports are the controlled evidence.

## Known tool limitations

- The TI LMR51610 archive contains an encrypted PSpice model that QSPICE rejects as an unknown encrypted device. That test is `BLOCKED`.
- This QPOST build emits only the last `.step` measurement for the INA241 DC deck. The deck contains the sweep, but release requires separate per-corner extraction; that test remains `BLOCKED`.
- The independent-input LMG1210 measurement post-process currently times out. PWM mode is the provisional design and its critical deck completes, so the optional B-mode timeout is visible but not a release-critical pass.
- A hashed official EPC aggregate library under `raw/` contains the EPC2302 model and is used by `TB-700`/`TB-701`. The current product-page V2 PSpice model is still unavailable, so equivalence remains blocked. The project-local behavioral fallback is retained only for harness development and can never satisfy release evidence.

Use `python sim/run_qspice.py --report-only` only to regenerate report formatting from the existing complete `summary.json`; it does not create new electrical evidence.
