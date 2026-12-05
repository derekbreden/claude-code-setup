# Antigravity

Google's Antigravity (desktop app and `agy` CLI) wired to match Claude Code, Codex,
and OpenCode on this Mac: full local file/command access, shared global rules and
public global memory, shared guardrail hooks via `hooks-bridge.py`, Chrome control
through `browse`, and the `relay` skill. Project-specific MCP servers (such as
`homesodamachine`'s `hsm` geometry server) live in each repo's `.agents/plugins/`.

Everything global below is linked into `~/.gemini/config/` by [`../install.sh`](../install.sh).
Project-specific `MEMORY.md` loading lives in each project's `.agents/rules/memory-index.md`.

| File here | Linked as | What it does |
| --- | --- | --- |
| `hooks.json` | `~/.gemini/config/hooks.json` | runs `hooks-bridge.py` at Antigravity's hook points (`harness-hooks`) |
| `hooks-bridge.py` | | runs the shared command hooks from `~/.claude/settings.json` and `<project>/.claude/settings.json` |
| `rules/working-with-derek.md` | `~/.gemini/config/rules/working-with-derek.md` | always on: `../rules/working-with-derek.md` plus Antigravity `<agent-embed>` and `carousel` delivery |
| `rules/commits-and-provenance.md` | `~/.gemini/config/rules/commits-and-provenance.md` | always on: `../rules/commits-and-provenance.md` (trailers, provenance, `git why`) |
| `rules/memory.md` | `~/.gemini/config/rules/memory.md` | always on: `../rules/memory.md` (public memory layout & commit provenance) |
| `rules/global-memory.md` | `~/.gemini/config/rules/global-memory.md` | always on: `../memory/global/MEMORY.md` |
| `rules/chrome.md` | `~/.gemini/config/rules/chrome.md` | always on: `../rules/chrome.md` plus `browse` tool notes |
| `mcp_config.json` | `~/.gemini/config/mcp_config.json` | `browse` for Derek's Chrome |
| `../skills/relay` | `~/.gemini/config/skills/relay` | cross-runtime transcript export and peer relay skill |

The app reads `hooks.json` and `mcp_config.json` when it starts; rules and skills load live.

## Permissions

Set in the app (Settings > General > Permissions) and kept in `~/.gemini/config/config.json`:
**Turbo** ("Run all commands without restrictions"), terminal sandbox off, files
outside the project allowed, and Advanced > Tool permissions > File access rules
allow reads and writes of `*`. Turbo also runs MCP tool calls without asking.

Queued messages use **Send Immediately**
(`queuedMessageDeliveryStrategy: MESSAGE_DELIVERY_STRATEGY_NEXT_INVOCATION` in
`config.json`, and `queuedMessages: "send-immediately"` in
`~/.gemini/antigravity-cli/settings.json`); `Alt+M` queues a single message for
turn end.

## Chrome

`browse` drives Derek's Chrome on this Mac, with his profile and sign-ins, through
the paired extension. `rules/chrome.md` directs agents to open their own tab
(`tabs` `action: "new"` or `execute` `page.goto(url)`) and leave purchases, sends,
posts, deletions, and account changes to Derek.

## Hook events

| Shared hook event | Antigravity point | What carries over |
| --- | --- | --- |
| `PreToolUse` | `PreToolUse` | a deny or ask, with the hook's reason |
| `PostToolUse` | `PostToolUse`, delivered at the next `PreInvocation` | a block reason or added context, as a system message before the model's next call |
| `UserPromptSubmit` | `PreInvocation`, on a new user turn of a root session | added context as a system message; a block stops the turn |
| `Stop` | `Stop`, on a root session ending with `NO_TOOL_CALL` | a block sends the model back with the reason (at most five times a turn) |

`PostToolUse` takes no reply in Antigravity, so messages wait in a file-locked queue
for the next model call. Each hook receives JSON on stdin with `session_id` (the root
conversation id, walked via `conversation_summaries.db` so subagents share
once-per-session markers and skip `UserPromptSubmit`/`Stop`), `transcript_path`, `cwd`,
`hook_event_name`, and normalized tool names (`run_command` → `Bash`, `write_file` →
`Write`, `edit_file` → `Edit`/`MultiEdit`, `read_file` → `Read`, with `~` expanded).

State and logs live under `~/.local/state/harness/antigravity-hooks/` (`bridge.jsonl`,
`transcripts/`, `pending/`). A failure inside the bridge fails open and logs there.
Not carried: `SessionStart`, `updatedInput`, `continue: false`, and non-`command` hooks.
