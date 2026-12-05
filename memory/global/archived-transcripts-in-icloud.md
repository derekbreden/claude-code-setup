---
name: archived-transcripts-in-icloud
description: "Archived Claude, Codex, and Antigravity transcripts live in iCloud Drive behind symlinks; reads trigger downloads and os.path.exists hides dataless files; Codex's local sqlite history avoids rollouts"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

The hourly LaunchAgent `com.derekbredensteiner.transcript-offload` (`~/Developer/harness/offload/transcript_offload.py`, documented in `~/Developer/harness/offload/README.md`) moves archived transcripts idle for 24 hours into `~/Library/Mobile Documents/com~apple~CloudDocs/Agent transcripts/`, leaves symlinks behind, and evicts local copies once uploaded:

- **Claude Code:** desktop app archives inactive sessions after 1 day; files ≥64 KB move to `Agent transcripts/claude/projects/<project>/`. The desktop app reads only regular files, so an unarchived session's history stays missing until the next run restores it (the CLI reads through symlinks).
- **Codex:** rollouts ≥64 KB in `~/.codex/archived_sessions/` move to `Agent transcripts/codex/archived_sessions/`. Unarchiving into `~/.codex/sessions/` restores the file on the next run. September 2026 visualizations sit behind a symlink at `Agent transcripts/codex/visualizations/2026/09`.
- **Antigravity:** archived conversations (and their child subagents) move `.jsonl`/`.log`/`output.txt` files ≥64 KB under `~/.gemini/antigravity/brain/<uuid>/.system_generated/` to `Agent transcripts/antigravity/brain/`. OpenCode keeps its history in one live SQLite database (`~/.local/share/opencode/opencode.db`) and is not symlink-offloaded.

To bring an unarchived session back immediately (restores run before evictions; `-k` restarts an active run; log at `~/.config/transcript-offload/offload.log`):

```sh
launchctl kickstart -k gui/$(id -u)/com.derekbredensteiner.transcript-offload
```

### Avoiding accidental gigabyte downloads

- `os.path.exists` and `os.path.getsize` report dataless iCloud placeholders as if they were local. Check `st_flags & 0x40000000` (`SF_DATALESS`) or `st_blocks * 512` via `os.lstat` before opening a file.
- Reading through symlinks (`grep -R`, `rg -L`, Python `open`/`seek`) triggers macOS iCloud downloads that continue even after the reading process is killed. Narrow to relevant sessions first (by mtime/size with `os.lstat` or session metadata), read them, and run `brctl evict <path>` afterwards.
- `~/.claude/stats-cache.json` stopped updating on 2026-04-27 and holds no current usage.

### Reading Codex history locally without touching rollouts

Most questions about Codex tasks need no rollout file:

- `~/.codex/thread_history_1.sqlite` (local) holds every task's turns and items, archived ones included: `thread_items` with `item_type='commandExecution'` carries `command`, `aggregatedOutput`, `exitCode`, and `completedAtMs`; `thread_turns` carries start/end times and `rollout_byte_offset`. (A very long task's local history can stop short of its last turns.)
- `~/.codex/state_5.sqlite` `threads` holds each task's name, last selected `model` and `reasoning_effort`, and `thread_spawn_edges` its helpers. A turn's own model and effort live only in the rollout's `turn_context` record at `rollout_byte_offset`.

Related: [[tracing-provenance-in-transcripts]], [[codex-rollout-shows-the-work]], [[disk-on-this-mac]].
