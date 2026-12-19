---
name: carrier-fixed-testboard-free
description: The chip-on-board carrier and its board-to-board connector are fixed; only the test board it plugs into can change
metadata:
  node_type: memory
  type: project
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-29T06:28:35.073Z
---

User (2026-11-29): "the chip on board and b2b connector will not change, but the board it plugs into is our test circuits and can change". User approved the PP-01/PP-06 board fixes (B17 load switch, B6/B49/B38/B39) on that basis.

**How to apply:** any board-level fix (load switches, pull-ups, sequencing, CT ties, supervisors, decoupling) must be implementable on the test board, through the existing carrier connector pins. Never propose a change to the carrier itself or to the connector pinout. If a fix would need carrier components, such as the RF chokes if they sit on the carrier, find the equivalent on the test-board side of the connector, or fix it on-chip. Related: [[bringup-only-if-proves-chip]], [[wedge-bonding]].
