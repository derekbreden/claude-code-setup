---
name: viz-page-webgl-limit
description: "tools/viz pages give every 3D panel its own WebGL renderer; past ~16 panels the browser drops the oldest contexts and those panels draw blank, while shot.mjs still reports them drawn"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7dd94ce2-e122-4714-b223-3ce3fcb325d5
  modified: 2026-10-16T11:08:17.327Z
---

`tools/viz/page.html` creates one `THREE.WebGLRenderer` per 3D panel. Chromium keeps about 16
WebGL contexts alive and silently drops the oldest beyond that, so on a page with more 3D panels
the early ones render as blank white boxes. `tools/viz/shot.mjs` counts a stage as drawn when it
holds a `<canvas>`, so it still prints "46/46 3D stages drawn"; only the screenshot shows it.

On 2026-10-16 a 46-panel before/after review page hit this. The fix used was one shared renderer
whose frame each panel copies onto its own 2D canvas (`drawImage`), with the environment map built
once: the session's scratch copy `viz-trial/page.html`, which the "Move sweep review tooling into
the repo" card carries into `tools/viz`.

**How to apply:** for a page with more than a dozen 3D panels, look at the PNG `shot.mjs` writes,
not its count, until the shared-renderer change is in `tools/viz`. Related: [[trace-a-face-to-its-cut]].
