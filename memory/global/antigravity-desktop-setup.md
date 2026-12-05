---
name: antigravity-desktop-setup
description: "Antigravity (desktop app + agy CLI) operational quirks and conversation_summaries.db forensic queries; config and hook event table live in ~/Developer/harness/antigravity/README.md"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

Antigravity's global setup lives in `~/Developer/harness/antigravity/` and is linked into `~/.gemini/config/` by `~/Developer/harness/install.sh` (`hooks.json` running `hooks-bridge.py`, `mcp_config.json`, `skills/relay`, and `rules/{working-with-derek,commits-and-provenance,memory,global-memory,chrome}.md`). See `~/Developer/harness/antigravity/README.md` for permissions (Turbo, `*` reads/writes, Send Immediately + `Alt+M`), `browse` MCP, and the hook event mapping.

### Operational quirks

- **Restart required for servers/hooks:** Antigravity reads `hooks.json` and `mcp_config.json` only at launch (restart from the Dock after changing them); rules and skills load live.
- **Hidden project JSON bug:** Projects are files in `~/.gemini/config/projects/<uuid>.json`. A project saved there without appearing in the UI causes every later "Create Project" to fail with `Project with name ... already exists`; moving that file aside and recreating the project fixes it.
- **Folder picker (Open panel):** The app's Open panel ignores background clicks; picking a folder there requires full-screen computer-use control.
- **Actual hook tool names:** Antigravity's hook payloads use `read_file` (`Path`), `write_file` (`Path`, `Content`), `edit_file` (`Path`, `Target`, `Replacement`), `run_command` (`CommandLine`), and `call_mcp_tool` (`ServerName`, `ToolName`, `Arguments`) — not the documented `view_file` names. `hooks-bridge.py` normalizes them to Claude tool names.
- **`browse` vs built-in browser:** `browse` in `mcp_config.json` drives Derek's Chrome on this Mac (with his profile and sign-ins); Turbo runs MCP calls without asking. Antigravity's own built-in side-panel browser has no sign-ins and runs via a Flash subagent; Google's `/browser` Chrome route is CLI and business accounts only.

### Reading Antigravity transcripts and live sessions

- **Database:** `sqlite3 ~/.gemini/antigravity/conversation_summaries.db`, table `conversation_summaries`, stores `title`, `status`, `parent_conversation_id`, `nesting_depth` (`1` = subagent), `agent_name`, `last_user_input_time`, and `last_modified_time`.
- **Active sessions (invisible to Claude's session tools):**
  ```sql
  select title, status, datetime(last_modified_time, 'localtime')
  from conversation_summaries
  where last_modified_time > datetime('now', '-30 minutes');
  ```
  Running conversations have status `CASCADE_RUN_STATUS_RUNNING`. Check `git status` before editing shared files when Antigravity sessions may be active alongside Claude/Codex.
- **Transcripts:** `~/.gemini/antigravity/brain/<id>/.system_generated/logs/transcript_full.jsonl` (CLI: `~/.gemini/antigravity-cli/brain/<id>/...`). Each line is one step with UTC `created_at`: `USER_INPUT` (Derek's words inside `<USER_REQUEST>`), `PLANNER_RESPONSE` (`content`, `thinking`, `tool_calls` as Python-repr, token counts — the final reply is the last one with content), and `GENERIC` (tool results; `error` holds hook denials).
- **Commits:** Derek can rename conversations, so a commit's `Session:` trailer may show an older title than the sidebar. List Antigravity commits with `git log --format='%h|%(trailers:key=Model,valueonly)|%s' | grep Antigravity`.

Related: [[harness-eval-rig]], [[opencode-desktop-patched]], [[opencode-api-returns-keys]], [[shell-find-grep-are-wrappers]].
