---
name: diagnosing-slow-agents
description: "Where to measure slow Claude, Codex, OpenCode, and Antigravity runs on this 8 GB Apple M3 (raw rollout/transcript timings, hook logs, and swap/memory pressure)"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

When Derek asks why agents are taking so long, measure from the raw logs; exported dialogue transcripts carry no timings.

- **Machine memory and swap (8 GB Apple M3):** Check `sysctl vm.swapusage`, `vm_stat` (compressor pages, swapins), and `top -l 1 -o mem -stats pid,command,mem,cmprs`. High swap pressure slows every build and tool call dramatically ([[disk-on-this-mac]]).
- **Codex rollouts:** `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl` (archived in `~/.codex/archived_sessions/`; local history in `~/.codex/thread_history_1.sqlite`). Subagents are separate files whose `session_meta` has `forked_from_id` / `agent_nickname`. `event_msg` → `item_completed` with `CommandExecution` carries `started_at_ms` / `completed_at_ms`, `exit_code` (`130`/`143` = interrupted/TERM, `137` = KILL), and the command; `Reasoning` items give model time, `ContextCompaction` gives compaction time, and `token_usage_record` gives per-response tokens. Background jobs outlive their tool call, so take the union of command intervals across threads for machine-wide concurrency.
- **Claude transcripts:** `~/.claude/projects/<project>/<session>.jsonl`. Time a call from its `tool_use` timestamp to its `tool_result`. Hook runs record `durationMs` only when the hook prints output.
- **Antigravity transcripts:** `~/.gemini/antigravity/brain/<id>/.system_generated/logs/transcript_full.jsonl` (UTC `created_at` per step, token counts on `PLANNER_RESPONSE`; see [[antigravity-desktop-setup]]).
- **Hook and bridge logs:**
  - Shared guardrail hooks: `~/.local/state/harness/hooks/logs/*.jsonl` (one status line per hook run).
  - OpenCode hooks bridge: `~/.local/state/harness/opencode-hooks/bridge.jsonl`.
  - Antigravity hooks bridge: `~/.local/state/harness/antigravity-hooks/bridge.jsonl`.

Related: [[disk-on-this-mac]], [[codex-rollout-shows-the-work]], [[antigravity-desktop-setup]], [[turn-end-markers]].
