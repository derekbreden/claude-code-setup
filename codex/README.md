# Codex

OpenAI Codex (desktop app and CLI) wired to match Claude Code, OpenCode, and Antigravity
on this Mac: shared global rules and public global memory, live per-project `MEMORY.md`
injection, shared guardrail hooks via `hooks-bridge.py`, Ultra review guidance, and the
`relay` skill.

Everything global below is linked or rendered into `~/.codex/` by [`../install.sh`](../install.sh).

| File here | Reaches Codex as | What it does |
| --- | --- | --- |
| `AGENTS.extra.md` | concatenated with `../rules/` and `../memory/global/MEMORY.md` into `~/.codex/AGENTS.md` | Codex-specific guidance (inline HTML visualizations, Ultra review, project memory pointer) |
| `ultra-review.md` | `~/.codex/ultra-review.md` | independent-review rubric read when Ultra enables proactive delegation |
| `hooks.json` | `~/.codex/hooks.json` | invokes `hooks-bridge.py` on `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, and `Stop` |
| `hooks-bridge.py` | | injects tracked project `MEMORY.md` on `SessionStart` and runs shared command hooks from `~/.claude/settings.json` and `<project>/.claude/settings.json` |
| `../skills/relay` | `~/.codex/skills/relay` | cross-runtime transcript export and peer relay skill |

## Hook trust

Codex requires command hooks in `~/.codex/hooks.json` to be trusted once before they run.
Open **Settings → Hooks** in Codex Desktop (`⌘,`) — or `/hooks` in the Codex CLI — and
approve the five `hooks-bridge.py` entries. Codex prompts again whenever an approved hook
entry changes.

## Hook events

| Shared hook event | Codex event | What carries over |
| --- | --- | --- |
| `SessionStart` | `SessionStart` | injects `~/Developer/harness/memory/projects/<project>/MEMORY.md` for tracked repos under `~/Developer/<project>`, plus any shared `SessionStart` hook context (`additionalContextLimit: 32768`) |
| `UserPromptSubmit` | `UserPromptSubmit` | added context or a prompt block on root sessions; resets the per-session Stop block counter |
| `PreToolUse` | `PreToolUse` | deny with reason (`ask` also maps to `deny`) and any added context; empty stdout on allow |
| `PostToolUse` | `PostToolUse` | block reasons and added context returned as `PostToolUse` `additionalContext` |
| `Stop` | `Stop` | writes `last_assistant_message` (or newest rollout assistant text) to a fresh 1-line Claude-format JSONL and returns `decision: "block"` up to five times per turn |

Tool normalization for `PreToolUse` and `PostToolUse`:

- `Bash`, `exec_command`, `shell_command`, `shell`, `local_shell` → `Bash` (`tool_input.command`, prepending `cd <workdir> &&` when a differing `workdir` is present).
- `apply_patch` → per-file `Write` (`Add File`), `Edit` (single-hunk `Update File` or `Delete File`), or `MultiEdit` (multi-hunk `Update File`), with relative paths resolved against `cwd` and `+` lines per hunk joined into `new_string`. Multi-file patches run hooks across every touched file; any deny rejects the patch and all `additionalContext` notes are collected.
- All other tools pass through unchanged.

State and logs live under `~/.local/state/harness/codex-hooks/` (`bridge.jsonl`,
`transcripts/`, `stop/`). Internal bridge errors fail open (empty stdout, exit 0) and
log to `bridge.jsonl`. Not carried: `updatedInput`, `continue: false`, `PreToolUse`
interactive `ask`, and non-`command` hooks.
