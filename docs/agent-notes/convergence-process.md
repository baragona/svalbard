---
name: convergence-process
description: "How transceiver work converges since 2026-11-27 — branch per agent, signoff.sh gate, freeze, standing rulings"
metadata:
  node_type: memory
  type: project
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-27T04:27:05.200Z
---

User approved (2026-11-27) a convergence push: (1) one signoff script `integration/signoff/signoff.sh` with a git-stored baseline, fail-fast, regressions fail; (2) device-level black-box LVS on the new floorplan inside signoff; (3) chip-level power-up smoke sim (verification/chip_smoke) wired from the generated top netlist; (4) every agent in its own git worktree/branch, merge only when signoff passes; (5) freeze — only chip-killer and signoff-failure fixes; (6) 6 heavy jobs machine-wide (32 cores), 3 per owner; (7) standing rulings agents make themselves. Written into MANDATE section 8 (commit 074af46e).

**Why:** a day was lost to agents breaking each other's uncommitted shared-tree runs, hand-reported check results, and by-name LVS missing chip-killers.

**How to apply:** brief new agents with these rules; route only real trade-offs to the coordinator. Related: [[plan-layout-before-code]], [[baseline-first]].
