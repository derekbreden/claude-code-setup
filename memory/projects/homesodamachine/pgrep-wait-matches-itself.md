---
name: pgrep-wait-matches-itself
description: "`until ! pgrep -f X` from a Claude Bash or Monitor call never ends: the waiting zsh -c carries X. Background subagents get foreground calls moved to the background at 180 s, so such waiters pile up"
metadata:
  node_type: memory
  type: reference
  originSessionId: 3d9657e5-1525-4bb3-a0df-033d6b544acc
  modified: 2026-11-22T19:41:53.539Z
---

Seen on 2026-11-22 in the pump-bench subagent `agent-ac034a040f8dcb4a0` of session `0c877174`
("Last pump bench experiments"). The record is that session's `subagents/` transcript.

- Claude's Bash and Monitor run a command as `zsh -c "<snapshot source> && <command>"`. So
  `pgrep -f "run.py exp1"` also matches the waiting shell and every other copy of the loop, and
  `until ! pgrep -f ...` never ends, even after the real process has exited. `kill -0 <pid>` and
  a line in the run's output file don't have this problem.
- A plain `sleep N` is blocked. The block message names Monitor or `run_in_background` and says
  not to chain shorter sleeps. In build 2.1.330 the block has no switch of its own: it is on
  whenever background tasks and their completion notices are on, and the switch Derek can reach,
  `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS`, removes `run_in_background` and Monitor with it.
- In a background subagent, a foreground Bash call is moved to the background after 180 s, even
  with a 600 s timeout. If its own timeout is shorter, it moves when that timeout hits. It keeps
  running and sends a task-notification when it ends. The cap applies to async subagents on a
  5-minute prompt cache, which is the default for everything outside the main conversation
  (`CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` unset). The main conversation runs on 1 h and has no
  cap. Derek has set neither.
- A main session that starts a run with `run_in_background` and ends its turn is woken when the
  run exits. This note first said a subagent's background commands are killed at its final
  response; a test later that day showed a background subagent's command surviving its reply,
  with the agent parked. [[subagent-waiting]] has the tests and what lifts the 180 s cap.
- An agent that starts a new waiter each turn piles them up. That day it had seven
  self-matching waiters, a Monitor among them, from 11:35 to 11:47 local, until it saw its own
  PIDs in `pgrep` and pkilled them.
- The pump subagent kept calling tools while it waited. Bash calls in one message run one after
  another. Batching identical bounded loops stretched one turn into an 11-minute wait during a
  30-minute bench sit, and each loop's exit was tied to the real event. A batch like that is
  pacing. A waiter whose exit can't come true is the stuck kind.

Related: [[cad-venv-runs-hide-from-pgrep]], [[diagnosing-slow-agents]], [[run-queue-duplicates]], [[turn-end-markers]]

Index line before its 2026-11-27 trim: `until ! pgrep -f X` from a Claude shell never ends; background subagents move foreground calls to the background at 180 s; batched identical waits are pacing
