#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Verify the committed release without opening a MIDI device."""
import hashlib
import json
from pathlib import Path
from fm1_install import load_package

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "release/provenance.json").read_text(encoding="utf-8"))
fw = root / "release/felucca-rainbow-ru.fwsc"
data = fw.read_bytes()
digest = hashlib.sha256(data).hexdigest()
if len(data) != manifest["firmware"]["bytes"] or digest != manifest["firmware"]["sha256"]:
    raise SystemExit("Release size or SHA-256 mismatch")
checksum = (root / "release/SHA256SUMS.txt").read_text(encoding="utf-8").strip()
if checksum != digest + "  " + fw.name:
    raise SystemExit("SHA256SUMS.txt does not match release")
product, _ = load_package(fw, force=False)
if product != manifest["firmware"]["identity"]:
    raise SystemExit("Wrong package identity")
for name, expected in manifest["source_sha256"].items():
    if hashlib.sha256((root / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() != expected:
        raise SystemExit("Release source changed: " + name + "; rebuild and refresh provenance")
print("Verified Russian release: " + product + ", " + str(len(data)) + " bytes, " + digest)
