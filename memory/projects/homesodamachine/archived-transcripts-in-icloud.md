---
name: archived-transcripts-in-icloud
description: "Archived Claude sessions' transcripts and archived Codex rollouts sit in iCloud Drive behind symlinks; an unarchived session shows no history until the hourly job brings it back, or at once with launchctl kickstart -k"
metadata:
  node_type: memory
  type: reference
  originSessionId: ce1e72b2-b150-4f42-b3a3-e2c1f4eb4a06
  modified: 2026-11-27T06:47:20.737Z
---

The desktop app archives a session after a day without activity (Settings → Claude Code → Archive inactive sessions, set to 1 day on 2026-10-28 at Derek's word). Once an archived session has gone a day without a write, the hourly LaunchAgent `com.derekbredensteiner.transcript-offload` (`~/Developer/claude-code-setup/offload/README.md`) moves its transcripts to `iCloud Drive/Agent transcripts/claude/projects/` and leaves symlinks behind. Their local copies are evicted after that.

The desktop app reads only regular transcript files, so an archived session shows no history in the app. After it is unarchived, its history stays missing until a run brings the files back. To make that happen now:

```sh
launchctl kickstart -k gui/$(id -u)/com.derekbredensteiner.transcript-offload
```

A run brings sessions back before it evicts anything, and `-k` restarts a run that is still in progress. A large session takes as long as iCloud needs to download it. Progress lines go to `~/.config/transcript-offload/offload.log`. The CLI can resume an offloaded session without bringing it back first.

Since 2026-10-29 the same job moves Codex rollouts in `~/.codex/archived_sessions` that have gone a day without a write to `Agent transcripts/codex/archived_sessions/`. A symlink there is an offloaded rollout, and reading it downloads it. A rollout unarchived into `~/.codex/sessions` comes back on the next run. Codex's September 2026 visualizations sit at `Agent transcripts/codex/visualizations/2026/09` behind a directory symlink.

A search across every transcript reads through those symlinks. On 2026-10-31, 476 of the 971 main transcripts under `~/.claude/projects/*/` were dataless placeholders, and both a JSON scan and a fixed-string `grep -R` over the ~5 GB crawled for many minutes while macOS downloaded them; `grep -R` also descends into each session's `subagents/`. Narrow to the sessions that matter first (a log line's timestamp, the session list) and read those.

A narrow read is quick. On 2026-11-25 the 40 transcripts written in the past 7 days (432 MB, all dataless) read in 78 s straight from the iCloud folder (`~/Library/Mobile Documents/com~apple~CloudDocs/Agent transcripts/claude/projects/<project>/`); `os.lstat` there gives each file's size and mtime without downloading it, and `brctl evict <path>` released each file afterwards. `~/.claude/stats-cache.json` stops at 2026-04-27, so it holds no current usage. That week's Opus 5.5 volume, summed per message id: 3,209 requests, 1.05 B prompt tokens (98% cache reads), 4.3 M output tokens; the median request carried 271K tokens of context.

`os.path.exists` and `os.path.getsize` answer for a dataless file as if it were on disk. Its content is local only when `st_blocks * 512` is close to `st_size`; `st_flags & 0x40000000` (SF_DATALESS) is set when it is not. On 2026-11-27 a script that seeked into 445 "existing" Codex rollouts pulled 18 of them, 2.2 GB, in ten minutes before it was stopped; `brctl evict` on each gave the space back. The download carries on after the reading process is killed.

Most questions about Codex tasks need no rollout. `~/.codex/thread_history_1.sqlite` (3.6 GB, local) holds every task's turns and items, archived ones included: `thread_items` rows of `item_type='commandExecution'` carry `command`, `aggregatedOutput`, `exitCode` and `completedAtMs`, and `thread_turns` carries each turn's start, end and `rollout_byte_offset`. `~/.codex/state_5.sqlite` `threads` holds each task's name, last selected `model` and `reasoning_effort`, and `thread_spawn_edges` its helpers. A turn's own model and effort are only in the rollout, in the `turn_context` record at that byte offset. A long task's local history can stop short of its last turns.

Related: [[tracing-provenance-in-transcripts]], [[third-harness-27b-in-flight]]

Index line before its 2026-11-13 trim: archived Claude transcripts and Codex rollouts are symlinks into iCloud Drive; the transcript-offload launchd job brings an unarchived session's history back

Index line before its 2026-11-27 trim: archived transcripts and rollouts are symlinks into iCloud Drive; a read downloads them and `exists` does not warn; Codex's local sqlite history answers most questions without one
