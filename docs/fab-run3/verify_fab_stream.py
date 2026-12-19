#!/usr/bin/env python3
"""Check a stream wafer.space sends back against the GDS we submitted for Run #3.

wafer.space's precheck stamps the three ID cells and writes OASIS, so hashes never match.
This compares geometry (0 DBU) everywhere except those cells.

Usage: python3 verify_fab_stream.py <submitted.gds> <returned.oas|gds>
The submitted GDS is in the fab-run3 GitHub release (rf__/wired__pt_chip_top.gds.gz, gunzip first).
Source: 2AMLogic accuracy review, 2026-12-19 (docs/fab-run3/).
"""
import hashlib
import sys
from pathlib import Path

try:
    import klayout.db as pya
except ImportError:
    import pya

SUBMITTED = {
    "ba307cffe39b40f5cf56d7d08beb63613fa2596aac1815b7d46bee99e5340a73": "pt_rf-v12",
    "083f6b1d5750c6a8b2ad59e4600f0d8f61e472e03ac793fd3faba081225db2a9": "pt_wired-v13",
}
ID_CELLS = ("gf180mcu_ws_ip__shuttle_id", "gf180mcu_ws_ip__project_id", "gf180mcu_ws_ip__qrcode_id")

ref_path, ret_path = Path(sys.argv[1]), Path(sys.argv[2])
sha = hashlib.sha256(ref_path.read_bytes()).hexdigest()
if sha not in SUBMITTED:
    sys.exit(f"{ref_path} is not a submitted GDS (sha256 {sha})")

ref, ret = pya.Layout(), pya.Layout()
ref.read(str(ref_path))
ret.read(str(ret_path))
for ly in (ref, ret):
    for name in ID_CELLS:
        c = ly.cell(name)
        if c is not None:
            c.prune_subcells(-1)
            c.clear()
for info in ref.layer_infos():
    ret.layer(info)
for info in ret.layer_infos():
    ref.layer(info)

if pya.LayoutDiff().compare(ref.cell("pt_chip_top"), ret.cell("pt_chip_top"), 0, 0):
    print(f"PASS: {ret_path.name} matches {SUBMITTED[sha]} outside the ID cells")
else:
    sys.exit(f"MISMATCH: {ret_path.name} differs from {SUBMITTED[sha]} outside the ID cells")
