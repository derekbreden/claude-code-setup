# Home Soda Machine

## What This Is

A home soda machine — a kitchen appliance that dispenses flavored carbonated water from a faucet. In the prototype, refrigerated carbonated water is provided by an external carbonator (Lillium, Brio). When flow is detected, peristaltic pumps inject flavoring through a parallel line. Two flavors, each primed and valve-locked for instant dispensing. The mixing happens in the user's glass, not before.

The prototype under the counter dispenses from a Lillium-class external carbonator. The integrated soda machine under development consolidates the carbonator into the same enclosure.

See `future/README.md` for where this is going and what done looks like, and `hardware/README.md` for the machine as it stands, subsystem by subsystem.

## Why This Exists

Pepsi and Coke will not sell bag-in-box syrup to home consumers without a business license. Pepsi does sell their own brand formulations as SodaStream-compatible syrup (1:20 ratio, sucralose, no sugar) to home consumers. Diet Mountain Dew syrup made by Pepsi is Diet Mountain Dew — not an off-brand approximation.

Dispensed through chilled carbonated water, the result is indistinguishable from the canned product, with equal or better carbonation and temperature. It is the same product, colder and fizzier than a can, on tap.

There is no machine on the market that gives a home user this experience — turn the handle, soda comes out. The alternatives are hauling cans from the store every week, or home carbonation products that carbonate warm water into bottles that go flat within hours. Despite enormous initial sales, very few people stick with home carbonation because warm water cannot hold carbonation — it is flat before it reaches your glass.

See `marketing/target-market.md` for details.

## Sourcing

Two things decide where a part comes from: lead time and volume. It ships from stock and arrives in days, and it is the high-volume part for its job, the one most people buy for that job today.

Amazon Prime is the default because a Prime listing usually has both. Any other store that has both is a source I'll like: a manufacturer's or distributor's own shop that ships the part from stock, such as FWS, Digi-Key, Mouser or the maker itself. On Amazon, a listing without the Prime logo doesn't count. Do not read it. Do not mention it.

Your MCP reaches my Chrome on this Mac, which is signed in to my Amazon. The Windows laptop is my work laptop. Never use its Chrome.

## History

Git keeps history. Code and docs in this repo describe current state. Don't write "was X, now Y" or decision narratives in current files. Don't defend the current choice against alternatives the reader hasn't asked about. The repo describes only what is.

## Publishing

Complete requested repository changes by committing and pushing to `main` without asking for separate confirmation.

## Project memory

Staged, not agreed: each note below is something an agent saved that is not in the repo. When you use one, ask why it isn't in the repo, and raise it with Derek: put it in the repo with his OK, or drop it.

- [HowdyBrewer blacklisted](vendor-howdybrewer-blacklisted.md) — never recommend howdybrewer.com
- [Lint footprint](lint-footprint.md) — geometry_lint on a shell quadrant: 1.4–1.9 GB RSS, 15–100 s
- [find/grep are wrappers](shell-find-grep-are-wrappers.md) — `find` is bfs; `set -e` is a no-op; zsh doesn't split `$VAR`
- [Viewer geometry probes](viewer-geometry-probes.md) — a hidden Browser pane reports 0×0 layout, so 3D raycasts miss
- [Check history before calling it open](check-history-before-calling-open.md) — `git log -S` an "open"/TBD item first
- [Meter aft shoulder in flight](meter-aft-shoulder-in-flight.md) — the Nov 15 corbel exchange, read two ways
- [Diagnosing slow agents](diagnosing-slow-agents.md) — measure from raw logs and Mac memory; lock-bypass pileups
- [Tracing provenance in transcripts](tracing-provenance-in-transcripts.md) — commits quote Derek only since 2026-10-03
- [What a session loaded](what-a-session-loaded.md) — transcripts record each session's CLAUDE.md/MEMORY.md, prompt, model
- [Thimble insertion step](thimble-insertion-step.md) — soda tube + TPU thimble go into the bare Westbrass at the bench
- [Finding recent purchases](finding-recent-purchases.md) — Gmail category:purchases + Amazon order history
- [Prime means the logo](amazon-prime-logo-check.md) — "FREE delivery for Prime members" isn't Prime
- [Relay send to Codex](relay-send-to-codex.md) — `--force-relay` on no-client-found
- [Trace a face to its cut](trace-a-face-to-its-cut.md) — replay a piece from a git-archive snapshot with a line tracer and per-shape classifier; facet census
- [Viz pages past 16 panels](viz-page-webgl-limit.md) — one WebGL context per 3D panel
- [USB boards on this Mac](usb-boards-on-this-mac.md) — system_profiler shows no USB here
- [Scratchpad wiped on reboot](scratchpad-wiped-on-reboot.md) — /private/tmp empties on restart
- [Board change from a worktree](board-change-from-worktree.md) — push.py refuses worktrees; render the fab set at the landed commit; JLCPCB parts API via fetch
- [Offset geometry breaks export](offset-geometry-breaks-export.md) — MakeOffset outlines pass isValid and gates but empty the STL; compare STL volumes
- [iOS tooling on this Mac](ios-simulator-not-ready.md) — Xcode 27.2 + iOS 27.2 & iPhone Duo simulators; physical iPhone/iPad on 27.2.1; Duo screenshot caveats
- [Web research routes](web-research-routes.md) — WebSearch/WebFetch run with no hook; Google via a browser; gh for repos
- [Defects before thickness](defects-before-thickness.md) — "slivers/defects" means visible bumps, smears, crescents
- [AskUserQuestion prompt UI](askuserquestion-prompt-ui.md) — can't be scrolled, hides context
- [Codex rollout shows the work](codex-rollout-shows-the-work.md) — export-codex-session is dialogue only
- [Publish lock can be held](publish-lock-can-be-held.md) — one script holding .cache/publish-now.lock parks every publish
- [Mac Bluetooth tools](mac-bluetooth-tools.md) — a CoreBluetooth tool from this shell dies in TCC
- [Upload port wipes builds](pio-upload-port-wipes-builds.md) — `PLATFORMIO_UPLOAD_PORT` or a platformio.ini edit empties .pio/build for every env
- [Archived transcripts in iCloud](archived-transcripts-in-icloud.md) — iCloud symlinks; a read downloads them and `exists` hides it; Codex's local sqlite history instead
- [Side projects in iCloud Archive](side-projects-in-icloud-archive.md) — non-soda folders moved to iCloud Drive/Archive 2026-10-29
- [iPad UI driver](ipad-ui-driver.md) — XCUITest from the shell on the bench iPad: rebuild-for-testing after app edits
- [Profiling a generator](profiling-a-generator.md) — macOS `sample` on the pid shows OCCT frames
- [Scheduled-run effort](scheduled-run-effort.md) — scheduled tasks store no effort
- [Rust on this Mac](rust-on-this-mac.md) — Homebrew rustup at /opt/homebrew/opt/rustup/bin, off PATH
- [Headless agent checks](headless-agent-checks.md) — `claude -p` not logged in; `claude mcp get` works without auth
- [cad-venv runs hide from pgrep](cad-venv-runs-hide-from-pgrep.md) — the venv's python re-execs as Python.app
- [Which Chrome is connected](chrome-check-which-browser.md) — with Chrome closed on the Mac the tools act on the Windows work laptop; check osPlatform
- [Scoring "more agents"](more-agents-goal.md) — the goal is in AGENTS.md ## Speed; how to score it from Codex rollouts
- [Disk on this Mac](disk-on-this-mac.md) — free disk is the swap ceiling; what was swept and kept; df not du
- [Apps launched from a Claude shell](apps-launched-from-claude-shell.md) — `open -a Codex` from a Claude shell leaks CLAUDECODE into every Codex agent; use the Dock
- [Codex Fast tier](codex-fast-tier.md) — threads keep their own service tier; config.toml alone switches nothing
- [The active-process line](active-process-line.md) — the product, install guides and the tools that make them stay on the build; finished trials live in Git
- [Re-recommend when findings change](re-recommend-when-findings-change.md) — a finding that changes what he sees
- [Probe one step in place](probe-one-step-in-place.md) — run a step's normal path into .cache/ with argv[0] blanked and an audit hook refusing tree writes
- [Render deploy status & CLI](render-deploy-status.md) — `render` CLI + `~/.config/homesodamachine/render-api-key` for logs, deploys, env vars; APNs `.p8` backups in `~/.config/homesodamachine/apns/`
- [Cron check-ins can miss](cron-checkins-can-miss.md) — a session-only CronCreate one-shot never fired though the session sat idle
- [Fix small broken things](fix-small-broken-things.md) — stale wording, bindings, aliases: fix and push in the same turn
- [Pick the metric yourself](pick-the-metric-yourself.md) — Derek won't choose metrics
- [Byte-identity comparisons](byte-identity-comparisons.md) — why two builds' files differ when code isn't the cause
- [Run queue duplicates](run-queue-duplicates.md) — a timed-out run call keeps its queue place, so retries pile up
- [Kernel checks on fine models](kernel-checks-on-fine-models.md) — measure on what /3d shows; some PLANE records are off their triangles; ray-cast inside overlaps
- [What the site draws](what-the-site-draws.md) — the site lists cad-artifacts.json's website selection
- [Ask in his terms](ask-in-his-terms.md) — questions name what he sees or prints, never internals
- [Derek's words glossary](derek-words-glossary.md) — draft Claude Doc of his loaded words with exact quotes
- [Queued messages wait for the turn](queued-messages-wait-for-turn.md) — a message to a mid-turn session waits for the turn's end; stop_session lets it run next
- [Reuse recorded before-numbers](reuse-recorded-before-numbers.md) — a step's before is usually in the commit that made it; measure only the after
- [Questions are not instructions](questions-are-not-instructions.md) — when Derek asks, explain; don't relay his question as an order; ask before a change
- [What an edit reruns](what-an-edit-reruns.md) — `hsm-build-plan affected --path` lists the producers an edit reruns
- [Retired Python in Git](retired-python-in-git.md) — 239a5b9d6 holds the last full Python tree; docs link blob/<sha>/<path>
- [Retiring published members](retiring-published-members.md) — a deleted part stays in cad-artifacts.json until its lines go; `hsm-pack --prune` has no dry run
- [Bench console sessions](bench-console-sessions.md) — `hsm-peripheral console-session`
- [Installed machine typed rewrite](installed-machine-typed-rewrite.md) — Derek's 2026-11-12 task, paused
- [Print footage analysis](print-footage-analysis.md) — full-rate camera segments stay on the printer under /ipcam
- [McCann's tank evaluation](mccanns-tank-evaluation.md) — his 2026-11-12 questions on a bought McCann's carbonator
- [First-start sweep in flight](first-start-sweep-in-flight.md) — Derek's 2026-11-12 CO2 sweep; no reed says "empty"
- [Carbonator reed bands](carbonator-reed-bands.md) — reeds close in several bands; heights unmeasured
- [Nothing added to the build](nothing-added-to-the-build.md) — the measure is time from a change to Derek seeing it
- [Site build script is the print build](site-build-script-is-the-print-build.md) — `npm run build` in web/ runs the whole print build and publishes
- [Machine display host render](machine-display-host-render.md) — the display's LVGL screens render on this Mac as the panel draws them; how to rebuild
- [Site status marks](site-status-marks.md) — the site says broken with a small green check / red x that covers and pushes nothing; issues behind a click
- [Say "is not routed"](say-is-not-routed.md) — never "can't be" routed or made
- [Codex photo compaction loop](codex-photo-compaction-loop.md) — attached photos survive every Codex compaction
- [Fitted record sweep](fitted-record-sweep.md) — the fitted record and site marks are live
- [Remote Control photos arrive late](remote-control-photos-arrive-late.md) — photos can come minutes after his text
- [Print book](print-book-sample.md) — "Printing the Machine"; he has not read it; what is unwritten
- [Published H2C head models](published-h2c-head-models.md) — no whole H2C/H2D toolhead model exists
- [Float PETG jacket](float-petg-jacket.md) — sealing the Aero float in PETG; September's unprinted shell
- [Session title changes mid-session](session-title-changes-mid-session.md) — Derek can name a session while it runs
- [PancakeSlicer engine](pancakeslicer-nonplanar-engine.md) — the faucet video's slicer, run here: CLI recipe
- [Course-field consolidation](course-field-consolidation.md) — faucet trial stages, `sculpted-plate` and production's underside run in plain Rust
- [Shapes, not bytes](shapes-not-bytes.md) — never a byte-matching goal
- [Derived-file leftovers](derived-file-leftovers.md) — local print builds and the derive workflow write different bytes
- [Reading a plate recipe](reading-a-plate-recipe.md) — the cooling-stage marker in plate G-code
- [Display redesign proposal in flight](display-redesign-proposal-in-flight.md) — UX review and clickable mock-up shown 2026-11-14; his reaction; nothing decided
- [Inline mock-ups in Claude desktop](inline-mockups-in-claude-desktop.md) — show_widget takes typed code
- [Fable 5.2 on this project](fable-reads-derek-literally.md) — Derek's words on how Fable read his asks
- [Garage valve making in flight](garage-valve-making-in-flight.md) — the Codex balanced concept beside the direct head valve (2026-11-19); which valve stays is undecided
- [Turn-end markers](turn-end-markers.md) — Claude's `end_turn` + `stop_hook_summary`, Codex's `task_complete`
- [Slim tree stands under its roof](slim-tree-stands-under-its-roof.md) — where Tree Slim puts a trunk and foot
- [Print tab at a layer](print-tab-at-a-layer.md) — the playback page's scrub slider id, its default camera
- [Say what was held still](say-what-was-held-still.md) — squeezing a feature between parts: measure what a shift would buy, say what was held
- [Printer send from a Claude session](printer-send-from-claude-session.md) — works since Screen Recording went on for the `claude` row; what to check if it stops
- [Retiring a fitted coupon](retiring-a-fitted-coupon.md) — evidence commit first, then the fitted row
- [Regulatory stance in his words](regulatory-stance-lost-paragraph.md) — his April 16 and May 20 words on listings and liability; regulatory.md opens with them
- [Republishing a print plan](republishing-a-print-plan.md) — re-slice and publish after a mesh change: stale-plan check
- [Compressing the active repo](compressing-the-active-repo.md) — his 2026-11-20/21 words; four archive tags
- [ELP camera, tested](elp-camera-tested-behavior.md) — 2026-11-22 live tests: sizes and rates, focus, tone, zoom
- [Wait loops that match themselves](pgrep-wait-matches-itself.md) — `until ! pgrep -f X` from a Claude shell never ends
- [How a subagent can wait](subagent-waiting.md) — 2026-11-22 tests: a background subagent's command survives its reply
- [Subagent one-hour cache is on](subagent-one-hour-cache-on.md) — in ~/.claude/settings.json since 2026-11-22 as a trial
- [Third harness for a 27B model](third-harness-27b-in-flight.md) — his 2026-11-25 ask in his words
- [Three-way harness test](harness-three-way-eval-in-flight.md) — his ask to run Opus 5.5, Sonnet 5.5 and Inkling 2 Mini through scenarios in OpenCode; the rig in ~/Developer/harness-eval; how a test copy stays off the real remote and site; keys, prices
- [Nobody holds for anybody](nobody-holds-for-anybody.md) — sessions whose work meets in one part don't wait on each other or ask Derek to order them; a slice is not a print
- [History purge 2026-11-27](history-purge-2026-11-27.md) — what left main and where it is kept
- [Model attribution report](model-attribution-report.md) — the Data artifact of which models wrote main
- [OpenCode Desktop is patched](opencode-desktop-patched.md) — ad-hoc-signed 2.4.2 with Archive in the Side tabs menus
- [Callouts on render pictures](render-callouts.md) — scratch payloads need `--payload`; `--json` gives the camera matrix
- [Silicone printer for the funnel](silicone-printer-for-funnel.md) — his 2026-11-28 ask; no Silicone 40A printer fits the 215 × 190 mm funnel flat; Form 4 $2,625, Form Studio 1 $699, Form 4L $7,125 (no Silicone 40A)
- [Cold core stands rework](cold-core-stands-rework-in-flight.md) — landed 2026-11-28 in 801819bec; his answer on a test pour is open
- [Concerns told 2026-11-28](concerns-told-2026-11-28.md) — four told; wet tests landed, two unanswered
- [Interactive 3D artifact recipe](interactive-3d-artifact-recipe.md) — scene-asset meshes, Blender thinning, base64 .txt for the host
- [OpenCode API returns keys](opencode-api-returns-keys.md) — `opencode api model.list` puts each provider's key in settings.apiKey; print ids and variant ids only
- [Antigravity set up like the others](antigravity-desktop-setup.md) — Turbo, * reads/writes, shared memory rules, Claude hooks bridge, hsm and browse (his Chrome); servers need an app restart; the hidden-project fix
- [Checking a board's Gerbers](pcb-gerber-check.md) — tscircuit's Gerber subset; cad-venv has shapely; nets and clearances straight from the copper
- [Apple App Store Connect API](apple-appstoreconnect-api.md) — Admin API key (`9F3Z5BJBXL`) in `~/.appstoreconnect/private_keys/` + metadata in `~/.config/homesodamachine/appstoreconnect.json` for `xcrun altool`, `xcodebuild`, and REST API
