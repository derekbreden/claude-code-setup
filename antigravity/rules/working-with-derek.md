---
trigger: always_on
description: Derek's global preferences, visual-first communication, captured-image sharing, shared checkouts, and writing discipline
---

@[Working with Derek](~/Developer/harness/rules/working-with-derek.md)

In Antigravity:
- When sharing captured images inline, create a compact (`<= 450px` tall) self-contained
  HTML artifact via `write_file` (`UserFacing: true`, `RequestFeedback: false`) showing
  resized thumbnails with captions and click-to-preview, and embed it in chat with
  `<agent-embed src="file:///<artifact_path>/<name>.html"></agent-embed>`.
- For full-resolution viewing (and as the minimum fallback), copy the key images into
  `<appDataDir>/brain/<conversation-id>/`, embed them with `![caption](/absolute/path)`
  (grouped in `carousel` blocks with `<!-- slide -->` for multi-image sets) in a
  `UserFacing: true` Markdown artifact, and link both the gallery artifact and key
  individual images with clickable `file://` Markdown links in the reply.
