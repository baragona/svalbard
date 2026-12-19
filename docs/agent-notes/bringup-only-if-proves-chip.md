---
name: bringup-only-if-proves-chip
description: "Pre-tapeout bring-up/board/gateware work only when it proves the chip more correct; backups = GitHub, no separate off-box backup"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-28T01:32:59.082Z
---

User (2026-11-28): "the only reason to do bring-up work is to prove that the chip itself is more ready/correct"; off-box backup declined: "that's what github is for".

**Why:** pre-tapeout effort must raise confidence in the silicon; board/gateware for its own sake can wait.

**How to apply:** don't propose bring-up work unless it is a test of the design (e.g. driving the chip netlist with the real host-link/SPI sequences). Durable storage = commit and push to GitHub; don't propose other backup schemes. Related: [[baseline-first]], [[convergence-process]].
