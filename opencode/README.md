# opencode

OpenCode adapter plugins and configuration giving OpenCode sessions the same shared
guardrail hooks, shell search tools, global rules, and memory used by Claude Code,
Codex, and Antigravity.

| File | What it is | How it reaches OpenCode |
| --- | --- | --- |
| `hooks-bridge/` | Plugin running the shared command hooks from `~/.claude/settings.json` and `<project>/.claude/settings.json` | symlinked into `~/.config/opencode/plugins/` by `install.sh` |
| `shell-tools/` | Plugin putting `shell-tools/bin/` first on `PATH` so `grep` and `find` match Claude Code's ignore-aware `ugrep`/`bfs` wrappers | symlinked into `~/.config/opencode/plugins/` by `install.sh` |
| `inkling-thinking/` | Plugin keeping Inkling 2 Mini's thinking blocks across steps | symlinked into `~/.config/opencode/plugins/` by `install.sh` |
| `desktop-archive/` | Patch to OpenCode Desktop putting Archive/Unarchive first in Side tabs menus and wiring the Home Archive button | `patch.py` writes a patched, re-signed `/Applications/OpenCode.app`, reapplied after updates (see its README) |
| `examples/opencode.jsonc` | Mirror of `~/.config/opencode/opencode.jsonc` (models, `rules/` + global `MEMORY.md` instructions, `chrome`/`browse` MCP, permission guards) | hand-curated in place and mirrored here |
| `../skills/relay` | Cross-runtime transcript export and peer relay skill | symlinked into `~/.config/opencode/skills/relay` by `install.sh` (`inline-mobile` is picked up automatically from `~/.agents/skills/`) |

A project loads its own memory index via an `instructions` entry in its `opencode.jsonc`
pointing to `~/Developer/harness/memory/projects/<project>/MEMORY.md`.

## Hook events

| Shared hook event | OpenCode point | What carries over |
| --- | --- | --- |
| `PreToolUse` | `tool` `execute.before`, then `permission` `evaluate` | a deny or ask; the reason becomes the tool error |
| `PostToolUse` | `tool` `execute.after` | added context or a block reason, appended to the tool result |
| `UserPromptSubmit` | `session` `prompt` | added context as a harness note ahead of the prompt; a block refuses the prompt |
| `Stop` | `session` `experimental.idle` | a block sent as a harness note so the turn continues |

State and logs live under `~/.local/state/harness/opencode-hooks/` (`bridge.jsonl`,
`transcripts/`). Not carried: `SessionStart`, `updatedInput`, `continue: false`,
non-`command` hooks, and OpenCode's `patch` tool.

## Shell tools, Inkling, Effort, Session title

- `shell-tools/bin/{grep,find}` forward to the ignore-aware `ugrep`/`bfs` built into
  `~/.local/bin/claude`, falling back to system commands if absent.
- `inkling-thinking/` adds a placeholder signature to Inkling 2 Mini's unsigned
  thinking blocks so OpenCode replays reasoning across turns.
- `opencode.jsonc` sets `output_config.effort: "max"` in each model's `body` so every
  request runs at max effort regardless of UI picker state.
- `jsonl2md whoami` reads `OPENCODE_SESSION_ID` from OpenCode's SQLite database for
  `Session:` and `Model:` commit trailers.
