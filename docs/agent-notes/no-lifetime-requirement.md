---
name: no-lifetime-requirement
description: "Chips only prove viability: no lifetime/reliability margin needed; only the documented narrow temperature window (junction 22-32 C)"
metadata:
  node_type: memory
  type: user
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-28T05:16:42.758Z
---

User (2026-11-28): "i don't care if the chips last a long time or are prone to burning out. their whole purpose is to prove viability. they only need to work at a narrow temperature range (already documented)". The window is MANDATE section 2: junction 22-32 °C, die supply 3.15-3.35 V (slow dies trimmed up to 3.50 V).

**How to apply:** don't gate on long-life EM/TDDB/HCI margins or 85 °C limits. Evaluate EM at the operating junction temperature with a short lifetime. Supply overstress (3.63 V) is a lifetime limit: treat it as a soft target, not a gate. Still gate on things that break function or cause prompt damage: IR drop, fusing, oxide breakdown, latch-up, timing. Related: [[esd-not-maximum]], [[deficiencies-are-pre-tapeout]].
