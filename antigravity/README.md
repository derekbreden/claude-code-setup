# Antigravity

Google's Antigravity (the desktop app and the `agy` CLI) set up to work the way Claude Code, Codex
and OpenCode do on this Mac: it reads and writes anywhere without asking, it loads the memory notes
the other harnesses share, it runs the same hooks, it has the geometry server, and it drives Derek's
Chrome.

Everything below is linked into `~/.gemini/config/`, which the app and the CLI both read.

| File here | Linked as | What it does |
| --- | --- | --- |
| `hooks.json` | `~/.gemini/config/hooks.json` | runs `claude-hooks.py` at Antigravity's hook points |
| `claude-hooks.py` | | runs Claude Code's command hooks, from `~/.claude/settings.json` and the project's `.claude/settings.json` |
| `rules/memory-notes.md` | `~/.gemini/config/rules/memory-notes.md` | always on: `../opencode/memory.md`, how the shared memory works |
| `rules/memory-index.md` | `~/.gemini/config/rules/memory-index.md` | always on: the project's `MEMORY.md`, inlined live from the Claude memory folder |
| `rules/chrome.md` | `~/.gemini/config/rules/chrome.md` | always on: how to treat Derek's Chrome |
| `mcp_config.json` | `~/.gemini/config/mcp_config.json` | the `hsm` geometry server, and `browse` for Derek's Chrome |

The app reads `hooks.json` and `mcp_config.json` when it starts; the rules load as they change.

## Permissions

Set in the app (Settings > General > Permissions) and kept in `~/.gemini/config/config.json`:
This computer is **Turbo** ("Run all commands without restrictions"), the terminal sandbox is off,
files outside the project are allowed, and Advanced > Tool permissions > File access rules allow
reads and writes of `*`. Claude Code here runs with permissions bypassed and Codex with full access.
Turbo also runs tool-server calls without asking, as OpenCode runs `browse`.

A message sent while the agent works goes in at its next model call, as in Claude Code: the app's
Settings > General > Input Box > Queued messages is **Send Immediately**
(`queuedMessageDeliveryStrategy: MESSAGE_DELIVERY_STRATEGY_NEXT_INVOCATION` in `config.json`), and the
CLI's `queuedMessages` is `send-immediately` in `~/.gemini/antigravity-cli/settings.json`. Google's settings
page gives Alt+M to send one message the other way (queued for the turn's end); the stop button
interrupts.

## Chrome

`browse` is the server OpenCode uses. It drives Derek's own Chrome on this Mac, with his sign-ins,
through the browse extension already paired there. `rules/chrome.md` has the agent use it when it
opens a page for him, and says what stays his to do. Antigravity's own browser is a different thing:
on a personal account it runs in the app's side panel, with none of his sign-ins, and a Gemini Flash
helper drives it. Google's `/browser` route to Chrome works only in the CLI and on business accounts.

Hooks see a `browse` call as `call_mcp_tool`, with `ServerName`, `ToolName` and `Arguments`. The
bridge passes it on under that name, and no Claude Code hook matches it.

## Hook events

| Claude Code event | Antigravity point | What carries over |
| --- | --- | --- |
| `PreToolUse` | `PreToolUse` | a deny or an ask, with the hook's reason |
| `PostToolUse` | `PostToolUse`, delivered at the next `PreInvocation` | a block reason or added context, as a system message before the model's next call |
| `UserPromptSubmit` | `PreInvocation`, when the user's latest message is new | added context as a system message; a block stops the turn |
| `Stop` | `Stop` | a block sends the model back with the reason (at most five times a turn) |

Antigravity's `PostToolUse` takes no answer, which is why its messages wait for the next model
call. Each hook gets Claude Code's JSON on stdin: `session_id` (the conversation id),
`transcript_path`, `cwd`, `hook_event_name`, and for a tool call `tool_name` and `tool_input` in
Claude Code's names: `run_command` is `Bash` with `command`; `write_file` is `Write` with
`file_path` and `content`; `edit_file` is `Edit` with `file_path`, `old_string` (Target) and
`new_string` (Replacement); `read_file` is `Read`. `transcript_path` names a file under
`~/.local/state/antigravity-claude-hooks/transcripts/` holding the turn's last reply in Claude
Code's record shape, written from Antigravity's own `transcript_full.jsonl`, which is what the Stop
hook reads.

`~/.local/state/antigravity-claude-hooks/bridge.jsonl` gets one line for each hook run that decided
something or failed. A failure inside the bridge allows the call and is logged there.

Not carried: `SessionStart` (the repo's own exits at once on this Mac), `updatedInput`,
`continue: false`, and hooks of a type other than `command`.

## Checked on 28 November

Headless (`agy -p`, Gemini 3.8 Flash): `agy mcp list` showed `hsm`; asked what the memory index says
about a vendor, it answered howdybrewer.com; asked to run `git checkout -b`, the bridge refused it
with block-branch.sh's message. Offline, a Markdown edit with a dated rename was caught by
block-residue.sh and its reading came back at the next `PreInvocation`; block-effort-estimate.sh
judged a real final reply and let it stop. The app listed both rules under Installed > Skills &
Rules as Global. With `browse` added, a headless Flash run opened Taig's lathe page in Chrome, read
its title and price, and closed its tab.
