# Antigravity

Google's Antigravity (the desktop app and the `agy` CLI) set up to work the way Claude Code and
Codex do on this Mac: it reads and writes anywhere without asking, it loads the shared memory
conventions, it runs the same Claude Code hooks, it has the geometry server pointed at the repo,
it drives Derek's Chrome, and it exposes the `relay` skill.

Everything global below is linked into `~/.gemini/config/` by `../install.sh`, which the app and
the CLI both read. Project-specific `MEMORY.md` loading lives in each project's
`.agents/rules/memory-index.md` so one project's memory index stays scoped to that workspace.

| File here | Linked as | What it does |
| --- | --- | --- |
| `hooks.json` | `~/.gemini/config/hooks.json` | runs `claude-hooks.py` at Antigravity's hook points |
| `claude-hooks.py` | | runs Claude Code's command hooks, from `~/.claude/settings.json` and the project's `.claude/settings.json` |
| `rules/memory-notes.md` | `~/.gemini/config/rules/memory-notes.md` | always on: `../opencode/memory.md`, how the shared memory works |
| `rules/chrome.md` | `~/.gemini/config/rules/chrome.md` | always on: how to treat Derek's Chrome |
| `rules/visuals.md` | `~/.gemini/config/rules/visuals.md` | always on: `../visuals.md` plus Antigravity inline embed and gallery-artifact delivery |
| `mcp_config.json` | `~/.gemini/config/mcp_config.json` | the `hsm` geometry server (`--root ~/Developer/homesodamachine`) and `browse` for Derek's Chrome |
| `../codex/skills/relay` | `~/.gemini/config/skills/relay` | cross-runtime transcript export and peer relay skill |

The app reads `hooks.json` and `mcp_config.json` when it starts; rules and skills load live.

## Permissions

Set in the app (Settings > General > Permissions) and kept in `~/.gemini/config/config.json`:
This computer is **Turbo** ("Run all commands without restrictions"), the terminal sandbox is off,
files outside the project are allowed, and Advanced > Tool permissions > File access rules allow
reads and writes of `*`. Claude Code here runs with permissions bypassed and Codex with full access.
Turbo also runs tool-server calls without asking.

A message sent while the agent works goes in at its next model call, as in Claude Code: the app's
Settings > General > Input Box > Queued messages is **Send Immediately**
(`queuedMessageDeliveryStrategy: MESSAGE_DELIVERY_STRATEGY_NEXT_INVOCATION` in `config.json`), and the
CLI's `queuedMessages` is `send-immediately` in `~/.gemini/antigravity-cli/settings.json`. Google's settings
page gives Alt+M to send one message the other way (queued for the turn's end); the stop button
interrupts.

## Chrome

`browse` drives Derek's own Chrome on this Mac, with his sign-ins, through the browse extension
already paired there. `rules/chrome.md` has the agent open its own tab (`tabs` `action: "new"` or
`execute` `page.goto(url)`) when opening a page for him, and says what stays his to do.
Antigravity's own browser is a different thing: on a personal account it runs in the app's side
panel, with none of his sign-ins, and a Gemini Flash helper drives it. Google's `/browser` route
to Chrome works only in the CLI and on business accounts.

Hooks see a `browse` call as `call_mcp_tool`, with `ServerName`, `ToolName` and `Arguments`. The
bridge passes it on under that name, and no Claude Code hook matches it.

## Hook events

| Claude Code event | Antigravity point | What carries over |
| --- | --- | --- |
| `PreToolUse` | `PreToolUse` | a deny or an ask, with the hook's reason |
| `PostToolUse` | `PostToolUse`, delivered at the next `PreInvocation` | a block reason or added context, as a system message before the model's next call |
| `UserPromptSubmit` | `PreInvocation`, on a new user turn of a root session | added context as a system message; a block stops the turn |
| `Stop` | `Stop`, on a root session ending with `NO_TOOL_CALL` | a block sends the model back with the reason (at most five times a turn) |

Antigravity's `PostToolUse` takes no answer, which is why its messages wait in a file-locked queue
for the next model call. Each hook gets Claude Code's JSON on stdin: `session_id` (the root
conversation id, walked through `conversation_summaries.db` so subagents share once-per-session
markers and skip `UserPromptSubmit`/`Stop`), `transcript_path`, `cwd`, `hook_event_name`, and for
a tool call `tool_name` and `tool_input` in Claude Code's names (`run_command` → `Bash`,
`write_file` → `Write`, `edit_file` → `Edit`, `read_file` → `Read`, with `~` expanded).
`transcript_path` names a file under `~/.local/state/antigravity-claude-hooks/transcripts/` holding
the turn's last reply in Claude Code's record shape stamped with the current UTC time so the Stop
hook's freshness check reads it immediately.

`~/.local/state/antigravity-claude-hooks/bridge.jsonl` gets one line for each hook run that decided
something or failed. A failure inside the bridge allows the call and is logged there.

Not carried: `SessionStart` (the repo's own exits at once on this Mac), `updatedInput`,
`continue: false`, and hooks of a type other than `command`.
