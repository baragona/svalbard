---
name: per-chip-supply-trim
description: Transceiver may rely on a per-die trimmed supply (board trimmer + regulator) to cover slow process corners
metadata:
  type: project
---

On 2026-11-14 the user accepted fine-tuning the supply voltage per chip (trimmer + regulator or similar on the board), and designing the chip to work only in a narrow temperature/voltage window.

**Why:** slow-process-corner failures (wired 2.5+ Gb/s, LO drive, gains) were the main "unlikely to close" items; a raised supply on slow dies offsets them. See [[transceiver-full-scope-tapeout]].

**How to apply:** slow-corner performance checks may use a raised supply (working rule in scratch/reviews/MANDATE.md "Per-chip supply trim": setpoint up to ~3.50 V, never above 3.63 V incl. tolerance/overshoot). Blocks report the minimum passing supply; one trim value must satisfy all blocks in a mode. It does not fix passive-limited specs, area, or ff hold.
