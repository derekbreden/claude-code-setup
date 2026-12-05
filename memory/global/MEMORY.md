# Global Memory

Public, cross-project facts about Derek's Mac, tools, and agent harnesses.
Notes live beside this index in `~/Developer/harness/memory/global/`. See [`../../rules/memory.md`](../../rules/memory.md) for write and commit-provenance rules.

- [Antigravity set up like the others](antigravity-desktop-setup.md) — Turbo, * reads/writes, shared memory rules, Claude hooks bridge, hsm and browse (his Chrome); servers need an app restart; the hidden-project fix
- [Apps launched from a Claude shell](apps-launched-from-claude-shell.md) — `open -a Codex` from a Claude shell leaks CLAUDECODE into every Codex agent; use the Dock
- [Archived transcripts in iCloud](archived-transcripts-in-icloud.md) — iCloud symlinks; a read downloads them and `exists` hides it; Codex's local sqlite history instead
- [Ask in his terms](ask-in-his-terms.md) — questions name what he sees or prints, never internals
- [AskUserQuestion prompt UI](askuserquestion-prompt-ui.md) — can't be scrolled, hides context
- [Check history before calling it open](check-history-before-calling-open.md) — `git log -S` an "open"/TBD item first
- [Codex photo compaction loop](codex-photo-compaction-loop.md) — attached photos survive every Codex compaction
- [Codex rollout shows the work](codex-rollout-shows-the-work.md) — export-codex-session is dialogue only
- [Cron check-ins can miss](cron-checkins-can-miss.md) — a session-only CronCreate one-shot never fired though the session sat idle
- [Derek's words glossary](derek-words-glossary.md) — draft Claude Doc of his loaded words with exact quotes
- [Diagnosing slow agents](diagnosing-slow-agents.md) — measure from raw logs and Mac memory; lock-bypass pileups
- [Disk on this Mac](disk-on-this-mac.md) — free disk is the swap ceiling; what was swept and kept; df not du
- [Fable 5.2 on this project](fable-reads-derek-literally.md) — Derek's words on how Fable read his asks
- [find/grep are wrappers](shell-find-grep-are-wrappers.md) — `find` is bfs; `set -e` is a no-op; zsh doesn't split `$VAR`
- [Fix small broken things](fix-small-broken-things.md) — stale wording, bindings, aliases: fix and push in the same turn
- [Headless agent checks](headless-agent-checks.md) — `claude -p` not logged in; `claude mcp get` works without auth
- [How a subagent can wait](subagent-waiting.md) — 2026-11-22 tests: a background subagent's command survives its reply
- [Inline mock-ups in Claude desktop](inline-mockups-in-claude-desktop.md) — show_widget takes typed code
- [Mac Bluetooth tools](mac-bluetooth-tools.md) — a CoreBluetooth tool from this shell dies in TCC
- [Nobody holds for anybody](nobody-holds-for-anybody.md) — sessions whose work meets in one part don't wait on each other or ask Derek to order them; a slice is not a print
- [OpenCode API returns keys](opencode-api-returns-keys.md) — `opencode api model.list` puts each provider's key in settings.apiKey; print ids and variant ids only
- [OpenCode Desktop is patched](opencode-desktop-patched.md) — ad-hoc-signed 2.4.2 with Archive in the Side tabs menus
- [Pick the metric yourself](pick-the-metric-yourself.md) — Derek won't choose metrics
- [Prime means the logo](amazon-prime-logo-check.md) — "FREE delivery for Prime members" isn't Prime
- [Questions are not instructions](questions-are-not-instructions.md) — when Derek asks, explain; don't relay his question as an order; ask before a change
- [Queued messages wait for the turn](queued-messages-wait-for-turn.md) — a message to a mid-turn session waits for the turn's end; stop_session lets it run next
- [Re-recommend when findings change](re-recommend-when-findings-change.md) — a finding that changes what he sees
- [Relay send to Codex](relay-send-to-codex.md) — `--force-relay` on no-client-found
- [Remote Control photos arrive late](remote-control-photos-arrive-late.md) — photos can come minutes after his text
- [Rust on this Mac](rust-on-this-mac.md) — Homebrew rustup at /opt/homebrew/opt/rustup/bin, off PATH
- [Scheduled-run effort](scheduled-run-effort.md) — scheduled tasks store no effort
- [Scratchpad wiped on reboot](scratchpad-wiped-on-reboot.md) — /private/tmp empties on restart
- [Session title changes mid-session](session-title-changes-mid-session.md) — Derek can name a session while it runs
- [Side projects in iCloud Archive](side-projects-in-icloud-archive.md) — non-soda folders moved to iCloud Drive/Archive 2026-10-29
- [Subagent one-hour cache is on](subagent-one-hour-cache-on.md) — in ~/.claude/settings.json since 2026-11-22 as a trial
- [Third harness for a 27B model](third-harness-27b-in-flight.md) — his 2026-11-25 ask in his words
- [Three-way harness test](harness-three-way-eval-in-flight.md) — his ask to run Opus 5.5, Sonnet 5.5 and Inkling 2 Mini through scenarios in OpenCode; the rig in ~/Developer/harness-eval; how a test copy stays off the real remote and site; keys, prices
- [Tracing provenance in transcripts](tracing-provenance-in-transcripts.md) — commits quote Derek only since 2026-10-03
- [Turn-end markers](turn-end-markers.md) — Claude's `end_turn` + `stop_hook_summary`, Codex's `task_complete`
- [USB boards on this Mac](usb-boards-on-this-mac.md) — system_profiler shows no USB here
- [Wait loops that match themselves](pgrep-wait-matches-itself.md) — `until ! pgrep -f X` from a Claude shell never ends
- [Web research routes](web-research-routes.md) — WebSearch/WebFetch run with no hook; Google via a browser; gh for repos
- [What a session loaded](what-a-session-loaded.md) — transcripts record each session's CLAUDE.md/MEMORY.md, prompt, model
- [Which Chrome is connected](chrome-check-which-browser.md) — with Chrome closed on the Mac the tools act on the Windows work laptop; check osPlatform
