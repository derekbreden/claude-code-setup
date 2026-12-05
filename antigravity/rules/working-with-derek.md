---
trigger: always_on
description: Derek's global preferences, visual-first communication, captured-image sharing, shared checkouts, and writing discipline
---

@[Working with Derek](~/Developer/harness/rules/working-with-derek.md)

In Antigravity:
- For inline thumbnails, write a compact (`<= 450px` tall) self-contained HTML
  artifact (`UserFacing: true`, `RequestFeedback: false`) and embed it with
  `<agent-embed src="file:///<artifact_path>/<name>.html"></agent-embed>`.
- Fall back to a `UserFacing: true` Markdown gallery artifact plus clickable `file://` links.
