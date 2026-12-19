# Chips in fab: start here when the silicon arrives

Written 2026-12-19. Expected arrival: mid-2027 (5–8 months after submission).

## What we sent

On 2026-12-17 we submitted two chips to **wafer.space Run #3** (their third shuttle; 2AMLogic's papers call it
shuttle ID `G803`, stamped on the die). The submission went in under 2AMLogic's
order #345195 as projects `G803SVRF` (rf) and `G803SVWR` (wired); their accepted precheck runs are Check #1125 and #1127.
Both were accepted.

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
| Their four explanatory PDFs, and a script to check a returned stream | `docs/fab-run3/` |
| 2AMLogic v14 (next-run candidate, not fabbed) | GitHub release [`v14-candidate`](https://github.com/baragona/svalbard/releases/tag/v14-candidate), tags `v14-candidate-{rf,wired}-src` |
| Tool images (KLayout, Magic, ngspice signoff environment) | [`env/images/README.md`](env/images/README.md) |
| Our v11 base: status, ECO, errata | [`projects/programmable_transceiver_platform/spec/v11-status.md`](projects/programmable_transceiver_platform/spec/v11-status.md), `scratch/v11/` |

To look at their code: `git checkout fab-run3-fork-evidence` in a scratch worktree. Their bring-up tool is
`projects/programmable_transceiver_platform/tools/bringup/v11_v12_bringup.py`.

## Things that will bite at bring-up (read before powering anything)

All of these come from simulation of the as-routed layout. None has been measured.

### Both chips
0. **Bandgap interlock.** After enabling the bias, wait 100 µs and clock at least 256 SPI SCLK edges (e.g. nine
   ID reads) before trusting any bias; until then the bias enables read back as 1 but are held off. Check DBG_OBS
   sel 12 (bandgap_ok). A healthy die looks dead if you skip this (bring-up §4).
1. **Do not trust the ring LOCK signal.** It is not held at any corner, and it can show LOCK when the loop is not
   locked. Confirm frequency on CLK_OBS or the frequency counter instead. Their bring-up tool already does this.
2. **Slow dies run at 3.50 V.** Use the board trimmer (bring-up §6). Several limits below disappear at 3.50 V.

### pt_wired
3. **CDR band (`ring_c.config.band`; reset default 1).** At 2.4 Gb/s or slower, try band 0 first; keep it if the
   counter reaches the target and VREG − VCTRL ≥ 0.4 V, else band 1. Slow dies end up on band 1. Use band 1 for
   3.0–3.24 Gb/s. Their `select_cdr_band()` implements this. Write the band only with the CDR stopped,
   and read VCTRL (unbuffered, ATB1 code 41) only with `cdr.state.state` parked at warm, never active: probing it
   while active disturbs the loop.
4. Wired should work at nominal on both v11 and v13 in simulation (0/10,000 errors); v13 has more margin.

### pt_rf
5. **The receiver starves its own supply at default settings.** One thin trace feeds the whole RX chain. With the
   on-chip LNA at full bias, RF gain collapses by about 40 dB. **First receive test: external LNA on the carrier**
   (`lna.state.state=0`, `debug.rf_rx_bypass.lna=1`), and `rf_rx.tia_hib=0` always. On-chip LNA only with
   `lna.bias.lo=1`, and expect it to be marginal.
6. **I/Q phase skew** of about 4–18° at 5 MHz, growing with frequency. Calibrate it: raise `bbfilter_q.trim.cut` from
   8 to about 9–13 (about 12–20 if using the on-chip LNA with `lna.bias.lo=1`), then a 2×2 correction in the FPGA. There is no on-chip LO phase trim.
7. **Self-test loopback (R3, CNV-09)** works at typical conditions. On slow dies it needs 3.50 V or 20 MS/s.
8. **TX duty cycle.** The rf TX supply trace is also thin: keep TX bursty (≤ 10–15 % average, < 10 ms CW), and
   switch on the carrier's B17 RF_TX choke only while `s_pg_rf_tx = 1`.
9. **CDR band: keep 1** on pt_rf everywhere.
10. TIM-04: the shared CDR ring may not reach 640 MHz within 640 ns at start-up (settles around 860–960 ns). Allow time and check the frequency.

## Still open at submission
- **What wafer.space actually received is not our GDS byte-for-byte.** Their precheck stamps the shuttle ID,
  project ID and QR-code cells (`gf180mcu_ws_ip__{shuttle,project,qrcode}_id`) and writes an OASIS file. Logged
  output hashes (reported by 2AMLogic, not checked by us): rf `059a55b308b319cb…`, wired `e4949384630e3307…`. To
  check a file wafer.space sends back, compare geometry, not hashes: `docs/fab-run3/verify_fab_stream.py` does a
  0-DBU diff that ignores those three ID cells.
- Full errata lists: the `ERRATA.md` files in the `fab-run3` release (rf's CNV-09 entry is the corrected one).
- 2AMLogic's v14 (pre-drawn supply and TX trunks on both chips, new ring with static LOCK latch and
  `pt_vfloor` r2; the rf mixers stayed at v11) is the obvious next-run candidate;
  their v14 release is on the fork.
