---
name: main-only-branches
description: "User wants work on main, not many GitHub branches to track; releases are tags"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-30T20:06:50.424Z
---

User (2026-11-30): "use the main branch preferably. i won't want a bunch of random github branches that i have to track."

**Why:** 21 branches on GitHub (one per agent) became a tracking burden for the user.
**How to apply:** Releases are tags (pt_<chip>-v<N>), published as GitHub releases. Agents may use local worktree branches, but merge into main and delete the branch when the work lands. Don't leave long-lived pushed side branches. The v0 releases were tagged on fp-plan-code / fp-wired. The agreed follow-up: fold both into main, check each chip rebuilds the same layout, then delete the side branches. Supersedes the "branch per agent" part of [[convergence-process]].
