# Chips in fab: start here when the silicon arrives

Written 2026-12-19. Expected arrival: mid-2027 (5–8 months after submission).

## What we sent

On 2026-12-17 we submitted two chips to **wafer.space Run #3** (their third shuttle; 2AMLogic's papers call it
"G803", order #345195, projects #1125 rf and #1127 wired). Both were accepted.

| Chip | What it is | Fabbed GDS sha256 |
|---|---|---|
| **pt_rf v12** | 2.4 GHz I/Q RF transceiver | `ba307cffe39b40f5cf56d7d08beb63613fa2596aac1815b7d46bee99e5340a73` |
| **pt_wired v13** | 0.48–3.24 Gb/s serial + USB 2.0 transceiver | `083f6b1d5750c6a8b2ad59e4600f0d8f61e472e03ac793fd3faba081225db2a9` |

**The version numbers are not ours.** Our own last releases were `pt_rf-v11` and `pt_wired-v11` (tags in this repo).
An outside contributor, **2AMLogic** (fork: https://github.com/2AMLogic/gf180-svalbard), took our v11 GDS and changed
exactly one cell on each chip, plus corner artwork:

- **rf v12** = our rf v11 + a new `pt_bbf_ctl` in both baseband filters, adding the DAC → filter → ADC self-test
  loopback (CNV-09).
- **wired v13** = our wired v11 + a rebalanced `pt_slicer` (lower offset, more margin under frequency offset).

We checked this with our own cell-by-cell GDS diff: nothing else changed, no re-routing. We chose these over our v11
because they are strictly better and low risk. 2AMLogic's v14 (bigger changes) was **not** sent.

## Where everything is (all in this repo, so nothing depends on the fork surviving)

| What | Where |
|---|---|
| Fabbed GDS and every 2AMLogic release record | GitHub release [`fab-run3`](https://github.com/baragona/svalbard/releases/tag/fab-run3) on this repo |
| Their source at the fabbed versions | git tags `fab-run3-rf-src` (= their `pt_rf-v12`, `7830c989`), `fab-run3-wired-src` (= `pt_wired-v13`, `ad042d5e`) |
| Their later evidence, rebuild scripts, bring-up tool with CDR band selection | git tag `fab-run3-fork-evidence` (their main @ `ee7325e3`, PR #43) |
| Technical record: hashes, provenance, errata corrections | [`projects/programmable_transceiver_platform/spec/fab-run3.md`](projects/programmable_transceiver_platform/spec/fab-run3.md) |
| Routed DEFs, their errata and build records | `projects/programmable_transceiver_platform/integration/release/fab-run3/` |
| Bring-up sequence (updated for these chips) | [`projects/programmable_transceiver_platform/spec/bring-up.md`](projects/programmable_transceiver_platform/spec/bring-up.md) |
| Their three explanatory PDFs | `docs/fab-run3/` |
| Our v11 base: status, ECO, errata | `spec/v11-status.md`, `scratch/v11/` |

To look at their code: `git checkout fab-run3-fork-evidence` in a scratch worktree. Their bring-up tool is
`projects/programmable_transceiver_platform/tools/bringup/v11_v12_bringup.py`.

## Things that will bite at bring-up (read before powering anything)

All of these come from simulation of the as-routed layout. None has been measured.

### Both chips
1. **Do not trust the ring LOCK signal.** It is not held at any corner, and it can show LOCK when the loop is not
   locked. Confirm frequency on CLK_OBS or the frequency counter instead. Their bring-up tool already does this.
2. **Slow dies run at 3.50 V.** Use the board trimmer (bring-up §6). Several limits below disappear at 3.50 V.

### pt_wired
3. **CDR band (`ring_c.config.band`; reset default 1).** At 2.4 Gb/s or slower, try band 0 first; keep it if the
   counter reaches the target and VREG − VCTRL ≥ 0.4 V, else band 1. Slow dies end up on band 1. Use band 1 for
   3.0–3.24 Gb/s. Their `select_cdr_band()` implements this.
4. Wired should work at nominal on both v11 and v13 in simulation (0/10,000 errors); v13 has more margin.

### pt_rf
5. **The receiver starves its own supply at default settings.** One thin trace feeds the whole RX chain. With the
   on-chip LNA at full bias, RF gain collapses by about 40 dB. **First receive test: external LNA on the carrier**
   (`lna.state=0`, `debug.rf_rx_bypass.lna=1`), and `rf_rx.tia_hib=0` always. On-chip LNA only with
   `lna.bias.lo=1`, and expect it to be marginal.
6. **I/Q phase skew** of about 4–18° at 5 MHz, growing with frequency. Calibrate it: raise `bbfilter_q.trim.cut` from
   8 to about 9–13, then a 2×2 correction in the FPGA. There is no on-chip LO phase trim.
7. **Self-test loopback (R3, CNV-09)** works at typical conditions. On slow dies it needs 3.50 V or 20 MS/s.
8. **CDR band: keep 1** on pt_rf everywhere.
9. TIM-04: the shared CDR ring may not reach 640 MHz within 640 ns at start-up. Allow time and check the frequency.

## Still open at submission
- wafer.space never told us which file hashes they logged, or whether their flow changed the files. If the chips act
  strangely, ask them for the GDS they actually used and compare with the hashes above.
- Full errata lists: the `ERRATA.md` files in the `fab-run3` release (rf's CNV-09 entry is the corrected one).
- 2AMLogic's v14 (strapped rf supply rail, static LOCK latch, rf mixer fix) is the obvious next-run candidate;
  their v14 release is on the fork.
