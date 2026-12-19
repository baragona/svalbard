---
name: coordinator-own-worktree
description: "Coordinator doc commits go through /home/ubuntu/svalbard-coord, never autostash pulls in the shared main checkout"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-12-01T06:36:11.145Z
---

Agents keep uncommitted, in-progress edits in the main checkout /home/ubuntu/svalbard (floorplan JSON, block generators, chip.conn, generated evidence). On 2026-12-01, a `git pull --autostash` there swept their live work into a stash and conflicted. It was recovered without loss.

**Why:** the shared working tree is live state for several agents.

**How to apply:** make my own commits (plans, READMEs) in the separate worktree /home/ubuntu/svalbard-coord: `git -C /home/ubuntu/svalbard-coord pull --ff-only`, edit, commit, push. Never pull with autostash, stash, reset or checkout in /home/ubuntu/svalbard while agents are active. Related: [[main-only-branches]].
