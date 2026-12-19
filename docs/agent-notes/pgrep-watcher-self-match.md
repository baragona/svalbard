---
name: pgrep-watcher-self-match
description: "Background wait loops must not use pgrep -f with a pattern that appears in their own command line"
metadata:
  type: feedback
---

On 2026-12-03, two `while pgrep -f "release.sh wired"; do sleep; done` watchers never exited. Their own bash command line contained the pattern, so pgrep always matched itself.

**Why:** the watchers looked like live work, so goal check-ins kept deferring, and they had to be stopped by hand.

**How to apply:** wait on a PID instead (`while kill -0 $PID`), or use a pattern that can't match the watcher itself, such as `pgrep -f "[r]elease.sh wired"`.
