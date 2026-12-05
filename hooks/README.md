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
| `block-branch.sh` | before Bash | Denies starting or publishing a git branch in an ambient shared worktree. |
| `block-task-sleep-poll.sh` | before Bash | Denies sleeping on a background task's own output file. |

Once-per-session markers live under `${XDG_STATE_HOME:-$HOME/.local/state}/harness/hooks/state`.
