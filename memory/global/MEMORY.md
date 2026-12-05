# Global Memory

Public, cross-project facts about Derek's Mac, tools, and agent harnesses.
Notes live beside this index in `~/Developer/harness/memory/global/`. See [`../../rules/memory.md`](../../rules/memory.md) for write and commit-provenance rules.

- [Antigravity operational quirks](antigravity-desktop-setup.md) — setup in `antigravity/README.md`; hidden-project JSON fix, Open panel, hook tool names, `conversation_summaries.db` queries, `browse` vs built-in browser
- [Apps launched from a Claude shell](apps-launched-from-claude-shell.md) — `open -a Codex` from a Claude shell leaks `CLAUDECODE` into every Codex agent; use the Dock or `env -i`
- [Archived transcripts in iCloud](archived-transcripts-in-icloud.md) — Claude, Codex, and Antigravity iCloud symlinks; reads trigger downloads and `exists` hides dataless files; Codex's local sqlite history avoids rollouts
- [Codex photo compaction loop](codex-photo-compaction-loop.md) — `/etc/codex/requirements.toml` pins `compaction_image_budget=true` over Codex Desktop; `logs_2.sqlite` telemetry and streaming huge rollouts
- [Codex rollout shows the work](codex-rollout-shows-the-work.md) — `jsonl2md export-codex-session` is dialogue only and omits attachment messages; raw rollouts hold tool calls, peer messages, and attachments
- [Cron check-ins can miss](cron-checkins-can-miss.md) — a session-only `CronCreate` one-shot can silently never fire in Claude Desktop
- [Derek's words glossary](derek-words-glossary.md) — draft Claude Doc of his loaded words with exact quotes and corpus-extraction recipe
- [Diagnosing slow agents](diagnosing-slow-agents.md) — measure from raw Claude/Codex/Antigravity transcripts, `~/.local/state/harness/hooks/logs/`, and 8 GB M3 memory/swap
- [Disk on this Mac](disk-on-this-mac.md) — 8 GB M3 swap ceiling, `df` vs `du` vs APFS clones/iCloud/TCC, Spotlight/Cowork VM state, `atime` quirk, safe cleanup targets
- [Fable 5.2 on this project](fable-reads-derek-literally.md) — Derek's Nov 15 observations on Fable 5.2 plus active `CLAUDE_CODE_SUBAGENT_MODEL=opus` and Claude Code settings/usage facts
- [find/grep are wrappers](shell-find-grep-are-wrappers.md) — `find` is `bfs`; `set -e` is a no-op; zsh doesn't split `$VAR`; `${VAR}:path`; `git grep -E` has no `\b`
- [Harness eval rig](harness-eval-rig.md) — `~/Developer/harness-eval/` location, OpenCode/Tinker/Antigravity CLI flags, Side tabs UI preference, isolation/disk rules; Nov 25–28 eval logs in git history
- [Headless agent checks](headless-agent-checks.md) — `claude -p` not logged in; `claude mcp get` works without auth; Codex CLI path and `codex exec --json`
- [Inline mock-ups in Claude desktop](inline-mockups-in-claude-desktop.md) — `mcp__visualize__show_widget` takes typed HTML text, host styling/CSP, local preview caveats
- [Mac Bluetooth tools](mac-bluetooth-tools.md) — a CoreBluetooth binary from a Claude shell dies in TCC; bundle as an ad-hoc-signed `.app`
- [OpenCode API returns keys](opencode-api-returns-keys.md) — `opencode-cli api model.list` puts each provider's key in `settings.apiKey`; print ids and variant ids only
- [OpenCode Desktop is patched](opencode-desktop-patched.md) — ad-hoc-signed 2.4.2 with Archive in Side tabs menus; restore original before updating
- [Prime means the logo](amazon-prime-logo-check.md) — "FREE delivery for Prime members" isn't Prime; verify `✓prime` logo or `#desktop_buybox i.a-icon-prime`
- [Queued messages wait for the turn](queued-messages-wait-for-turn.md) — Claude Desktop linked-session messages wait for turn end; `stop_session` only on sessions you started
- [Relay send to Codex](relay-send-to-codex.md) — `jsonl2md send` `--force-relay` on `no-client-found`; `Errno 61` computer-use fallback; `export-codex-session --tail`
- [Remote Control photos arrive late](remote-control-photos-arrive-late.md) — photos can arrive minutes after text in `/private/tmp/claude-501/.../images/`
- [Rust on this Mac](rust-on-this-mac.md) — Homebrew rustup at `/opt/homebrew/opt/rustup/bin` (off PATH), brew cmake, 104-byte Unix socket limit
- [Scheduled-run effort](scheduled-run-effort.md) — Claude Desktop scheduled tasks store no effort; CLI resolution order lands on `medium` for Opus 5.5
- [Scratchpad wiped on reboot](scratchpad-wiped-on-reboot.md) — `/private/tmp/claude-501/` empties on restart; git branches survive in `.git`
- [Session title changes mid-session](session-title-changes-mid-session.md) — Derek can name a session while it runs; run `jsonl2md whoami` before commit trailers
- [Side projects in iCloud Archive](side-projects-in-icloud-archive.md) — non-soda folders moved to `iCloud Drive/Archive/`; `tscircuit-forks` stays local
- [Subagent one-hour cache is on](subagent-one-hour-cache-on.md) — `subagentPromptCacheTtl: "1h"` in `~/.claude/settings.json` since 2026-11-22 as a trial
- [Subagent waiting mechanics](subagent-waiting.md) — background subagent commands survive reply and wake when done (except lead's first turn); 180 s cut-off and Bun binary inspection
- [Tracing provenance in transcripts](tracing-provenance-in-transcripts.md) — commits quote Derek only since 2026-10-03; Claude/Codex transcripts, sqlite, and Apr–May exports
- [Turn-end markers](turn-end-markers.md) — Claude `end_turn` + `stop_hook_summary`, Codex `task_complete`, macOS `HIDIdleTime`
- [USB boards on this Mac](usb-boards-on-this-mac.md) — `system_profiler SPUSBDataType` is empty; use `SPUSBHostDataType` and `ioreg` `Port-USB-C`
- [Wait loops that match themselves](pgrep-wait-matches-itself.md) — `until ! pgrep -f X` from a Claude shell never ends; `sleep >= 25s` blocked; 180 s cut-off on 5 m cache
- [Web research routes](web-research-routes.md) — WebSearch/WebFetch have no hook; Google/AliExpress/Amazon/YouTube/PDF/Shopify/LCSC/JLCPCB browser & `gh` recipes
- [What a session loaded](what-a-session-loaded.md) — Claude transcripts record `CLAUDE.md`/`MEMORY.md`, system prompt, model, effort; Derek's 2026-09-28 memory reset
- [Which Chrome is connected](chrome-check-which-browser.md) — in Claude in Chrome, closed Mac Chrome silently falls back to the Windows work laptop; check `list_connected_browsers`
