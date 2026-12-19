---
name: no-silent-drift
description: "User's top worry — chips drifting from their functions; never weaken a requirement to pass a check; full regression each candidate"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-12-01T05:51:57.381Z
---

User (2026-12-01): ensure the chips don't drift from their original functions over time. Hard checks that get solved must not be forgotten, regressed or left untested without anyone noticing. Converging on a "solution" that has really deviated from the goal, tests and success criteria is what worries them now.

**Why:** with many agents simplifying and fixing under pressure, quiet requirement erosion and untested regressions are the main way a release looks done but isn't.

**How to apply:**
- A requirement or check may be retired deliberately ("there are cases when a check could really be deprecated/removed intentionally... just not accidentally without a really good reason"), but only as an explicit, reviewed decision with its reason recorded. Never as a side effect of making a check pass.
- Every scope cut or relaxation becomes an explicit erratum.
- Each release carries a generated requirements ledger (pass with hash-matched evidence, or erratum).
- Every candidate re-runs every check that ever passed; a pass that turns into a fail blocks the release.
- When reviewing an agent's "fix", ask whether it changed the test rather than the design.

These rules are in spec/v1-plan.md Rules. Related: [[deficiencies-are-pre-tapeout]], [[transceiver-full-scope-tapeout]].
