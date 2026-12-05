---
name: pgrep-wait-matches-itself
description: "`until ! pgrep -f X` from Claude's Bash or Monitor matches its own zsh -c shell and never ends; plain sleep >= 25s is blocked; background subagent 180s cut-off on 5m cache"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

- **Self-matching `pgrep -f`:** Claude's Bash and Monitor run commands as `zsh -c "<snapshot source> && <command>"`, so `pgrep -f "run.py exp1"` matches the waiting shell itself and every copy of the loop. `until ! pgrep -f ...` never exits even after the real process ends. Wait on `kill -0 <pid>` or a line in the run's output file instead.
- **`sleep` block:** Claude Code blocks a leading `sleep N` from 25 s up and tells you to use Monitor or `run_in_background` rather than chaining shorter sleeps. In Claude Code 2.1.330 the block has no separate switch (`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` disables background tasks and Monitor together).
- **Background subagent 180 s cut-off:** Under the default 5-minute subagent prompt cache, a background subagent's foreground Bash call is moved to the background after 180 s even with a 600 s timeout, keeping running and sending a task notification when it finishes. Derek currently has `"subagentPromptCacheTtl": "1h"` enabled in `~/.claude/settings.json` as a trial, which removes that 180 s cut-off (see [[subagent-one-hour-cache-on]] and [[subagent-waiting]]).
- **Avoid stacking waiters:** Starting a new waiter each turn piles up stuck shells; if waiting synchronously, batch bounded checks tied to the real exit condition rather than spawning repeated unexitable loops.

Related: [[subagent-waiting]], [[subagent-one-hour-cache-on]], [[diagnosing-slow-agents]], [[turn-end-markers]].
