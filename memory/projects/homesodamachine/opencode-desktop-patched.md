---
name: opencode-desktop-patched
description: "/Applications/OpenCode.app is a patched, ad-hoc-signed 2.4.2 that adds Archive to the Side tabs right-click menus; the original is kept aside; an update needs the original back first"
metadata:
  node_type: memory
  type: project
  originSessionId: ace6be74-d1e6-4487-ac28-f690bb5ca60e
  modified: 2026-11-28T04:55:36.713Z
---

Since 22:51 on 2026-11-27, `/Applications/OpenCode.app` is OpenCode Desktop 2.4.2 patched by `claude-code-setup/opencode/desktop-archive/patch.py` (commits 1b703a0, daf878b, ad6d141). It puts Archive (Unarchive on an archived session) first in both right-click menus of the Side tabs list, the open-tab menu and the recent-session menu, and makes the Home list's stubbed Archive button work. All of them use the service's `session.update` with `archived`, the call behind Cmd+Shift+S ("Archive session"), which works unpatched too.

Derek asked for it in his words: "How do I archive? Archiving is my primary action ...", then "We need that, even if we have to implement ourselves. Take over my screen or do whatever is needed just fix it.", then "Patch the app", then "These two older sessions don't have it?" (the recent-session menu, fixed in daf878b).

- The untouched original is `~/Library/Application Support/opencode-desktop-archive/OpenCode-2.4.2.app.original` (team 5NZ4Q7NXJ4). The patched app is signed ad hoc on this Mac.
- Before an OpenCode update, put the original back; the updater may refuse an ad-hoc-signed app. Then run patch.py on the new version. It refuses, changing nothing, if an anchor moved.
- Quitting the app left its background service (`opencode-cli serve --service`) running, and the relaunched app reconnected. A test run in the service was not touched. Measured once.
- Right-clicking in OpenCode needs full-screen computer-use control; app_click refuses context menus.

Related: [[harness-three-way-eval-in-flight]], [[third-harness-27b-in-flight]].
