---
name: inline-mockups-in-claude-desktop
description: "How an inline HTML mock-up reaches Derek from a Claude desktop session: show_widget takes typed code, what the host styles, the shot.mjs harness; panelcam's floor warning with a good picture (2026-11-14)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 457feb7d-ac38-4d7c-97e1-f052660e1f96
  modified: 2026-11-27T09:24:05.887Z
---

In the Claude desktop app an inline visualization is one call to `mcp__visualize__show_widget` with the whole HTML fragment as text. The calling session types it: a file path cannot be passed and a subagent cannot emit it, so a fragment a helper builds is read back and re-typed by the lead (27 KB went in one call on 2026-11-14). The "current chat's visualization directory" and "host's visualization reference" in `tools/viz/inline-mobile/SKILL.md` belong to another host and have no counterpart here; the session scratchpad served.

What the host does to a fragment, per `mcp__visualize__read_me`: it sets `line-height:1.7`, pre-styles `button`, `input` and headings, preloads the Tabler outline icon webfont, and its CSP allows `fonts.googleapis.com` and `fonts.gstatic.com` plus a few CDNs. A mock-up of a device screen survives this when its inside uses only `div` and `svg`, with font, size, line-height and colour set on every text element.

`tools/viz/shot.mjs` (run as `tools/run -- node tools/viz/shot.mjs PAGE OUT --desktop` or `--phone`) wraps a fragment in the Artifact skeleton, which does none of the above, and waits up to 120 s for `window.__vizReady === true`. A test page has to stub the host's styles and load Tabler itself. Its phone look has no touch pointer, so `(pointer:coarse)` paths go uncaptured. It copies the fragment into a fresh temp folder before loading it, so a relative `src` or `href` finds nothing: scripts, styles and data need absolute `file://` paths (2026-11-27). It prints console errors and warnings, not `console.log`. The built-in browser pane shows a local file outside the project folder as a static snapshot that its page tools cannot read, which leaves shot.mjs as the way to test a scratchpad page.

Panelcam, same day: `tools/panelcam.sh shot front` printed "best … is under the floor 0.05: the panel was dark, or the rig has moved" on both shots, while the rectified `front.panel.png` was correct and readable. `hsm-peripheral console-session "1:ui settings"`, then the shot, then `"1:ui choose"` photographs a page without touching the bench hold.
