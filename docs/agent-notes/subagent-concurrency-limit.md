---
name: subagent-concurrency-limit
description: Subagent concurrency on the transceiver project — user lifted the 2-agent cap on 2026-11-09
metadata:
  type: feedback
---

On 2026-11-09 the user first capped subagents at 2, then lifted it ("spawn as many subagents as you want now, let's get the project done").

**Why:** they want maximum progress toward tapeout.
**How to apply:** parallelize freely, but the shared 32-core box often runs at load 70+. Tell agents to cap their sim parallelism and to avoid `pgrep -f` self-matching wait loops. Related: [[transceiver-full-scope-tapeout]].

Measured 2026-11-13: 13 agents each allowed 6-8 sims put the box at load ~247 (45 ngspice at ~2.3 threads each; everything 3x slow). Brief every agent with a hard cap of ~3 sims incl. its sub-agents and `OMP_NUM_THREADS=1` (total sims across agents <= ~30).
