---
name: shuttle-date-not-my-concern
description: "Transceiver targets the mid-December 2026 wafer.space shuttle; user owns schedule, don't raise timing concerns"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ff67a0de-4d9a-4388-a06b-502916ebf8a8
  modified: 2026-11-13T21:27:16.070Z
---

The transceiver chip will be submitted on the mid-December 2026 wafer.space shuttle (Run 3, ~16 Dec). The user said (2026-11-13): "don't be concerned about timing, let that concern me."

**Why:** the user owns the schedule and has accepted its risk; see [[transceiver-full-scope-tapeout]] (no scope cuts).

**How to apply:** don't flag schedule risk, propose scope cuts for time, or ask whether to hold scope against the date. Do still order work so shuttle-acceptance blockers (fill, precheck, top-level LVS/DRC) get done, and tell agents the same.

2026-12-01 addition: "i don't want you to have deadlines on days in the scope document. that's only for my concern. what is your concern is what will make a good next release." So no calendar dates or cut-offs in plans, scope docs, pt_comm or agent briefs. Sequence work by readiness and dependency instead: a release candidate ships what has passed, and unready items follow in the next revision.

Also (2026-12-01): a release plan doc talks only about that release, with no mention of later versions (v2, v1.x). List excluded items as "not in v1".
