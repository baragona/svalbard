---
name: deficiencies-are-pre-tapeout
description: Real design deficiencies get fixed before tapeout; defer only what is judged impossible or highly unlikely to solve
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-11-28T03:21:58.580Z
---

User (2026-11-28): "actual deficiencies are not post-tapeout, they are pre-tapeout, unless we think that solving them is impossible/highly unlikely".

**Why:** goal is finished designs with a slim but possible chance of fully working; a known, fixable deficiency shipped on purpose throws that chance away. The freeze is against churn, not against fixing defects.

**How to apply:** never label a fixable defect "post-tapeout" or "after the freeze". Only cosmetic/no-effect items or ones judged infeasible (say why) may be deferred. Batch fixes that share a costly step (e.g. one macro re-harden for all digital fixes, pin plan unchanged). Related: [[baseline-first]], [[convergence-process]], [[balance-both-chips]].
