---
name: plan-layout-before-code
description: "Plan block placement + connectivity on paper (colocation, minimal crossings) before any floorplan code or routing runs"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-26T19:13:42.296Z
---

User (2026-11-26): lay out all major blocks and their connections first — colocate what should be, minimise crossings — and only with that full picture translate to the actual code layouts.

**Why:** pt_rf KH-2 routing burned ~5 x 3.5 h router-knob runs; root cause was the digital macro at the die top with its ~620 c_* consumers 1.5 mm below and pins facing away (user's hunch, confirmed).

**How to apply:** for assembly/floorplan problems, first produce a connectivity matrix + scaled placement drawing + cut-line demand vs capacity; don't iterate router/packer knobs blindly. See integration/assembly/FLOORPLAN_PLAN.md.
