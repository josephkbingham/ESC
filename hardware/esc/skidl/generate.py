#!/usr/bin/env python3
"""Audit/export Rev A metadata and release-gate SKiDL/KiCad generation."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from design_data import (
    BOM,
    CIRCUIT_REVISION,
    DATASHEET_REVISIONS,
    PIN_DEFS,
    PIN_NOTES,
    SEMICONDUCTOR_INSTANCES,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DESIGN = ROOT / "design"
GENERATED = ROOT / "generated"
SUMMARY = ROOT / "sim" / "results" / "summary.json"
# This is intentionally false until the electrical gate opens and every
# passive/mechanical connection has been encoded and reviewed in SKiDL.
FULL_SKIDL_CONNECTIVITY = False

BOM_FIELDS = [
    "references", "quantity", "value", "tolerance", "rating", "manufacturer",
    "mpn", "package", "kicad_footprint", "lifecycle_source_notes", "dnp",
    "approved_substitutions", "purpose",
]
PIN_FIELDS = [
    "reference", "mpn", "physical_pin", "datasheet_pin_name", "electrical_type",
    "assigned_net", "circuit_purpose", "required_bias_or_decoupling",
    "unused_pin_treatment", "package", "datasheet_revision",
]

PACKAGE = {
    "STM32G474VET6": "LQFP-100",
    "LMG1210RVRT": "RVR WQFN-19 + VSS/HS thermal pads",
    "EPC2302": "3x5 mm PQFN, seven bottom terminals",
    "INA241A2IDGKR": "VSSOP-8 DGK",
    "TLV3202AIDGKR": "VSSOP-8 DGK",
    "SN74LVC32APWR": "TSSOP-14 PW",
    "LMR51610YFDBVR": "SOT-23-6 DBV",
    "TPS7A2033PDBVR": "SOT-23-5 DBV",
    "OPA320AIDBVR": "SOT-23-5 DBV",
    "SN74LVC1G17DBVR": "SOT-23-5 DBV",
    "PESD3V3U1UL": "DFN1006-2 / SOD882",
    "SM8S30A": "DO-218AB",
    "BAT54S,215": "SOT-23",
    "BAT46WJ,115": "SOD323F",
    "LTST-C190KRKT": "0603 LED",
}


def purpose_for(mpn: str, pin_name: str, net: str) -> str:
    if net == "NC" or pin_name == "NC":
        return "No internal connection"
    if "GND" in net or net in {"PGND", "AGND", "DGND"}:
        return "Supply/return reference"
    if net.startswith("3V3") or net == "5V_DRV" or net == "VBAT":
        return "Power distribution"
    if "PWM" in net or "GATE" in net or "DRV_EN" in net:
        return "Power-stage command"
    if "ISENSE" in net or "SHUNT" in net:
        return "Phase-current acquisition"
    if "OC_" in net or "FAULT" in net:
        return "Hardware protection"
    if net.startswith("NC_SPARE"):
        return "Reserved MCU GPIO"
    return "Defined signal connection"


def bias_for(mpn: str, pin_name: str, net: str) -> str:
    if net in {"3V3_LOGIC", "3V3_ANALOG", "5V_DRV"}:
        return "Local decoupling listed in BOM and circuit definition"
    if "DRV_EN" in net:
        return "10 kOhm pulldown; disabled by default"
    if "PWM" in net:
        return "33 Ohm series and 100 kOhm local pulldown"
    if net == "BOOT0":
        return "100 kOhm pulldown"
    if net == "NRST":
        return "10 kOhm pullup and 100 nF to ground"
    if pin_name in {"DHL", "DLH"}:
        return "88.7 kOhm 0.1% to VSS"
    if pin_name in {"REF1", "REF2"}:
        return "Buffered IREF_1V65"
    return "Per circuit definition"


def audit() -> None:
    errors = []
    seen_refs = set()
    for row in BOM:
        for field in BOM_FIELDS:
            value = row.get(field, "")
            if value is None or str(value).strip() == "" or "TBD" in str(value).upper():
                errors.append(f"BOM {row.get('references')} missing/TBD {field}")
        refs = row["references"].split()
        if row["quantity"] != len(refs):
            errors.append(f"BOM quantity mismatch {row['references']}")
        duplicates = seen_refs.intersection(refs)
        if duplicates:
            errors.append(f"Duplicate references: {sorted(duplicates)}")
        seen_refs.update(refs)
    if len(PIN_DEFS["STM32G474VET6"]) != 100:
        errors.append("STM32 pin definition does not contain 100 pins")
    mcu_instances = [item for item in SEMICONDUCTOR_INSTANCES if item[1] == "STM32G474VET6"]
    if len(mcu_instances) != 1 or set(mcu_instances[0][2]) != set(range(1, 101)):
        errors.append("STM32 instance does not assign all physical pins 1..100")
    for ref, mpn, nets in SEMICONDUCTOR_INSTANCES:
        expected = {pin for pin, _, _ in PIN_DEFS[mpn]}
        if set(nets) != expected:
            errors.append(f"{ref} pin/net mismatch: missing {expected-set(nets)}, extra {set(nets)-expected}")
        if mpn not in DATASHEET_REVISIONS:
            errors.append(f"{ref}/{mpn} has no controlled datasheet revision")
        if mpn not in PACKAGE:
            errors.append(f"{ref}/{mpn} has no controlled package description")
    instance_by_ref = {ref: mpn for ref, mpn, _ in SEMICONDUCTOR_INSTANCES}
    for row in BOM:
        if row["mpn"] in PIN_DEFS:
            for ref in row["references"].split():
                if instance_by_ref.get(ref) != row["mpn"]:
                    errors.append(f"BOM semiconductor {ref}/{row['mpn']} missing or mismatched in pin audit")
    if errors:
        raise RuntimeError("\n".join(errors))


def export_docs() -> None:
    DESIGN.mkdir(parents=True, exist_ok=True)
    with (DESIGN / "bom.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=BOM_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(BOM)
    dnp_refs = {
        ref
        for row in BOM if row["dnp"].upper() == "YES"
        for ref in row["references"].split()
    }
    pin_rows = []
    for ref, mpn, nets in SEMICONDUCTOR_INSTANCES:
        for physical_pin, name, electrical_type in PIN_DEFS[mpn]:
            net = nets[physical_pin]
            unused = "DNP as an entire component on Rev A" if ref in dnp_refs else "Leave physically open" if net == "NC" else "Unique reserved net; configure analog/no-pull" if net.startswith("NC_SPARE") else "Not unused"
            pin_rows.append({
                "reference": ref,
                "mpn": mpn,
                "physical_pin": physical_pin,
                "datasheet_pin_name": name,
                "electrical_type": electrical_type,
                "assigned_net": net,
                "circuit_purpose": purpose_for(mpn, name, net),
                "required_bias_or_decoupling": bias_for(mpn, name, net),
                "unused_pin_treatment": unused,
                "package": PACKAGE[mpn],
                "datasheet_revision": DATASHEET_REVISIONS.get(mpn, "Manufacturer datasheet current at 2026-07-12"),
            })
    with (DESIGN / "pinouts.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=PIN_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(pin_rows)
    markdown = [
        "# Rev A semiconductor pin audit",
        "",
        f"Circuit revision: `{CIRCUIT_REVISION}`. This file is generated from `skidl/design_data.py`; edit the source, not this export.",
        "",
    ]
    for ref, mpn, _ in SEMICONDUCTOR_INSTANCES:
        markdown.extend([
            f"## {ref} — {mpn}",
            "",
            PIN_NOTES.get(mpn, ""),
            "",
            "| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |",
            "| ---: | --- | --- | --- | --- | --- |",
        ])
        for row in (item for item in pin_rows if item["reference"] == ref):
            markdown.append(
                f"| {row['physical_pin']} | `{row['datasheet_pin_name']}` | {row['electrical_type']} | `{row['assigned_net']}` | {row['required_bias_or_decoupling']} | {row['unused_pin_treatment']} |"
            )
        markdown.append("")
    (DESIGN / "pinouts.md").write_text("\n".join(markdown).rstrip() + "\n", encoding="utf-8")
    connectivity = {
        "circuit_revision": CIRCUIT_REVISION,
        "release_state": "NOT_RELEASED",
        "note": "Semiconductor connectivity audit export. Passive connectivity remains in circuit-definition.md until the simulation gate opens and SKiDL generation is authorized.",
        "instances": [
            {"reference": ref, "mpn": mpn, "pins": {str(k): v for k, v in nets.items()}, "notes": PIN_NOTES.get(mpn, "")}
            for ref, mpn, nets in SEMICONDUCTOR_INSTANCES
        ],
    }
    (DESIGN / "semiconductor-connectivity.json").write_text(json.dumps(connectivity, indent=2) + "\n", encoding="utf-8")


def release_gate() -> tuple[bool, str]:
    if not SUMMARY.exists():
        return False, "QSPICE summary is missing"
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    if summary.get("circuit_revision") != CIRCUIT_REVISION:
        return False, "simulation/circuit revision mismatch"
    criteria = json.loads((ROOT / "sim" / "criteria.json").read_text(encoding="utf-8"))
    critical_ids = {test["id"] for test in criteria["tests"] if test.get("critical")}
    observed = {test["id"]: test["status"] for test in summary.get("tests", [])}
    missing = critical_ids - set(observed)
    if missing:
        return False, f"critical tests not present: {sorted(missing)}"
    blocked = {test_id: observed[test_id] for test_id in critical_ids if observed[test_id] != "PASS"}
    if blocked:
        return False, f"critical tests not PASS: {blocked}"
    epc_v2 = ROOT / "sim" / "models" / "vendor" / "EPC2302_V2_PSPICE.net"
    epc_raw = ROOT.parent.parent / "raw" / "EPCGaNLibrary" / "EPCGaNLibrary.lib"
    raw_expected = "36f8cafc0b80db8c7bfbffd21a15890306891319c37938aa276aa738fa521ef8"
    raw_actual = hashlib.sha256(epc_raw.read_bytes()).hexdigest() if epc_raw.exists() else "MISSING"
    if not epc_v2.exists() and raw_actual != raw_expected:
        return False, "no hashed official EPC2302 model source is available"
    if not FULL_SKIDL_CONNECTIVITY:
        return False, "full passive/mechanical SKiDL connectivity is not implemented"
    return True, "all design-critical simulations passed"


def generate_skidl() -> None:
    try:
        from skidl import ERC, KICAD9, NETLIST, SKIDL, TEMPLATE, Net, Part, Pin, generate_netlist, generate_schematic, reset
    except ImportError as exc:
        raise RuntimeError("Install skidl==2.2.3 from requirements.txt") from exc

    pin_type = {
        "input": Pin.types.INPUT, "output": Pin.types.OUTPUT,
        "bidirectional": Pin.types.BIDIR, "power_in": Pin.types.PWRIN,
        "power_out": Pin.types.PWROUT, "passive": Pin.types.PASSIVE,
        "NC": Pin.types.NOCONNECT,
    }
    reset()
    nets = {}
    templates = {}
    for mpn, pins in PIN_DEFS.items():
        template = Part(name=mpn, tool=SKIDL, dest=TEMPLATE, ref_prefix="U", description=PIN_NOTES.get(mpn, mpn), manf_num=mpn)
        template.add_pins(*(Pin(num=str(num), name=name, func=pin_type[electrical]) for num, name, electrical in pins))
        templates[mpn] = template
    for ref, mpn, connections in SEMICONDUCTOR_INSTANCES:
        part = templates[mpn](1, ref=ref, dest=NETLIST)
        for number, net_name in connections.items():
            if net_name == "NC":
                part[str(number)].do_erc = False
                continue
            net = nets.setdefault(net_name, Net(net_name))
            net += part[str(number)]
    ERC()
    GENERATED.mkdir(parents=True, exist_ok=True)
    stem = GENERATED / "ESC-Rev-A-RELEASE"
    generate_netlist(file_=str(stem.with_suffix(".net")), tool=KICAD9)
    generate_schematic(file_=str(stem.with_suffix(".kicad_sch")), tool=KICAD9)
    (GENERATED / f"{stem.name}.status.json").write_text(json.dumps({"circuit_revision": CIRCUIT_REVISION, "release_state": "RELEASE"}, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--docs", action="store_true", help="Export BOM/pinout/connectivity metadata only.")
    parser.add_argument("--release", action="store_true", help="Generate release artifacts only if every gate passes.")
    args = parser.parse_args()
    audit()
    export_docs()
    if args.release:
        opened, reason = release_gate()
        if not opened:
            print(f"RELEASE GATE CLOSED: {reason}", file=sys.stderr)
            return 2
        generate_skidl()
    print(f"Metadata audit/export complete for {CIRCUIT_REVISION}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
