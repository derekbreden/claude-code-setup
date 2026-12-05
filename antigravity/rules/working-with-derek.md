---
trigger: always_on
description: Derek's global preferences, visual-first communication, clickable visuals, shared checkouts, and writing discipline
---

@[Working with Derek](~/Developer/harness/rules/working-with-derek.md)

In Antigravity:
- **Inline real images via `<agent-embed>`**: create a compact (`<= 450px` tall)
  HTML artifact via `write_file` (`UserFacing: true`, `RequestFeedback: false`),
  embed real captured PNGs/JPEGs as `data:` URIs (a short script can hydrate
  thumbnails into the HTML after `write_file` creates its metadata) with
  click-to-inspect preview, and embed `<agent-embed src="file:///<artifact_path>/<name>.html"></agent-embed>`.
  Sandboxed HTML iframes cannot load local `file://` images directly.
- **Full-size Markdown galleries**: copy images directly into `<artifact_dir>/`
  and verify every `![caption](/abs/path)` exists on disk before replying.
- **Clickable links in chat**: link directly to the visual artifacts or verified
  image files (`[label](file:///abs/path)`), never unclickable names or raw code
  logs.
