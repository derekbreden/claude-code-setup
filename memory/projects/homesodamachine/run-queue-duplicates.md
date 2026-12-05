---
name: run-queue-duplicates
description: "A run.py call whose Bash tool call times out keeps waiting for a slot in the background, so a retry queues a second copy; how to read the four slots and spot waiting duplicates (2026-11-04)"
metadata:
  node_type: memory
  type: project
  originSessionId: 3c1b4b6b-0dc3-4d92-ba05-b37de0e33971
  modified: 2026-11-05T04:15:25.197Z
---

A `python3 tools/run.py -- …` whose foreground Bash call passes its timeout moves to the background and keeps its place in the queue. A retry queues a second copy. On 2026-11-04 three typed-Rust sessions held all four slots, and eleven of their queued runs were exact repeats (up to four copies of one cargo build). A Codex nameplate build waited 30 minutes behind them.

- Slots, the CAD lock and the compiler lock are files in `/tmp/hsm-$(id -u)/heavy/`: `slot.N.lock`, `cad.lock`, `compiler.lock`. Each holds JSON naming the `pid` and `key` of the run that took it. That pid only names who took the lock; `lsof <file>` shows who holds it now. A run can hold a slot while it waits for CAD or the compiler.
- Waiting runs show up two ways. One is an `hsm-run -- <cmd>` process with no child. The other is a `run.py` process whose only child is `hsm request {"op":"run",…,"args":["--bootstrap"]}`.
- Ending a waiting copy (SIGTERM it, and its `hsm request` child too) frees nothing it held. Keep the copy that is running and the newest queued one.
- Editing anything under `tools/hsm/run-slots/` in the shared checkout makes every agent's next run.py rebuild the runtime first. That rebuild takes a slot and the compiler lock.
- Give a run.py call `run_in_background` from the start, and wait for its notice. Don't launch it again.

**Why:** the queue is shared by every agent on the Mac, and Derek's geometry work waits behind it ([[more-agents-goal]]).

**How to apply:** before launching runs, or when someone's build seems stuck, count slot holders and waiting copies. When briefing sessions, tell them to background run.py calls and not to re-launch them.
