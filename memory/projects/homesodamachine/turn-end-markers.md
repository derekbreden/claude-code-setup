---
name: turn-end-markers
description: "Where a Claude session's transcript and a Codex rollout mark a turn's end, so a session can wake when another stops without messaging it (2026-11-20)"
metadata:
  node_type: memory
  type: reference
  originSessionId: deca762e-cd6c-4176-87a0-953586e93e86
  modified: 2026-11-22T10:31:22.756Z
---

A Claude session's transcript, `~/.claude/projects/<project>/<session uuid>.jsonl`, ends each turn with an `assistant` line whose `message.stop_reason` is `end_turn`, then a `system` line with subtype `stop_hook_summary`. Mid-turn assistant lines carry `tool_use`. An `end_turn` is not always a stop: on 2026-11-20 the "Back top" session ended a turn with a build running in the background, and its task notification began the next turn three minutes later. The turn's last text says which it is.

A Codex rollout ends a turn with an `event_msg` whose payload type is `task_complete`, carrying `last_agent_message`; `turn_aborted` and `error` are the other ends. The next turn opens with `task_started`. Finding the rollout is in [[codex-rollout-shows-the-work]].

A Python loop that reads both files on from their sizes at start every few seconds, and exits with one line on either marker, run as a background Bash command, wakes the session once per stop. That is how this session watched both agents on 2026-11-20 without messaging them.

On 2026-11-22 the same watch ran overnight against the Codex pump task. Two things it met:
- A background watcher does not survive the Claude Code process restarting. The session came back with a "stopped" task notification and a different scratchpad path (`…-claude-spares-spare-…` before, `…-Users-derekbredensteiner-Developer-homesodamachine…` after); the old scratchpad's files were still on disk.
- Whether Derek is at the Mac can be read without asking: `ioreg -c IOHIDSystem` gives `HIDIdleTime` in nanoseconds, and `pmset -g assertions` names the device behind the last `UserIsActive` (the internal keyboard and trackpad when it is him). He was driving the Codex task himself at 02:06 and 02:48 that night, after saying he was going to sleep.
