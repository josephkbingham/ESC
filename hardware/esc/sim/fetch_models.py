#!/usr/bin/env python3
"""Fetch vendor model archives, verify hashes, and install only expected files."""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL_DIR = ROOT / "models" / "vendor"
MANIFEST = json.loads((ROOT / "models" / "manifest.json").read_text(encoding="utf-8"))

ARCHIVE_MEMBER = {
    "LMG1210_TRANS.lib": "LMG1210_PSPICE_TRANS/LMG1210_TRANS.lib",
    "INA241A2.lib": "INA241A2_Pspice_Model/INA241A2.lib",
    "LMR51610_trans.lib": "LMR51610_PSPICE_TRANS/LMR51610_trans.lib",
    "tlv3201.lib": "tlv3201.lib",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def fetch(entry: dict[str, str]) -> None:
    target = MODEL_DIR / entry["model_filename"]
    if target.exists() and sha256(target) == entry["model_sha256"]:
        print(f"OK cached {target.name}")
        return
    with tempfile.TemporaryDirectory(prefix="esc-model-") as tmp:
        archive = Path(tmp) / entry["archive_filename"]
        print(f"GET {entry['source_url']}")
        urllib.request.urlretrieve(entry["source_url"], archive)
        actual_archive_hash = sha256(archive)
        if actual_archive_hash != entry["archive_sha256"]:
            raise RuntimeError(
                f"archive hash mismatch for {entry['component']}: {actual_archive_hash}"
            )
        with zipfile.ZipFile(archive) as bundle:
            member = ARCHIVE_MEMBER[entry["model_filename"]]
            with bundle.open(member) as source, target.open("wb") as destination:
                shutil.copyfileobj(source, destination)
        actual_model_hash = sha256(target)
        if actual_model_hash != entry["model_sha256"]:
            target.unlink(missing_ok=True)
            raise RuntimeError(
                f"model hash mismatch for {entry['component']}: {actual_model_hash}"
            )
        print(f"OK installed {target.name}")


def main() -> int:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    failures = 0
    for entry in MANIFEST["models"]:
        if entry.get("status") == "RAW":
            local = ROOT.parents[2] / entry["workspace_relative_path"]
            actual = sha256(local) if local.exists() else "MISSING"
            if actual != entry["model_sha256"]:
                failures += 1
                print(f"ERROR {entry['component']}: expected {entry['model_sha256']}, got {actual}", file=sys.stderr)
            else:
                print(f"OK raw {entry['workspace_relative_path']}")
            continue
        if entry.get("status") == "LOCAL":
            local = ROOT / "models" / entry["relative_path"]
            actual = sha256(local) if local.exists() else "MISSING"
            if actual != entry["model_sha256"]:
                failures += 1
                print(f"ERROR {entry['component']}: expected {entry['model_sha256']}, got {actual}", file=sys.stderr)
            else:
                print(f"OK local {entry['relative_path']}")
            continue
        if entry.get("status") == "BLOCKED":
            manual = MODEL_DIR / entry["model_filename"]
            if manual.exists():
                print(f"MANUAL {manual.name} sha256={sha256(manual)}")
            else:
                print(f"BLOCKED {entry['component']}: {entry['blocker']}")
                failures += 1
            continue
        try:
            fetch(entry)
        except Exception as exc:  # network/hash errors must remain visible.
            failures += 1
            print(f"ERROR {entry['component']}: {exc}", file=sys.stderr)
    return 2 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
