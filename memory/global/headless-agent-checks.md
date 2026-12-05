---
name: headless-agent-checks
description: "Proving a fresh Claude Code or Codex session sees an MCP tool — `claude -p` is not logged in here (2026-10-31), `claude mcp get` needs no auth; `codex exec --json` is logged in and its events show tool vs shell use"
metadata:
  node_type: memory
  type: reference
  originSessionId: d27a1131-4b28-48a5-9d4e-9354025b91ea
  modified: 2026-10-31T17:33:57.908Z
---

**Claude Code CLI:** `~/.local/bin/claude -p …` answers "Not logged in · Please run /login" (2026-10-31). The desktop app's bundled claude answers "OAuth session expired". What works without auth: run `claude mcp get <name>` or `claude mcp list` from a checkout. It reads that checkout's `.mcp.json`, starts the server, handshakes, and prints "Project config … ✓ Connected". It does not show a model calling the tool.

**Codex CLI:** the binary is `/Applications/Codex.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`, which is not on PATH. It is logged in with ChatGPT. Run `codex exec --json -s read-only -C <dir> "<prompt>" < /dev/null` and look at the `item.completed` events:
- `mcp_tool_call` gives server, tool, arguments and result.
- `command_execution` is shell use.
- A run with none of the latter answered without a shell.

About 40 s for an hsm_gap on a cold machine scene. `codex mcp list` shows the servers configured in `~/.codex/config.toml`. Codex starts MCP servers with cwd = the `-C` dir and a filtered env (PATH has ~/.local/bin).

Related: [[relay-send-to-codex]], [[codex-rollout-shows-the-work]].
