---
name: harness-eval-rig
description: "Location and operational facts for the ~/Developer/harness-eval rig, OpenCode/Tinker/Antigravity CLI flags, and eval isolation/disk rules; Nov 25–28 eval logs and Reports 1–10 live in git history"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

The cross-harness evaluation rig lives outside any git repo at `~/Developer/harness-eval/` (`kit/`, `reports/`, `scenarios/`). Its Nov 25–28 run records are archived in `iCloud Drive/Archive/Developer/harness-eval/`; fixtures and kept run copies were cleared on 2026-12-01 for disk space. Full Nov 25–28 eval logs, model comparisons, and published Claude artifact URLs (Reports 1–10) live in git history (commits `042c48f` and `3bfe41d`, retired files `harness-three-way-eval-in-flight.md` and `third-harness-27b-in-flight.md`).

### CLI, API, and UI facts not in `opencode/README.md` or `antigravity/README.md`

- **OpenCode headless CLI:** `/Applications/OpenCode.app/Contents/Resources/opencode-cli --standalone run --auto --format json --model <provider/model>` with `XDG_CONFIG_HOME`, `XDG_DATA_HOME`, and `XDG_STATE_HOME` pointed at an isolated directory. Pass `--session <id>` for a follow-up turn. Without `--auto`, permission asks fail. `DESKTOP=1` runs against the live app service (`opencode run` without `--standalone` or XDG overrides) so sessions appear in OpenCode Desktop.
- **OpenCode Desktop sidebar layout:** Derek prefers **Side tabs** (Settings → Preferences → Interface layout → Side tabs; sidebar View options: Group by None, Sort by Created, Show Recent sessions on, Server labels on), not Inbox (which splits running chats into a separate Working section).
- **API keys & billing:** OpenCode reads Claude from `~/.claude/anthropic_api_key` and Thinking Machines (Tinker, `tinker.thinkingmachines.ai`) from `~/.config/opencode/tinker_api_key` via `{file:...}` in `~/.config/opencode/opencode.jsonc`; `OPENAI_API_KEY` lives in `~/.zshrc`. OpenCode estimates Tinker cache-write tokens at $0, whereas Tinker bills them as uncached input ($0.15/M in, $0.015/M cached, $0.50/M out).
- **Antigravity CLI (`agy`):** installed at `~/.local/bin/agy`, signed in via Google OAuth (Google AI Pro, Keychain). `agy models` tops out at `gemini-4-neon-xhigh` (no `max`). `agy -p --dangerously-skip-permissions` fires `.agents/hooks.json` (`{"<name>": {"PreToolUse": [...]}}`); `--settings` accepts session-only JSON; `@/abs/path.png` attaches an image. Isolate `~/.gemini/config/` before future `agy` eval runs so Derek's global rules, hooks bridge, and `browse` MCP do not leak into test copies.

### Isolation and disk rules for re-running evals

- Every HSM test copy must isolate `HSM_WORKSPACE`, `HSM_STORE`, git push/fetch (local bare origin via `GIT_SSH_COMMAND`), site object uploads/reads (`kit/site/standin.py`), `gh`, `browse` / web tools (block `homesodamachine.com`, `github.com/derekbreden`, `api.github.com`), API key files/env vars, and printer/bench commands.
- Cloned `tools/hsm/target` directories keep Cargo absolute dep-file paths pointing at the real checkout; `kit/prepare_copy.py` strips them so edits in the copy recompile.
- On this 8 GB Mac ([[disk-on-this-mac]]), run at most one heavy CAD eval at a time, keep a free-disk floor, and delete run copies and fixtures as soon as records and screenshots are captured.

Related: [[antigravity-desktop-setup]], [[opencode-desktop-patched]], [[opencode-api-returns-keys]], [[disk-on-this-mac]].
