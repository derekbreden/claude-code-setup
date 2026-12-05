---
name: remote-control-photos-arrive-late
description: "Photos sent over Remote Control can arrive minutes after the text that mentions them, as a second message; they land in the session's images folder at 2000 px, not in ~/.claude/uploads"
metadata:
  node_type: memory
  type: reference
  originSessionId: 43b8282b-8989-4c72-a212-eefc73e82ab6
  modified: 2026-11-13T06:36:53.036Z
---

On 2026-11-12 a Remote Control message said "You can see in the photos" and carried no images.
Eleven photos arrived about ten minutes later as a separate message, in the middle of the turn.

- They were saved as `/private/tmp/claude-501/<project-slug>/<session-id>/images/N.jpg`, each
  2000 px wide. `~/.claude/uploads/<session-id>/` got nothing, and Spotlight found no originals
  on this Mac.
- A user message that arrives mid-turn is delivered at the next tool-call boundary.
- The same folder kept `1.webp` from the session's first screenshot, so the numbering runs across
  the whole session.

Index line before its 2026-11-13 trim: photos he mentions can come minutes after his text as a second message; they land in /private/tmp/claude-501/<project>/<session>/images at 2000 px, not ~/.claude/uploads (2026-11-12)
