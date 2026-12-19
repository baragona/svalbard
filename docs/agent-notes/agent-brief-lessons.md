---
name: agent-brief-lessons
description: "When briefing transceiver sub-agents, point them at MANDATE section 4a (recurring verification lessons) and the machine/commit rules"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ff67a0de-4d9a-4388-a06b-502916ebf8a8
  modified: 2026-11-22T03:44:01.812Z
---

Every agent brief for the transceiver project should tell the agent to read `scratch/reviews/MANDATE.md` section 4a (recurring verification lessons, written 2026-11-22) and the agent rules (one wait loop, kill only own processes, pathspec commits).

**Why:** the same traps (partial R extraction, double-counted substrate C, mismatch silently off, benches without negative controls, LVS scripts passing on failure, dropped GDS marker layers) were rediscovered independently by several agents, each costing hours or invalidating results.

**How to apply:** include the pointer in new briefs and after resuming paused agents. Related: [[subagent-concurrency-limit]], [[no-historical-junk]].

**Release/build briefs (v4 lessons, 2026-12-06):** give the exact worktree and script path. Run `release.sh` / `signoff.sh` from the build's own worktree, never the shared checkout; the old main `release.sh` used the wrong fill keep-out set (KSET). Run `signoff.sh` before `release.sh`. Build launches need `KH_CONN=1 PLAN_FP=1 SIG_M1=1`; v4a6-rf lost an hour without `KH_CONN`. Watch `pt_comm` for every post from the other coordinator, not for keywords; a keyword watcher missed a question for an hour.
