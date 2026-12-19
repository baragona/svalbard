---
name: slow-die-derating-ok
description: Slow-die clock/line-rate derating is acceptable (e.g. pt_wired 2.4 Gb/s cap) provided typical dies meet full rate
metadata:
  node_type: memory
  type: user
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-29T00:55:54.592Z
---

User (2026-11-29): "2.4 Gb/s cap on slow dies acceptable yes if typical dies are full rate".

**How to apply:** for timing and performance shortfalls confined to slow (trimmed) dies, a documented clock or rate derating is an acceptable outcome. Typical dies at full design clocks and rates is the gate; a tt failure is a deficiency to fix. Related: [[per-chip-supply-trim]], [[deficiencies-are-pre-tapeout]].
