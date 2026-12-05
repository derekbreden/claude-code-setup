# Antigravity

Google's Antigravity (desktop app and `agy` CLI) wired to match Claude Code, Codex,
and OpenCode on this Mac: full local file/command access, shared global rules and
public global memory, Chrome control through `browse`, and the `relay` skill.
Project-specific MCP servers (such as `homesodamachine`'s `hsm` geometry server)
live in each repo's `.agents/plugins/`.

Everything global below is linked into `~/.gemini/config/` by [`../install.sh`](../install.sh).
Project-specific `MEMORY.md` loading lives in each project's `.agents/rules/memory-index.md`.

| File here | Linked as | What it does |
| --- | --- | --- |
| `rules/working-with-derek.md` | `~/.gemini/config/rules/working-with-derek.md` | always on: `../rules/working-with-derek.md` plus Antigravity `<agent-embed>` and gallery delivery |
| `rules/commits-and-provenance.md` | `~/.gemini/config/rules/commits-and-provenance.md` | always on: `../rules/commits-and-provenance.md` (trailers, provenance, `git why`) |
| `rules/memory.md` | `~/.gemini/config/rules/memory.md` | always on: `../rules/memory.md` (public memory layout & commit provenance) |
| `rules/global-memory.md` | `~/.gemini/config/rules/global-memory.md` | always on: `../memory/global/MEMORY.md` |
| `rules/chrome.md` | `~/.gemini/config/rules/chrome.md` | always on: `../rules/chrome.md` plus `browse` tool notes |
| `mcp_config.json` | `~/.gemini/config/mcp_config.json` | `browse` for Derek's Chrome |
| `../skills/relay` | `~/.gemini/config/skills/relay` | cross-runtime transcript export and peer relay skill |

The app reads `mcp_config.json` when it starts; rules and skills load live.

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

## Operational notes

- **Hidden project JSON bug:** Projects live in `~/.gemini/config/projects/<uuid>.json`.
  An unlisted project file blocks "Create Project" with `already exists` until moved
  aside.
- **`conversation_summaries.db`:** `~/.gemini/antigravity/conversation_summaries.db`
  holds `conversation_summaries` (`title`, `parent_conversation_id`,
  `nesting_depth`, `status`, `last_user_input_time`) and `conversations_fts`
  (a local FTS5 table indexing `title`, `workspace`, `project`, `user_body`, and
  `agent_body` for top-level conversations including archived ones; `chunk_index >= 0`
  holds text and `chunk_index = -1` holds `archived = 1`). Full transcripts live
  at `~/.gemini/antigravity/brain/<id>/.system_generated/logs/transcript_full.jsonl`
  (and `jsonl2md` / `transcript-index` fall back to `conversations_fts` when the
  JSONL is offloaded in iCloud).
- **`browse` MCP vs built-in side-panel browser:** Antigravity's built-in side-panel
  browser has no sign-ins; `/browser` Chrome routing is CLI and business accounts
  only.
