---
name: chrome-check-which-browser
description: "In Claude in Chrome, when Chrome is closed on the Mac the only connected browser is Derek's Windows work laptop and tools act there silently; check list_connected_browsers for osPlatform macOS"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

This applies to **Claude in Chrome** (`browse` in Antigravity and OpenCode connects only to local Chrome on this Mac).

Claude in Chrome acts on whichever browser is connected. When Chrome is not running on this Mac, the only connected instance is Derek's Windows work laptop: `list_connected_browsers` reports `osPlatform: Windows`, `isLocal: false`, `inUse: true`, and `tabs_context_mcp`, `navigate`, and other tools run there without warning (a tell is Amazon asking for sign-in while Gmail is signed in).

- Check `list_connected_browsers` before acting and confirm `osPlatform: macOS` / `onThisComputer: true`. If needed, call `select_browser` with the Mac browser's `deviceId` (after Derek starts Chrome on the Mac, it can take a few minutes to appear).
- Avoid `switch_browser`: it sends a connect prompt to every Chrome with the extension, including the work laptop.

Related: [[web-research-routes]].
