---
name: codex-photo-compaction-loop
description: "Codex Desktop keeps every photo Derek attaches through every compaction, because the app hard-codes compaction_image_budget=false; once the kept photos pass the trigger the chat compacts after every step; where the evidence is; /etc/codex/requirements.toml now pins the cap on (2026-11-12)"
metadata:
  node_type: memory
  type: reference
  originSessionId: ce7a4a1e-34cb-44f4-baaa-b5736e4c4161
  modified: 2026-11-13T15:33:16.382Z
---

On 2026-11-12 the Codex task "Support" compacted 78 times in one turn (2 h 18 min, about 100 s and 101 MB of rollout per cycle; the rollout reached 9.3 GB).

What Codex does, Desktop 26.1106 with bundled `codex-cli 0.167.0-alpha.4.1`:
- Compaction keeps Derek's messages word for word, attached images included, plus one encrypted summary item. The engine has a cap on that (64k tokens, images charged, feature `compaction_image_budget`, on by default in the CLI). The desktop app's JS (`app.asar`) hard-codes `compaction_image_budget:!1` in a feature map it sends as thread-start config, and in a thread that gets the map images are never dropped. The app applies the map to most threads but not all: of the thread states in the 2026-11-10 to 11-12 logs, 98 had the cap off (Support among them) and 16 ran on engine defaults with the cap on ("Explain repeated peer compaction" among them). What decides is not known.
- The same map hard-codes `unified_image_budget:!0`. Since the 2026-11-11 app update an iPhone photo goes in at `detail: original`, 2752x3669, about 12k tokens; before it was `detail: high`, 1368x1824, about 3k.
- The trigger is 90% of the model window (450k of 500k for gpt-6.1-sol), scope `total`. Kept history of 452k meant `token_limit_reached=true` after every sampling. Nothing in Codex checks that a compaction freed anything.

Where the evidence is:
- Rollout: `compacted` lines hold `replacement_history` (the full kept history, base64 images inline); `token_usage_record` lines hold each request's `input_tokens`. A rollout like this is GBs with 100 MB lines: `mmap` it, index newlines, and swap each `data:image/...;base64,...` for its size before `json.loads`. Loading it whole does not fit this 8 GB Mac.
- `~/.codex/logs_2.sqlite`, table `logs`, by `thread_id`: target `codex_core::session::turn` logs "post sampling token usage ... auto_compact_scope_limit ... token_limit_reached"; target `feedback_tags` logs `tags_json` with every `feature.*` value the session really runs with. `codex features list` in a shell shows CLI defaults, not the app's.
- Source at the matching tag reads with `gh api -H "Accept: application/vnd.github.raw" "repos/openai/codex/contents/<path>?ref=rust-v<version>"`: `codex-rs/core/src/compact_remote_v2*.rs`, `session/context_window.rs`, `context_manager/history.rs`.

What outranks what:
- `[features]` in `~/.codex/config.toml` loses to the app's thread-start override. Probed with a scratch `CODEX_HOME`, `codex app-server` over stdio, `thread/start` with `config`, then `experimentalFeature/list` with the thread id. That needs no model call and no sign-in.
- `/etc/codex/requirements.toml` with `[features] compaction_image_budget = true` outranks the app, by the loader source and by a commenter's test on this same build in openai/codex#60100. Derek created it with sudo on 2026-11-12 at 16:37 and reopened Codex. The scratch probe then reported the cap on under the app-style override, and the three threads that ran after the restart logged the cap on together with `unified_image_budget` on, a pair that appears nowhere in the three days of logs before the file. Deleting the file undoes it.
- `model_context_window` in `config.toml` is user-level and may go up to the model's `max_context_window` in `~/.codex/models_cache.json` (872k for gpt-6.1-sol). It moves the trigger and leaves photos piling up. Not tested.

Upstream reports, no maintainer answer as of 2026-11-12: openai/codex#60100 (the app's override), #33493 (the loop, open since July 2026).

Replaying the cap on Support's kept history gave a floor near 105k instead of 452k, keeping the six newest photos and six newest messages. Support's next turn, 2026-11-12 at 17:30, bore it out: one compaction kept 6 of 108 images and 7 user messages in an 11 MB record, the next request carried 149k tokens including six new screenshots, and the log read `token_limit_reached=false`. The cap shares its budget between photos and Derek's text, so older messages of his stop being carried word for word.

The loop's weight stays in the rollout: 104 of Support's 105 `compacted` records held 9.07 GB of repeated image payloads. Codex rebuilds a chat's context from the newest `compacted` record with `replacement_history` and a `window_number`, plus what follows it (`codex-rs/rollout/src/model_context.rs`), and its own maintenance jobs replace rollout files by rename while no writer holds them. A copy with the image payloads of every older `compacted` record swapped for a 1x1 PNG came to 256 MB with every line and ordinal kept. In an isolated `CODEX_HOME`, `thread/resume` by `path` plus `thread/items/list` paged to the end returned the same 7,222 items with the same digest from the copy and from an APFS clone (`cp -c`) of the original; resume took 2 s on the copy and 113 s on the clone, and wrote nothing to the file. Derek quit Codex and the copy went in on 2026-11-12 at 18:23, with the 447 records Support had written since the snapshot appended unchanged; the file in place is 257 MB. The original sat at `~/codex-support-history-backup/` until Derek said to delete it on 2026-11-13; it went, and df gained 9.3 GB.

With `unified_image_budget` off, attached images go in at `detail: high` (about a quarter of the tokens) and `view_image` gains a `detail` argument that takes `original`; with it on, `view_image` has no such argument (`view_image_spec.rs`).

Related: [[codex-rollout-shows-the-work]], [[disk-on-this-mac]], [[shell-find-grep-are-wrappers]].

Index line before its 2026-11-13 trim: the desktop app sends compaction_image_budget=false, so attached photos survive every compaction until a chat compacts after every step; rollout + logs_2.sqlite evidence; /etc/codex/requirements.toml, made by Derek 2026-11-12, pins the cap on over the app
