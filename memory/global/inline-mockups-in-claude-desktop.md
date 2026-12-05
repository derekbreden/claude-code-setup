---
name: inline-mockups-in-claude-desktop
description: "How inline HTML widgets reach Derek in Claude Desktop: mcp__visualize__show_widget takes typed HTML text, host CSS/CSP behavior, and local preview caveats"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

In the Claude desktop app, an inline visualization is a single call to `mcp__visualize__show_widget` with the complete HTML fragment passed as text. The calling session must emit the text directly: a file path cannot be passed and a subagent cannot emit it, so a fragment built by a helper must be read back and sent by the lead. The "current chat's visualization directory" in `~/.agents/skills/inline-mobile/SKILL.md` applies to Codex and has no counterpart in Claude Desktop; use the session scratchpad for working files.

What the Claude Desktop host applies to a widget fragment (per `mcp__visualize__read_me`):

- Sets `line-height: 1.7` and pre-styles `button`, `input`, and headings.
- Preloads the Tabler outline icon webfont.
- CSP allows `fonts.googleapis.com`, `fonts.gstatic.com`, and select CDNs.
- Device-screen mock-ups survive host styling cleanly when built inside `div` and `svg` with explicit font, size, line-height, and color on every text element.

For local screenshot testing in Claude Desktop: the built-in browser pane renders local files outside the project directory as static snapshots that page tools cannot inspect. In `homesodamachine`, `tools/viz/shot.mjs` (`tools/run -- node tools/viz/shot.mjs PAGE OUT --desktop|--phone`) wraps a fragment in a plain skeleton without Claude Desktop's pre-styles/Tabler font, waits up to 120 s for `window.__vizReady === true`, copies the file into a temp folder (requiring absolute `file://` URLs for any local script/style/data), prints console errors/warnings (not `console.log`), and lacks a coarse touch pointer (`(pointer:coarse)` paths go uncaptured).
