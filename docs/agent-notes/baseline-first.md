---
name: baseline-first
description: "User wants a finished-but-imperfect full design (both chips assembled, routed, LVS/precheck) ASAP before any margin work"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ff67a0de-4d9a-4388-a06b-502916ebf8a8
  modified: 2026-11-22T08:18:06.213Z
---

User (2026-11-22): "focus on the most important risk:reward work ... a finished-if-imperfect design done - a baseline to iterate upon. we'll make many review passes before tapeout", then "really remember to push hard for a finished-but-imperfect design asap".

**Why:** a complete baseline exposes integration problems early and gives every later review pass something real to improve; agents had been iterating block margins indefinitely.

**How to apply:** prioritise anything that removes placeholders or blocks assembly/LVS/precheck; tell agents to publish blocks once DRC + read-back LVS + basic function pass, with misses recorded; defer new candidate iterations, corner sweeps and margin fixes until both chips are assembled, routed, LVS-clean and through the precheck. Rule is in MANDATE section 1. 2026-11-23: baseline reached (no placeholders, all nets routed); user then said "commit, and start fixing all the many issues, largest and most obvious issues first". Fix pass: function-breaking issues before margins, keep both chips assembling at every commit. 2026-11-23 later: "keep moving focused towards finished-but-imperfect, a chip that has a slim but possible chance of fully working" -> bar is every function plausibly working (connected, driven, routed clean, LVS/precheck clean), not margins. Related: [[transceiver-full-scope-tapeout]], [[agent-brief-lessons]].
