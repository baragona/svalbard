---
name: pin-assignment-is-mine
description: User doesn't care which pin/pad carries which function; decide bond-map and pin-assignment questions on technical merit without asking
metadata:
  type: feedback
---

Don't bring pin/pad assignment or bond-map choices to the user for the transceiver chip. Decide them on technical merit and report the outcome.

**Why:** user said (2026-11-14) "I really don't care about which pin/pad has what function. As long as it meets the technical requirements, we're fine."

**How to apply:** tell agents not to escalate "which signal gives way" questions; pick the option with the best margins that loses no capability, record it in SESSION-STATE/contract.json, and only escalate if a capability or requirement would be lost. Related: [[transceiver-full-scope-tapeout]].
