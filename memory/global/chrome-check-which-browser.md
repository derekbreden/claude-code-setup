---
name: chrome-check-which-browser
description: "With Chrome closed on the Mac, Claude in Chrome's only connected browser is the Windows work laptop's, and every Chrome tool acts there without warning; list_connected_browsers shows which is which"
metadata:
  node_type: memory
  type: reference
  originSessionId: e88264cc-127b-47c3-ae52-fbbedde30ce1
  modified: 2026-11-01T03:43:05.887Z
---

Claude in Chrome acts on whichever browser is connected. When Chrome isn't running on the Mac, the only one is the Windows work laptop's: `list_connected_browsers` reports it as "Browser 1", osPlatform Windows, isLocal false, inUse true. `tabs_context_mcp`, `navigate` and the rest then run there with no warning. A Mac browser would show a macOS platform, and `select_browser` takes its deviceId.

Seen 2026-10-31, after a session had already run Amazon order-history and Gmail searches in the Windows Chrome. The tell was Amazon asking for a fresh sign-in: that Chrome isn't signed in to Amazon, though Gmail is. Derek hadn't started Chrome on the Mac. Once he had, the Mac's browser took a few minutes to show up in the list, as "Browser 1", osPlatform macOS, onThisComputer true. `select_browser` with its deviceId moved the session to it, and it was signed in to Amazon.

`switch_browser` sends a connect prompt to every Chrome that has the extension, the work laptop's included.

Related: [[finding-recent-purchases]], [[web-research-routes]].

Index line before its 2026-11-13 trim: with Chrome closed on the Mac, the Chrome tools act on the Windows work laptop silently; list_connected_browsers shows osPlatform (2026-10-31)
