---
name: transceiver-full-scope-tapeout
description: "User decision (2026-11-08) — programmable_transceiver_platform tapes out at full scope; risk accepted, optimize for learning, fallbacks and debuggability"
metadata:
  node_type: memory
  type: project
  originSessionId: 3cd892b7-4352-4091-bcb5-e4f8e3f56560
  modified: 2026-11-08T02:38:52.008Z
---

The user refuses to narrow the scope of programmable_transceiver_platform (all 17 interfaces, RF + wired) for its first tapeout. They accept that the chip may not work. Goals are to finish it, learn a lot, produce valuable silicon data, and give each function multiple routes to success, with strong debuggability.

**Why:** they value silicon learning more than the odds that this first die works.

**How to apply:** don't propose scope cuts again. Turn "must pass" gates into "must be observable, bypassable, or have a fallback". Push each block to a freezable, debuggable state rather than full qualification. Use spare pad sites and reserve area for test and injection access.

The user also accepts a narrow operating window: 27 °C ±5 °C junction temperature and a 3.3 V ±1% board supply (3.15–3.35 V at the die). Functional checks use only that window. Safety checks stay wide: 0–3.63 V supply ramps and 0–85 °C. The window is defined in spec/tapeout-plan.md under "Operating envelope".

**Update 2026-11-09:** the user wants the primary on-chip routes to actually meet the performance requirements (digital, analog/RF, IO). Fallbacks are backups, not the plan. Accept a miss only when it is shown to be physically impossible in GF180, with quantitative proof (e.g. device fT, pad capacitance limits).

**Update 2026-11-10:** unlimited off-chip passives (crystals, inductors, baluns, matching networks, terminations, references, decoupling) are allowed wherever they make the chip easier or lower its risk. Pins and package parasitics are the cost.

**Package (2026-11-10):** the die is wire-bonded to the wafer.space 70-pin mezzanine COB board (16 × 14 mm, 74-pad ring, fixed traces to one 70-pin board-to-board connector, small passive strips only). Bond wires, traces and the connector can't be removed or shortened, so all fast paths must be qualified through that channel.

**Risk concentration (2026-11-10):** prefer proven standard cells and conventional solutions. The unproven 3.3 V std-cell library is not to be adopted wholesale. Spend risk only where something ambitious is happening AND no low-risk alternative exists; otherwise pick the conventional option, and when proposing anything novel, name the low-risk alternative and why it falls short.

**Off-chip allowances (user, 2026-11-13):** the only things accepted as off-chip are passives, the FPGA, and a fallback LNA (in addition to the built-in LNA). Anything else a mode needs that is missing on chip was forgotten, not descoped: build it, don't ask whether to drop it.

**Per-application carriers (user, 2026-11-14):** fully acceptable. Boards may differ per application (different passives populated, pads carrying different functions per carrier); no universal board required. Passives needed only in one mode can use pads idle in that mode.

**Packaging (user, 2026-11-14):** only the wafer.space chip-on-board (COB) packaged version will be received; bare dice are available but unwanted (hard to work with). "Per-application carriers" = the board the COB plugs into.

**Two chips (user, 2026-11-19):** the design is split into two independent, self-sufficient chips on two shuttle slots, `pt_rf` (radio, LO, converters) and `pt_wired` (wired RX/TX, USB, Ethernet), because the single die did not fit. One block library and one RTL source serve both. Full scope holds across the pair. Plan in `scratch/reviews/SPLIT-PLAN.md`.
