---
name: no-historical-junk
description: "User wants the transceiver repo kept organized; delete superseded files/docs instead of archiving, docs current-state only"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ff67a0de-4d9a-4388-a06b-502916ebf8a8
  modified: 2026-11-19T07:52:05.549Z
---

User (2026-11-14 and again 2026-11-19): "remove anything out of date, don't leave a historical record"; "keep work organized and remove historical junk".

**Why:** the project accumulated stale studies, superseded runs and docs that misled later agents (evidence audit found records of other layouts, citations of deleted files).

**How to apply:** in every agent brief require: docs current-state only; delete superseded files/runs/evidence in the same commit as their replacement (git history is the archive); clean own scratch intermediates; no `archive/` folders for new work. Related: [[keep-it-simple]].
