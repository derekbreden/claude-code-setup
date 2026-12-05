---
name: bench-console-sessions
description: "Driving the bench main board: hsm-peripheral console-session (not pyserial, which the bench watcher talks over), the laptop's bench hold that hides notices until `bench off`, forcing a reset inside an update trial, console lines that need no loads, and what the bench was on 2026-11-12"
metadata:
  node_type: memory
  type: reference
  originSessionId: 252aac13-d16f-4d31-b078-05c804f31f7f
  modified: 2026-11-12T06:16:14.052Z
---

On 2026-11-12 Derek powered the bench rig and handed it over: "there are no pumps or valves connected, just the enclosure display (which the camera connected by USB is pointing at ...) and the faucet display and that's it." The main board was on `/dev/cu.usbserial-120` (the name follows the hub port; `hsm-peripheral boards` prints the current one), both displays were on J9/J3, and the 16MP panel camera was aimed at the machine display. The displays' own USB was not plugged in, so `firmware-live-check` had nothing to talk to. The bench iPad was passcode-locked (`devicectl device info lockState`), which rules out XCUITest until someone unlocks it.

Since 2026-11-12 the repo has the tool this note used to stand in for: `hsm-peripheral console-session "SECONDS:LINE" …` holds the main board's console open across a timed list of lines (`RESET` in place of a line restarts the board), opened to itself and without restarting the board. Use it instead of a pyserial script: a watcher on this Mac (`hsm-peripheral bench-watch`, tools/bench.md) talks to the board every few seconds and talks over any program that opens the port without exclusive access.

That watcher keeps the notices named in `~/.config/hsm-bench/hold` off both displays, so a notice under test does not show on the bench until `hsm-peripheral bench off`; `hsm-peripheral bench hold no-water welcome` puts Derek's bench state back (he asked for it on 2026-11-12: "any welcome screen is dismissed, any error message is dismissed there about the no water").

- An interrupted update: run `hsm-peripheral ota self` as a subprocess, read its output a character at a time until "restarts itself", sleep to land inside `kUpdateTrialMs` of the new image's boot (image verified, plus the 1.5 s restart delay, plus about 0.5 s of boot), pulse the reset (DTR released, RTS asserted for about 0.1 s, then released), and read the boot banner for the version that came back.
- `hsm-peripheral ota`'s `open_console` restarts the board twice per run (at the start and at the version check), which shows as two `boot reset=1` entries in the machine's record.

Console lines that do something visible with no loads attached: `flow 6 3` (a pretend pour), `sim reeds low` (the refill runs to its 180 s ceiling and latches), `sim tank 8 coil 5` then `sim tank 1 coil -6` (a compressor cycle; relay #1 waits out the 3 min minimum off-time from boot first), `hang` (the loop watchdog), `log [n|all|status]`, `refill clear`, `sim off`. The buzzer is real and was at volume 100.

`tools/panelcam.sh aim front` refits the camera after the rig moves. The `console` field in `tools/panelcam.targets.conf` is a fixed port name, and an aim fails with "did not put the test screen up" when it no longer matches.

The bench clock (U6) read one hour ahead of local time that night: it had been set before daylight time ended.

Related: [[usb-boards-on-this-mac]], [[ipad-ui-driver]], [[pio-upload-port-wipes-builds]]

Index line before its 2026-11-13 trim: use `hsm-peripheral console-session`; the laptop's bench hold hides notices until `hsm-peripheral bench off`; forcing a reset in an update trial; the camera aim's port name (2026-11-12)
