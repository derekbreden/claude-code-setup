# harness

Derek's cross-harness agent setup for **Claude Code**, **Codex**, **OpenCode**, and **Antigravity** on macOS: shared global rules, public global and project memory, guardrail hooks and bridges across all four clients, four-runtime session relay (`jsonl2md`), cross-repo line-provenance tracking (`git-why`), universal calibration rooms, shared skills, and hourly iCloud transcript offloading. One [`install.sh`](install.sh) wires everything into all four clients.

| Folder | What it is | How it reaches the clients |
| --- | --- | --- |
| `rules/` | Canonical global rules (`working-with-derek.md`, `commits-and-provenance.md`, `memory.md`, `chrome.md`) | imported by `claude/CLAUDE.md` (`~/.claude/CLAUDE.md`), `antigravity/rules/` (`~/.gemini/config/rules/`), `~/.config/opencode/opencode.jsonc`, and rendered directly into `~/.codex/AGENTS.md` |
| `memory/` | Public global memory (`memory/global/`) and public project memory (`memory/projects/<project>/`); private repos like `biography` stay local outside `harness` | global index loaded by all four harnesses; public project indices loaded via Claude symlinks (`~/.claude/projects/<encoded-cwd>/memory`), Codex `SessionStart` hook, repo `opencode.jsonc`, and repo `.agents/rules/memory-index.md` |
| `calibration/` | Universal calibration rooms (`Principle.md`, `principle/{You,Framing,Memory,Provenance}.md`) | read by the global residue and memory hooks |
| `hooks/` | Shared guardrail hooks (`warn-elevation-write`, `block-memory-write`, `block-branch`, `block-task-sleep-poll`, `block-effort-estimate`, `block-residue`) | configured in `~/.claude/settings.json`, run natively by Claude Code and via `hooks-bridge` in Codex, OpenCode, and Antigravity |
| `skills/` | Cross-harness skills (`relay/`, `inline-mobile/`) | `relay` symlinked into `~/.codex/skills/`, `~/.config/opencode/skills/`, and `~/.gemini/config/skills/`; `inline-mobile` into `~/.agents/skills/` |
| `tools/git-why/` | Standalone Rust `git why` binary following Agent Trace `refs/notes/agent-trace` and `refs/notes/model` across rewrites and across repositories | built and installed to `~/.local/bin/git-why` by `install.sh` |
| `jsonl2md/` | Four-runtime session exporter (`claude`, `codex`, `opencode`, `antigravity`), `whoami` trailer helper, `board`/`send` relay, and Claude `/relay` + `/relay-send` commands (`SALON.md`) | symlinked at `~/.local/bin/jsonl2md`; `commands/*.md` into `~/.claude/commands/` |
| `claude/`, `codex/`, `opencode/`, `antigravity/` | Client adapters (`CLAUDE.md`, `AGENTS.extra.md` + `ultra-review.md` + `hooks-bridge.py`/`hooks.json`, OpenCode `hooks-bridge` / `shell-tools` / `inkling-thinking` plugins, Antigravity `hooks-bridge.py` + `hooks.json` + `mcp_config.json`) | registered by `install.sh` |
| `offload/` + `launchd/` | Moves archived Claude, Codex, and Antigravity transcripts into iCloud Drive behind symlinks and evicts local copies | hourly LaunchAgent rendered and loaded by `install.sh` |

## Install

```sh
./install.sh
```

Re-runnable. Updates every symlink, renders `~/.codex/AGENTS.md` from `rules/` + `memory/global/MEMORY.md` + `codex/AGENTS.extra.md`, links `~/.codex/hooks.json`, builds `~/.local/bin/git-why` when sources change, links `~/.local/bin/jsonl2md`, links public project memory directories, and reloads the transcript-offload LaunchAgent. Hand-curated `~/.claude/settings.json` (whose `hooks` section is mirrored in `hooks/examples/settings.json`) and `~/.config/opencode/opencode.jsonc` (mirrored in `opencode/examples/opencode.jsonc`) stay preserved.
