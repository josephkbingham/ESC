#!/usr/bin/env python3
"""Run QSPICE/QPOST, evaluate frozen limits, plot saved traces, and render reports."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
DECKS = ROOT / "testbenches"
RESULTS = ROOT / "results"
PLOTS = ROOT / "plots"
REPORTS = PROJECT / "reports"
CRITERIA = json.loads((ROOT / "criteria.json").read_text(encoding="utf-8"))
MANIFEST = json.loads((ROOT / "models" / "manifest.json").read_text(encoding="utf-8"))

DEFAULT_QSPICE = Path("/mnt/c/Program Files/QSPICE/QSPICE64.exe")
DEFAULT_QPOST = Path("/mnt/c/Program Files/QSPICE/QPOST.exe")


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def parse_measures(text: str) -> dict[str, list[float]]:
    values: dict[str, list[float]] = {}
    pattern = re.compile(
        r"\.meas\s+\w+\s+([A-Za-z0-9_]+).*?:\s*\n\s*([-+]?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?)",
        re.IGNORECASE,
    )
    for name, raw in pattern.findall(text):
        values.setdefault(name.upper(), []).append(float(raw))
    return values


def parse_ascii_qraw(path: Path) -> tuple[list[str], list[list[float]]]:
    """Read the real-valued ASCII QSPICE raw format used by these decks."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    try:
        var_start = lines.index("Variables:") + 1
        value_start = lines.index("Values:") + 1
    except ValueError:
        return [], []
    names: list[str] = []
    for line in lines[var_start:value_start - 1]:
        fields = line.split()
        if len(fields) >= 3 and fields[0].isdigit():
            names.append(fields[1])
    rows: list[list[float]] = []
    row: list[float] = []
    for line in lines[value_start:]:
        stripped = line.strip()
        if not stripped:
            continue
        fields = stripped.split()
        try:
            if len(fields) >= 2 and fields[0].isdigit():
                if row and len(row) == len(names):
                    rows.append(row)
                row = [float(fields[1])]
            elif row:
                row.append(float(fields[0]))
        except ValueError:
            continue
    if row and len(row) == len(names):
        rows.append(row)
    return names, rows


def make_plot(test_id: str, qraw: Path) -> str | None:
    names, rows = parse_ascii_qraw(qraw)
    if len(rows) < 2 or len(names) < 2:
        return None
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return None
    max_points = 5000
    stride = max(1, math.ceil(len(rows) / max_points))
    sampled = rows[::stride]
    x = [row[0] for row in sampled]
    fig, axis = plt.subplots(figsize=(9, 4.8))
    for col, name in enumerate(names[1:7], start=1):
        if all(len(row) > col for row in sampled):
            axis.plot(x, [row[col] for row in sampled], label=name, linewidth=0.9)
    axis.set_title(test_id)
    axis.set_xlabel(names[0])
    axis.grid(True, alpha=0.25)
    axis.legend(loc="best", fontsize=7)
    fig.tight_layout()
    output = PLOTS / f"{test_id}.png"
    fig.savefig(output, dpi=150)
    plt.close(fig)
    return f"../sim/plots/{output.name}"


def evaluate(test: dict, measured: dict[str, list[float]]) -> tuple[str, list[str]]:
    anomalies: list[str] = []
    failed = False
    for name, limit in test.get("limits", {}).items():
        observed = measured.get(name.upper(), [])
        if not observed:
            anomalies.append(f"Missing required measurement `{name}`.")
            failed = True
            continue
        for value in observed:
            if value < limit["min"] or value > limit["max"]:
                anomalies.append(
                    f"`{name}`={value:.8g} outside [{limit['min']:.8g}, {limit['max']:.8g}] {limit.get('unit', '')}."
                )
                failed = True
    status = "FAIL" if failed else "PASS"
    if test.get("force_status"):
        status = test["force_status"]
        anomalies.append(test["force_reason"])
    return status, anomalies


def run_one(test: dict, qspice: Path, qpost: Path) -> dict:
    deck = DECKS / test["deck"]
    stem = test["id"]
    log = RESULTS / f"{stem}.log"
    qraw = RESULTS / f"{stem}.qraw"
    meas_file = RESULTS / f"{stem}.meas.txt"
    for path in (log, qraw, meas_file):
        path.unlink(missing_ok=True)
    if not deck.exists():
        return {**test, "status": "BLOCKED", "anomalies": [f"Missing deck {deck.name}."], "measurements": {}}

    sim = subprocess.run(
        [str(qspice), deck.name, "-o", f"../results/{log.name}", "-r", f"../results/{qraw.name}", "-ascii"],
        cwd=DECKS,
        capture_output=True,
        text=True,
        timeout=180,
    )
    sim_text = (sim.stdout or "") + (sim.stderr or "")
    log_text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
    fatal_tokens = ("fatal error", "can't find", "cannot find", "convergence failed", "singular matrix")
    if sim.returncode or not qraw.exists() or any(token in (sim_text + log_text).lower() for token in fatal_tokens):
        reason = f"QSPICE failed or produced no trusted raw file (exit {sim.returncode})."
        if sim_text.strip():
            reason += " " + sim_text.strip()[:500]
        elif log_text.strip():
            reason += " " + log_text.strip()[:500]
        return {**test, "status": "BLOCKED", "anomalies": [reason], "measurements": {}, "deck_sha256": file_hash(deck)}

    # QPOST derives the raw filename from the netlist stem even when an extra
    # path argument is supplied. Stage a same-stem raw file beside the deck.
    staged_qraw = DECKS / f"{deck.stem}.qraw"
    shutil.copyfile(qraw, staged_qraw)
    try:
        post = subprocess.run(
            [str(qpost), deck.name],
            cwd=DECKS,
            capture_output=True,
            text=True,
            timeout=60,
        )
    finally:
        staged_qraw.unlink(missing_ok=True)
    post_text = (post.stdout or "") + (post.stderr or "")
    meas_file.write_text(post_text, encoding="utf-8")
    measured = parse_measures(post_text)
    if post.returncode or "trouble parsing" in post_text.lower():
        status, anomalies = "BLOCKED", ["QPOST failed or could not parse a required `.meas` expression."]
    else:
        status, anomalies = evaluate(test, measured)
    plot = make_plot(stem, qraw)
    command_line = ""
    for line in qraw.read_text(encoding="utf-8", errors="replace").splitlines()[:20]:
        if line.startswith("Command:"):
            command_line = line.removeprefix("Command:").strip()
            break
    return {
        **test,
        "status": status,
        "anomalies": anomalies,
        "measurements": measured,
        "deck_sha256": file_hash(deck),
        "simulator": command_line,
        "plot": plot,
        "qspice_exit": sim.returncode,
        "qpost_exit": post.returncode,
    }


def render_reports(results: list[dict]) -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    model_lines = []
    for entry in MANIFEST["models"]:
        filename = entry.get("model_filename", "")
        local = PROJECT.parents[1] / entry["workspace_relative_path"] if entry.get("workspace_relative_path") else ROOT / "models" / entry.get("relative_path", f"vendor/{filename}")
        actual = file_hash(local) if local.exists() else "MISSING"
        model_lines.append(f"- `{entry['component']}`: `{filename}` SHA-256 `{actual}`")

    for group, objective in CRITERIA["groups"].items():
        group_results = [result for result in results if result["group"] == group]
        if not group_results:
            continue
        if any(result["status"] == "FAIL" for result in group_results):
            group_status = "FAIL"
        elif any(result["status"] == "BLOCKED" for result in group_results):
            group_status = "BLOCKED"
        else:
            group_status = "PASS"
        if group == "model-sanity" and any(
            result.get("id") in {"TB-101", "TB-701"} and result.get("status") == "BLOCKED"
            for result in results
        ):
            group_status = "BLOCKED"
        lines = [
            f"# {group.replace('-', ' ').title()} report",
            "",
            f"- Status: **{group_status}**",
            f"- Objective: {objective}",
            f"- Circuit revision: `{CRITERIA['circuit_revision']}`",
            f"- Generated: `{now}`",
            "- Acceptance rule: every declared corner and every predeclared measurement must pass; model/convergence problems are `BLOCKED`.",
            "",
            "## Model provenance",
            "",
            *model_lines,
            "",
        ]
        if group == "model-sanity":
            lines.extend([
                "## Vendor-model qualification status",
                "",
                "- `TB-000` qualifies the QSPICE/QPOST batch and measurement path only.",
                "- INA241A2, TLV3201-as-TLV3202-channel, and LMG1210 functional sanity evidence is recorded in the reference-sensing, overcurrent, and half-bridge reports.",
                "- LMR51610 qualification is `BLOCKED` because the TI transient model is encrypted for PSpice and QSPICE cannot execute it.",
                "- The hashed official aggregate EPC library parses and its EPC2302 DC sanity values are recorded by `TB-700`; qualification remains `BLOCKED` until equivalence to the product-page V2 model and a vendor reference curve are demonstrated.",
                "- The project-local EPC2302 fallback remains explicitly non-authoritative.",
                "",
            ])
        for result in group_results:
            deck_text = (DECKS / result["deck"]).read_text(encoding="utf-8", errors="replace")
            deck_lines = deck_text.splitlines()
            setup_comments = [line.lstrip("* ").strip() for line in deck_lines if line.startswith("*")][:4]
            model_directives = [line.strip() for line in deck_lines if line.lower().startswith((".lib", ".include"))]
            analysis_directives = [line.strip() for line in deck_lines if line.lower().startswith((".tran", ".op", ".ac", ".dc"))]
            save_directives = [line.strip() for line in deck_lines if line.lower().startswith(".save")]
            steps = [line.strip() for line in deck_lines if line.lower().startswith((".step", ".temp"))]
            meas_expr = [line.strip() for line in deck_lines if line.lower().startswith(".meas")]
            lines.extend([
                f"## {result['id']} — {result['status']}",
                "",
                f"- Requirements: {', '.join(result.get('requirements', [])) or 'tool-chain qualification'}",
                f"- Simulator/build: `{result.get('simulator') or 'not available'}`",
                f"- Deck: [`{result['deck']}`](../sim/testbenches/{result['deck']})",
                f"- Deck SHA-256: `{result.get('deck_sha256', 'not run')}`",
                f"- Sweep matrix: {'; '.join(f'`{step}`' for step in steps) if steps else 'single nominal run'}",
                "",
                "### Setup",
                "",
            ])
            lines.extend(f"- {comment}" for comment in setup_comments)
            lines.extend(f"- Model directive: `{directive}`" for directive in model_directives)
            lines.extend(f"- Analysis directive: `{directive}`" for directive in analysis_directives)
            lines.extend(f"- Saved traces: `{directive}`" for directive in save_directives)
            if not any((setup_comments, model_directives, analysis_directives, save_directives)):
                lines.append("- See the hashed deck linked above.")
            lines.extend([
                "",
                "### Frozen limits and results",
                "",
                "| Measurement | Limit | Result(s) |",
                "| --- | --- | --- |",
            ])
            for name, limit in result.get("limits", {}).items():
                observed = result.get("measurements", {}).get(name.upper(), [])
                shown = ", ".join(f"{value:.8g}" for value in observed) if observed else "missing"
                lines.append(f"| `{name}` | {limit['min']:.8g}…{limit['max']:.8g} {limit.get('unit', '')} | {shown} |")
            lines.extend(["", "### Measurement expressions", ""])
            lines.extend(f"- `{expr}`" for expr in meas_expr)
            lines.extend(["", "### Plot", ""])
            lines.append(f"![{result['id']} traces]({result['plot']})" if result.get("plot") else "No waveform plot was produced.")
            lines.extend(["", "### Anomalies", ""])
            if result.get("anomalies"):
                lines.extend(f"- {item}" for item in result["anomalies"])
            else:
                lines.append("- None recorded.")
            lines.append("")
        (REPORTS / f"{group}.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    matrix = [
        "# ESC Rev A master verification matrix",
        "",
        f"Circuit revision: `{CRITERIA['circuit_revision']}`. Generated `{now}`.",
        "",
        "| Test/group | Requirements | Result | Evidence |",
        "| --- | --- | --- | --- |",
    ]
    for result in results:
        matrix.append(
            f"| {result['id']} / {result['group']} | {', '.join(result.get('requirements', [])) or 'tool chain'} | **{result['status']}** | [{result['deck']}](../sim/testbenches/{result['deck']}) |"
        )
    matrix.extend([
        "| HW-001 layout parasitics/double pulse | ESC-REQ-011…018, ESC-REQ-061 | **PENDING BENCH** | Fabricated PCB and differential/gate probes required |",
        "| HW-002 thermal/current rating | ESC-REQ-006…007, ESC-REQ-030, ESC-REQ-061 | **PENDING BENCH** | Forced-air thermal ramp required |",
        "| HW-003 EMI and DShot immunity | ESC-REQ-035, ESC-REQ-046…047, ESC-REQ-061 | **PENDING BENCH** | LISN/near-field/signal injection required |",
        "| HW-004 motor/FOC/propeller | ESC-REQ-061 | **PENDING BENCH** | Motor identification and staged contained testing required |",
        "",
    ])
    critical = [result for result in results if result.get("critical")]
    release = bool(critical) and all(result["status"] == "PASS" for result in critical)
    matrix.append(f"Electrical prerequisite for the SKiDL/KiCad release gate: **{'OPEN' if release else 'CLOSED'}**. The release script separately checks model presence and full source readiness.")
    (REPORTS / "verification-matrix.md").write_text("\n".join(matrix).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true", help="Run every declared test.")
    parser.add_argument("--test", action="append", default=[], help="Run one test ID; repeatable.")
    parser.add_argument("--report-only", action="store_true", help="Regenerate reports from the existing summary without rerunning QSPICE.")
    parser.add_argument("--qspice", type=Path, default=Path(os.environ.get("QSPICE64", DEFAULT_QSPICE)))
    parser.add_argument("--qpost", type=Path, default=Path(os.environ.get("QPOST", DEFAULT_QPOST)))
    args = parser.parse_args()
    if args.report_only:
        summary_path = RESULTS / "summary.json"
        if not summary_path.exists():
            print("No existing summary.json to render.", file=sys.stderr)
            return 2
        existing = json.loads(summary_path.read_text(encoding="utf-8"))
        current = {test["id"]: test for test in CRITERIA["tests"]}
        refreshed = [{**result, **current.get(result.get("id"), {})} for result in existing.get("tests", [])]
        render_reports(refreshed)
        statuses = [result.get("status") for result in refreshed]
        return 1 if "FAIL" in statuses else 2 if "BLOCKED" in statuses else 0
    if not args.qspice.exists() or not args.qpost.exists():
        print("QSPICE64.exe or QPOST.exe not found.", file=sys.stderr)
        return 2
    selected = CRITERIA["tests"] if args.all or not args.test else [t for t in CRITERIA["tests"] if t["id"] in set(args.test)]
    RESULTS.mkdir(parents=True, exist_ok=True)
    PLOTS.mkdir(parents=True, exist_ok=True)
    results = []
    for test in selected:
        print(f"RUN {test['id']} {test['deck']}", flush=True)
        try:
            result = run_one(test, args.qspice, args.qpost)
        except subprocess.TimeoutExpired as exc:
            result = {**test, "status": "BLOCKED", "anomalies": [f"Timeout: {exc}"], "measurements": {}}
        results.append(result)
        print(f"{result['status']} {test['id']}")
    summary = {
        "schema": 1,
        "circuit_revision": CRITERIA["circuit_revision"],
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tests": results,
    }
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    render_reports(results)
    return 1 if any(r["status"] == "FAIL" for r in results) else 2 if any(r["status"] == "BLOCKED" for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
