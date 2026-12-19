---
name: companion-chip-idea
description: Back-pocket idea for a future GF180 "PHY processor" companion chip; the current target companion is a typical FPGA
metadata:
  type: project
---

On 2026-11-10 the user agreed to keep a future companion chip "in the back pocket". It would be a programmable PHY processor (RISC-V control cores, a DSP/CGRA array with FFT/CORDIC, hardened Viterbi/LDPC/CRC/line-code engines, a small eFPGA, SRAM, USB/QSPI/Ethernet to the host MPU), plausibly fitting wafer.space GF180 in reduced scope.

**Why:** an open, low-power alternative to an FPGA; general purpose.
**How to apply:** for the current transceiver ([[transceiver-full-scope-tapeout]]), target TYPICAL FPGAs (Artix/Spartan-7, ECP5, Cyclone V) as the companion. Organize the FPGA reference design like that architecture (soft RISC-V + DSP + line-code engines) so it doubles as a prototype. Don't spend chip effort on the companion now.
