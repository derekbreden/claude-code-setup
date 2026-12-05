---
name: scheduled-run-effort
description: "Scheduled tasks store no effort; a run starts with none and the CLI resolves it from env/settings, landing on medium for Opus 5.5"
metadata:
  node_type: memory
  type: reference
  originSessionId: e515c559-3990-4d6c-b766-13a20fe680d1
  modified: 2026-10-31T02:10:33.917Z
---

Checked 2026-10-30 against the desktop app's bundle and its Claude Code 2.1.309 CLI.

A scheduled task's record (`scheduled-tasks.json` under `~/Library/Application Support/Claude/claude-code-sessions/…`, written by the app's createScheduledTask) holds model, permissionMode, cwd and useWorktree. It has no effort field. A run starts with no `--effort` (its session record says `effortInherited: true`), so the CLI resolves the effort itself, in this order:

1. `CLAUDE_CODE_EFFORT_LEVEL`, from the environment or a settings `env` block. It accepts max and overrides `/effort` and picker changes ("Not applied: … overrides effort this session").
2. `modelSettings.<model>.effortLevel`.
3. A project or local `effortLevel`.
4. A user-level `effortLevel`, which counts only for models up to claude-opus-5. Derek's `~/.claude/settings.json` has `effortLevel: "low"`, which Opus 5.5 skips.
5. The model default, which is medium for Opus 5.5.

A settings `effortLevel` accepts low, medium, high or xhigh, never max. The composer ranks a settings effort above the effort it remembers from Derek's picks, so a settings effortLevel also becomes the starting effort of new interactive sessions in that scope.

Interactive sessions get `--effort=<picker>` on the CLI command line. `set_session_effort` acts from a session's next turn and is refused on the calling session. Each transcript line records `"effort"` for its turn.
