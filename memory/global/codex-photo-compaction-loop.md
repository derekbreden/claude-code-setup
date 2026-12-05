---
name: codex-photo-compaction-loop
description: "/etc/codex/requirements.toml pins compaction_image_budget=true over Codex Desktop's app.asar override; where live feature flags and compaction telemetry live; streaming huge rollouts"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

Codex Desktop's `app.asar` sends thread-start feature overrides that set `compaction_image_budget=false` and `unified_image_budget=true`, overriding `[features]` in `~/.codex/config.toml`. Without the image budget cap, attached photos survive every compaction until kept history passes the 90% auto-compact trigger and the chat compacts on every step (upstream: `openai/codex#60100`, `#33493`).

- **Active fix on this Mac:** `/etc/codex/requirements.toml` (created 2026-11-12) sets `[features] compaction_image_budget = true`, which outranks the desktop app's thread-start override. Deleting that file reverts it. The cap shares a 64k-token budget between photos and Derek's text, dropping older photos and older verbatim messages on compaction.
- **`unified_image_budget`:** When on, attached photos go in at `detail: original` (~12k tokens for an iPhone photo) and `view_image` exposes no `detail` argument; when off, attached photos use `detail: high` (~3k tokens) and `view_image` accepts `detail: original`.
- **Inspecting live feature flags and compaction behavior:**
  - `~/.codex/logs_2.sqlite` (`logs` table, filtered by `thread_id`): target `feedback_tags` records `tags_json` with every active `feature.*` flag; target `codex_core::session::turn` logs `post sampling token usage ... auto_compact_scope_limit ... token_limit_reached`.
  - `codex features list` in a shell shows CLI defaults, not the desktop app's overrides.
  - To test config precedence offline (no model call or sign-in), run `codex app-server` over stdio with a scratch `CODEX_HOME`, call `thread/start` with `config`, then `experimentalFeature/list`.
  - Source at a matching tag reads with `gh api -H "Accept: application/vnd.github.raw" "repos/openai/codex/contents/<path>?ref=rust-v<version>"`.
- **Reading huge rollouts on this 8 GB Mac:** `compacted` lines hold `replacement_history` with inline base64 images and can reach 100 MB per line. `mmap` the file, index newlines, and replace `data:image/...;base64,...` strings with their byte sizes before `json.loads`. (The Nov 12 rollout-compaction incident and in-place base64 trim procedure live in git history at commit `042c48f`.)

Related: [[codex-rollout-shows-the-work]], [[disk-on-this-mac]], [[shell-find-grep-are-wrappers]].
