---
name: shared-vm-memory-budget
description: "The build VM is shared (123 GB RAM, ~15 agent sessions); cap every heavy job's memory and serialize them, or the box OOM-thrashes and reboots"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d92c7dcb-09e3-473c-b151-dceee8ac0510
  modified: 2026-12-07T00:42:42.266Z
---

The machine is shared: 123 GB RAM, 15 GB swap, about 15 concurrent agent sessions. On 2026-12-06 at 21:42Z five 16 GB ngspice runs from my sub-agent, plus pt_core hardens and the other coordinator's jobs, OOM-killed a process, swap-thrashed the box, lost networking at 22:19Z (90 min unreachable), and forced a reboot that killed every session on the machine. The same happened earlier that week with 25 GB openroad and 6-17 GB magic runs.

**Why:** a runaway job here does not just fail; it takes down everyone's sessions.

**How to apply:** user (2026-12-07): "worry a little less about memory, just don't let it get out of hand". So guard the big jobs, not small ones: in agent briefs and launches:
- wrap ngspice / magic / klayout / heavy python in `prlimit --as=<cap>` (tested: allocation fails inside the process); give every docker run an explicit `--memory`;
- launch a heavy job only when `free -g` available >= 60 GB;
- never stack big jobs (16 GB ngspice, 25 GB openroad, 6-17 GB magic): at most one or two per coordinator; small jobs (STA, GLS, light sims) can run in parallel freely;
- post in pt_comm before any > 10 GB job.
`systemd-run --user --scope` is not available here (no user bus). Related: [[convergence-process]], [[subagent-concurrency-limit]].
