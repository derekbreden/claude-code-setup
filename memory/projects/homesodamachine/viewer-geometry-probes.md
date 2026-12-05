---
name: viewer-geometry-probes
description: "The Browser pane reports zero layout while hidden, so 3D viewer probes from javascript_tool miss; headless Puppeteer the way web/tests/browser does; Chrome delivers pointer coordinates as whole pixels"
metadata:
  node_type: memory
  type: reference
  originSessionId: ba482a7f-49f1-4075-93a6-f24acf774214
  modified: 2026-10-28T22:03:45.097Z
---

While the desktop app's Browser pane is hidden, its page reports `innerWidth`/`innerHeight` 0, the viewer canvas's rect is 0×0 and `camera.aspect` is NaN, so raycasts from `javascript_tool` hit nothing — screenshots still render (2026-10-28). Geometry probes of the /3d viewer run reliably headless, the way `web/tests/browser/*.browser.js` do it: puppeteer resolved from `tools/render/node_modules`, `start({ dev: true, port: 0 })` from `web/server.js`, then `window.__hsm` (camera, controls, currentGroup, THREE) in the page.

Chrome delivers mouse and wheel `clientX`/`clientY` as whole pixels even when Puppeteer passes fractions; a probe that casts its ray through the fractional point is off by up to a pixel, and a deep zoom magnifies that.
