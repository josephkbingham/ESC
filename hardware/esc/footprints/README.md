# Project-local footprints

The release footprint set is intentionally pending the closed electrical gate. Required controlled footprints are `EPC_D0606F_100V_EPC2302`, `TI_RVR_WQFN19_LMG1210`, `WSLP3921_Kelvin_4Pad`, `DO-218AB_SM8S`, and the battery/motor solder pads.

The EPC2302 v1.1 datasheet defines seven bottom terminals: gate pad 1, source pads 2/4/6, and drain pads 3/5/7, using a solder-mask-defined land pattern. Its exposed top is at source potential but is not a PCB electrical terminal. The read-only EPC Q4 2024 cross-reference maps EPC2302 to `D0606F`; the supplied `D0606F_100V.kicad_mod` hash is `1ab6b03c443000fc31272f2f7a3c81545bc1ed26baa1126a8de15c316f9b2e3c`. After the electrical gate opens, copy that asset into the project-local library and complete a 1:1 print/assembly audit before fabrication.
