# hooks

Shared guardrail hooks configured in `~/.claude/settings.json` (whose `hooks`
section is mirrored in [`examples/settings.json`](examples/settings.json)).
Claude Code runs them natively; Codex runs them through
[`../codex/hooks-bridge.py`](../codex/README.md); OpenCode runs them through
[`../opencode/hooks-bridge`](../opencode/README.md); Antigravity runs them
through [`../antigravity/hooks-bridge.py`](../antigravity/README.md).
Each script's header describes how it works.

| Hook | Runs on | Does |
| --- | --- | --- |
| `warn-elevation-write.sh` | before a write | Bounces the first write per session to `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `calibration/`, `harness/{rules,codex,antigravity/rules}/`, `.agents/rules/`, or `~/.gemini/config/rules/`, naming `git why` and `~/Developer/harness/calibration/Principle.md`. |
| `block-memory-write.sh` | before a write | Bounces the first memory write per session (under `~/.claude/projects/*/memory/` or `~/Developer/harness/memory/`) to `~/Developer/harness/calibration/principle/Memory.md`. |
| `block-branch.sh` | before Bash | Denies starting or publishing a git branch in an ambient shared worktree. |
| `block-task-sleep-poll.sh` | before Bash | Denies sleeping on a background task's own output file. |
| `block-effort-estimate.sh` | Stop | Blocks an estimate of how long the assistant's own work will take in the final message (regex, then Opus 5.5 at low effort). |
| `block-residue.sh` | after a write | Notes justification, defense, or decision narrative in repo prose (regex, Haiku, then Opus; skips `calibration/`, memory, and Antigravity artifacts). |

`_last_assistant_text.py` reads the final message for the Stop hook. Model-calling
hooks read `~/.claude/anthropic_api_key` and write diagnostic logs and once-per-session
markers under `${XDG_STATE_HOME:-$HOME/.local/state}/harness/hooks/{logs,state}`.
