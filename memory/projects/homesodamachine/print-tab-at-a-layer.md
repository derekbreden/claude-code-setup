---
name: print-tab-at-a-layer
description: "Driving the site's print playback page to one layer and one corner from Claude in Chrome: the scrub slider's id, what the default camera faces, how far a drag or scroll goes, how long a pushed plan takes to appear (2026-11-20)"
metadata:
  node_type: memory
  type: reference
  originSessionId: cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc
  modified: 2026-11-20T07:25:44.744Z
---

Read off `https://homesodamachine.com/print-playback/HSM-0081` (the back-top plan) on 2026-11-20:

- The page is the same playback the material viewer's Print tab shows. Its time slider is `<input type="range" id="motion-scrub">`, 0 to 1000. Setting `value` and dispatching `input` seeks; the header then reads `Layer N` and `G-code Z`. One step is about two layers on a 1024-layer plate, so a wanted layer is found by bisection.
- The default "Print" camera looks from the front-west, above, toward the rear-east corner of back-top. The six teardrop bores mark the rear wall; the column nearer that far corner is the east one.
- A vertical drag of 180 px tilts to straight down; 75 px back up gives an oblique view from above. Scroll dollies toward the middle of the print, not the pointer: about 11 ticks frames the part, 20 puts the camera through the near wall.
- The `computer` tool's `zoom` with `save_to_disk` writes a crop that can be sent to Derek.
- A pushed catalog and replay were served about three minutes after the push. `curl --compressed` on the same URL returns the replay JSON, whose `gcode_sha256` says which plan is live.

A page fetch of that URL from `javascript_tool` failed ("Failed to fetch"); curl from the shell worked.

Related: [[slim-tree-stands-under-its-roof]], [[what-the-site-draws]].
