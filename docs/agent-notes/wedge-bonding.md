---
name: wedge-bonding
description: "Design for aluminium wedge bonding on wafer.space COB: no circuit under any pad opening (GF180 CUP.1a)"
metadata:
  node_type: memory
  type: project
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-28T06:11:08.488Z
---

User (2026-11-28): assume aluminium wedge bonding for sure and design for it. Run 1 was AlSi 1 % 0.8 mil wedge; later runs were trialling gold thermosonic too, but we don't rely on that.

**Why:** GF180 forbids circuit under pad with wedge bonds (cratering risk); stock GF180 pads are proven on Run 1 wedge COB.

**How to apply:** every custom pad cell has only its own metal stack under the opening; any device or fine metal under it is a deficiency to fix pre-tapeout. Recorded in MANDATE 2. Related: [[deficiencies-are-pre-tapeout]].
