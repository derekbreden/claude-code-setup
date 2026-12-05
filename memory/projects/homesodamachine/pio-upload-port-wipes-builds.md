---
name: pio-upload-port-wipes-builds
description: "Anything that changes PlatformIO's project checksum (an edit to platformio.ini, or PLATFORMIO_UPLOAD_PORT set for one run) makes the next pio run empty .pio/build for every env; a bench update or a --no-build publish after it finds no image"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7b00ac2f-c62c-4255-891b-75058fd2c00b
  modified: 2026-11-12T07:18:48.337Z
---

PlatformIO keeps `.pio/build/project.checksum`, and when it changes the next `pio run` deletes every env's build directory, not only the one being built.

Two things have changed it here:

- Setting `PLATFORMIO_UPLOAD_PORT` for a run (2026-10-27): a main-board upload left only `.pio/build/appliance`, and the faucet's bench update had no `firmware.bin` to send until its env was built again. The next plain `pio run` changes the checksum back and wipes again.
- An edit to `platformio.ini`, even one that touches only `[env:native]` (2026-11-12): after a test was added to `test_filter`, the native tests were run and then `hsm-publish-firmware appliance` built the main board; the two display images left by the publish before it were gone. Which of those two runs deleted them was not checked.

Two builds of the main board at one commit, minutes apart, had the same size and different sha256 (2026-11-12), so the images a publish packed are in `.pio/build` only until that env is built again. The main board's boot banner prints its compile time (`FW_BUILD_TIME`), so that time is in the image. A later `pio test -e native` with platformio.ini unchanged left the board images in place.

Related: [[usb-boards-on-this-mac]], [[bench-console-sessions]]

Index line before its 2026-11-13 trim: `PLATFORMIO_UPLOAD_PORT=…` or any platformio.ini edit empties .pio/build for every env on the next build; two builds of one commit differ in bytes (2026-11-12)
