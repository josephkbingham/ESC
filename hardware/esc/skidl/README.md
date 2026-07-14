# SKiDL handoff and release gate

`design_data.py` is the controlled component and semiconductor-pin metadata for Rev A. `generate.py --docs` audits it and exports the BOM, the complete semiconductor pin audit, and a connectivity JSON without invoking SKiDL.

The pinned environment is SKiDL `2.2.3` targeting KiCad `9.0.6`. The release path is deliberately closed while any design-critical QSPICE test is not `PASS` or while the official EPC2302 model is absent:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python generate.py --docs
python generate.py --release
```

`--release` is expected to exit 2 at the current revision. There is deliberately no draft-schematic bypass because the project plan prohibits SKiDL generation before the electrical gate opens. Documentation exports do not invoke SKiDL and carry `NOT_RELEASED` state.

When the electrical gate opens, the next controlled change must add every passive and mechanical connection to the SKiDL source, copy/audit the hashed EPC `D0606F_100V` asset, create the remaining project-local `LMG1210`, `WSLP3921`, high-current pad, and `SM8S` footprints from manufacturer drawings, set `FULL_SKIDL_CONNECTIVITY` only after that review, run SKiDL ERC, then run KiCad 9 CLI ERC. Do not substitute guessed land patterns.
