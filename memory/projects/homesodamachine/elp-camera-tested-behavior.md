---
name: elp-camera-tested-behavior
description: "What the bench's 16MP ELP USB camera did on live frames 2026-11-22: stream sizes and delivered rates, path-dependent focus, tone settings that shift an edge reading, 1.2x zoom, which app can take frames from a Claude shell"
metadata:
  node_type: memory
  type: reference
  originSessionId: 0c877174-67d6-43d0-a3ea-d25ca67bdbe1
  modified: 2026-11-22T21:11:44.438Z
---

On 2026-11-22 Derek asked for the camera to be checked firsthand: "Please check yourself what is actually possible with the camera - I don't want anyone reading an old investigation on that front and calling it done." These are that night's results on the pump bench view (01:25 to 01:39, pumps off, the cup of cola at rest). They describe that scene and that night. They are not in the repo; Derek was asked where they should go and had not answered when this was written.

Taking frames from a Claude shell:
- `tools/panelcam-shot/PanelCamShot.app` through `open -W` holds the camera grant and works. `--dump DIR --dump-max N --dump-every K` writes raw luma planes, and `--dwell` sets how long it streams. With no `--uvc-node` it writes no controls, so `node tools/panelcam-uvc/uvc.js set <control> <value>` from outside changes controls at chosen times while it streams. Each dumped file's mtime gives that frame's time.
- `tools/gun-positioner-observation/helper/build/GPOCapture.app` through `open` has no grant of its own: it sat at a camera permission prompt until killed. Codex runs its binary directly and it works there.

Delivered sizes and rates (420v): 30 fps at 1280x720, 1920x1080 and 2320x1744; 10 fps at 4656x3496. 2320x1744 is the whole sensor field at half scale. 1920x1080 is the full width at 0.41 scale with top and bottom cropped. Exposure time counts tenths of a millisecond: 275 held 30 fps, 500 gave 20, 1000 gave 10.

Focus:
- The lens parks when a stream starts while `absolute_focus` still reads the old number: three restarts with no focus write were all soft.
- The same number lands differently by approach. 540 from below was twice as sharp as 540 from above. One jump from 380 to 500 was twice as sharp on print as a walk to 500 in steps of 20.
- Controls written about half a second into a stream, focus included, left the lens parked. Written a second or more in, they took.
- A lens move shifts where a soft edge reads: 8 to 12 px at full size between parked and focused, 3 px between two focus procedures.
- Inside one open stream an edge reading sat flat for 22 s, about 0.3 px frame to frame. Reopening the stream moved its mean 0.4 to 0.7 px.

Tone settings shifted a soft edge's reading with nothing moved (at 1920x1080): gamma 300 by +1.3 px, contrast 64 by -2.5 px, exposure 100 by +1.5 px. Sharpness and backlight compensation did not. Gain 0 to 100 doubled brightness and raised pixel noise about 2.4x.

`absolute_zoom` 0 to 9 magnified at most about 1.2x. `absolute_pan_tilt` slides that window: pan in the low 32 bits, tilt in the high, each to 36000.

Controls read back as written with no stream running. After Codex's AVFoundation captures the exposure mode read 8 (automatic) and gain 0, though its capture had set 1 and 12.

Not tested: a stream held open for many minutes, the yuvs sizes, autofocus, white balance against a luma edge.

Codex's bench records from the same night hold its own camera measurements on this view, in the repo by SHA: `hardware/reference/kamoer-flow/2026-11-22-position/camera/stream` at 222d9bef9 (idle drift, white balance and focus against the apparent level, autofocus enlarging the cup's print by about 3%) and `hardware/reference/kamoer-flow/2026-11-22-pour-predictions/optical-calibration` at 5959a247f (the cup's two "1 cup" marks 14 px apart, graduation crossings as the volume scale).

A capture path that works from a Claude shell is archived in the repo by SHA: `hardware/reference/kamoer-flow/2026-11-22-topoff-and-sitting/camera/cam.py` at d21402028. An Opus subagent wrote it later on 2026-11-22. It runs PanelCamShot at 2320x1744 with raw luma dumps, writes Codex's frozen controls once the lens has parked, requires the readback to match, and keeps only the sightline columns of each frame. `2026-11-22-topoff-burst-traces` at 6625e0904 keeps every second frame across a pour. On that path the still cup repeated to about 0.01 mL on the near sightline across reopened streams. While a pump ran the surface moved 0.6 to 1.0 mL from frame to frame, and a ripple crossed the sightline about 0.3 s after each 50 ms burst, so single bursts did not resolve.

Related: [[bench-console-sessions]], [[relay-send-to-codex]], [[shell-find-grep-are-wrappers]]

Index line before its 2026-11-27 trim: 2026-11-22 live tests: delivered sizes and rates, path-dependent focus, tone settings that shift an edge, 1.2x zoom, which app takes frames from a Claude shell, where the working Claude-side cup reader is archived
