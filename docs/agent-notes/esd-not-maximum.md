---
name: esd-not-maximum
description: "Transceiver chips don't need maximum ESD protection; don't trade function/capacitance or effort for ESD margin"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-24T07:55:22.506Z
---

User (2026-11-24): "we don't need maximum ESD protection on this project".

**Why:** small-volume COB test chips with controlled handling; function and RF/high-speed performance matter more than handling robustness.

**How to apply:** basic protection that survives careful handling is enough (e.g. rftxpad t7: HBM 1 kV / CDM 1 A pass, CDM 2 A miss accepted). Don't spend capacitance, area or agent time chasing higher ESD levels; when ESD and signal performance conflict, favour the signal. Related: [[transceiver-full-scope-tapeout]].
