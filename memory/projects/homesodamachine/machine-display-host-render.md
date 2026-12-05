---
name: machine-display-host-render
description: "The machine display's LVGL screens render on this Mac exactly as the panel draws them; how the renderer was built on 2026-11-12, what it reproduced, and that it lived only in a scratchpad"
metadata:
  node_type: memory
  type: reference
  originSessionId: e407ec78-2258-4755-9ae7-2adad83e0bca
  modified: 2026-11-12T09:43:54.214Z
---

On 2026-11-12 a session built a host renderer for the machine display (`firmware/src_front`) and used it to lay out the welcome before flashing. It lived in that session's scratchpad (`.../e407ec78-.../scratchpad/render/`), which a reboot empties, and nothing of it is in the repo.

- LVGL 8.4.0 compiles with clang straight from `.pio/libdeps/esp32s3_front/lvgl`, with a host `lv_conf.h` matching `src_front/lv_conf.h` in every pixel setting (RGB565, the Montserrat sizes, `LV_THEME_DEFAULT_GROW 0`, transitions 0, DPI 130), plus `-funsigned-char` as on Xtensa. Nothing in `src_front` calls `lv_theme_*`, so the default theme is the firmware's.
- A harness copies `mkText`, `mkCard`, `mkBtn`, `mkFlat` and the geometry defines from `src_front/main.cpp`; a scene file pastes a firmware section in verbatim, stubs J9 and touch, and the renderer writes an 800×480 PNG. A rebuild-and-render of a scene takes about a second.
- The animation frames decoded from `brand/display-animation.png` were byte-identical to `.pio/build/esp32s3_front/art.bin`. The No water render matched the bench camera's photograph to within a pixel, line breaks included.
- Font arithmetic from the font tables is not a substitute: two attempts (one by hand, one by a review agent) each predicted the welcome's step one line long or short. The render was right.

Related: [[bench-console-sessions]], [[viewer-geometry-probes]].

Index line before its 2026-11-13 trim: the machine display's LVGL screens render on this Mac as the panel draws them (No water within 1 px of the camera's photo); built 2026-11-12 in a scratchpad only, how to rebuild it; font arithmetic missed by a line twice
