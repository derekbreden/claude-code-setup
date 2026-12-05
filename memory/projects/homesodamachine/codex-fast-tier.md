---
name: codex-fast-tier
description: "Codex threads carry their own saved service tier, so `service_tier` in config.toml changes no running thread; switch one live with the app's thread-follower-update-thread-settings IPC call (2026-11-01)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 0d2ce915-f79b-428c-a233-1ad492e211df
  modified: 2026-11-01T19:05:20.656Z
---

gpt-6.1-sol has one extra tier, "priority", shown as Fast: "2x speed, increased usage". The Codex app sends each thread's saved tier with every turn (`thread_settings_applied` → `service_tier`). Setting `service_tier = "priority"` in ~/.codex/config.toml and restarting changed no existing thread, and every turn still ran "default".

What switched them live on 2026-11-01 at 19:02Z:
1. Open the thread in the app: `open "codex://threads/<id>"`.
2. Send the owner window `thread-follower-update-thread-settings`, version 2, with `{conversationId, threadSettings: {serviceTier: "fast"}, activeTurnId: <running turn or null>, condition: null}`. Use the relay's `CodexIPC` from `~/Developer/claude-code-setup/jsonl2md/live_relay.py`. The rollout then shows `service_tier: "priority"`. The script was set_tier.py in session 0d2ce915's scratchpad, which a reboot wipes.

Sub-agents refuse the call ("direct app-server input is not allowed for multi-agent v2 sub-agents"), but each one applied the root's tier when its thread was opened in the app.

The app's tier names are standard, fast and ultrafast; the API's are default and priority. The weekly-limit reset Derek holds is the app-server's `account/rateLimitResetCredit/consume`, and it is his to press. Related: [[relay-send-to-codex]], [[more-agents-goal]].
