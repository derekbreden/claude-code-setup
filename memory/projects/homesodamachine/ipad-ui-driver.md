---
name: ipad-ui-driver
description: "Driving the iOS app on Derek's bench iPad with an XCUITest runner from the shell — the gotchas (stale app copy, blank runner in front, AccessorySetupKit sheets live in SpringBoard) and how a step can type into the main board console"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7b00ac2f-c62c-4255-891b-75058fd2c00b
  modified: 2026-10-28T02:14:45.100Z
---

Derek left an iPad for app testing on 2026-10-27 (iPad, iPadOS 26.6.1, UDID `00008103-0014649E3CF1001E`, UI Automation on in Developer settings, Auto-Lock Never). The app was driven end to end against the bench with a throwaway XCUITest project in the session scratchpad — gone after a reboot ([[scratchpad-wiped-on-reboot]]), so rebuild it from this if needed:

- xcodegen project with two targets: the app built from `ios/SodaMachine/SodaMachine` (same bundle id, team, Swift 6 MainActor settings, its own Info.plist properties) and a `bundle.ui-testing` target at SWIFT_VERSION 5.0. One test reads `STEPS` from the environment; xcodebuild only passes it through as `TEST_RUNNER_STEPS` in the shell env, not as a build setting. Verbs used: launch, attach, tap/tapany (searching the app, then `com.apple.springboard`), tapxy, waitfor, wait, type, shot, tree, slide, toggle, and `say:<cmd>`, which a Mac-side watcher of the xcodebuild log writes into the main board console logger's `.cmd` file.
- `test-without-building` reinstalls the test project's OWN copy of the app every run. After any app source change run `build-for-testing` again, or a `devicectl install` of the real build is silently overwritten.
- A run that neither launches nor activates the app leaves the blank runner in front: black screenshots, the app's tree at half scale under `SBSwitcherWindow`. `activate()` can't bring the app back while an AccessorySetupKit sheet is half-dismissed; `launch` can.
- AccessorySetupKit's sheet (Set Up, then Rename's Next, then Accessory Paired's Done) and the system "Remove paired accessory?" alert are SpringBoard elements. Run the whole add flow inside one test run.
- `waitfor:` with CONTAINS matched "Next" inside the app's own "right next to the faucet" note; tap by exact label.
- Every run reinstalls the app, so it is not running when a run starts without `launch`: queries must skip a root whose `state == .notRunning`, or the first tap fails the test.
- With the trust firmware, a change needs Trust: `say:trust yes|no` answers the ask through the main board console the same way a display tap does; `say:trust forget` resets.
- Screenshot PNGs carry an orientation tag: `magick -auto-orient`, never a fixed `sips -r`.
- With the logger holding the main board console, `tools/panelcam.sh shot front --no-wake` photographs the enclosure display. The main board's port name follows the hub topology (`/dev/cu.usbserial-1120` that day).

- A green run proves nothing unless misses fail it: the runner XCTFails on a tap that finds nothing and a `waitfor:` that times out, and `present:`/`absent:` assert a label (CONTAINS / exact). `continueAfterFailure` keeps the run going so every artifact is still captured. Check expected values against the start state (the demo's Flavor 2 starts at 1:20, not 1:10).
- In iPad landscape with the system sidebar (TabView `.sidebarAdaptable`), the native interactive pop starts at the detail column's edge, about x 0.246 of the window (`edgeswipe:0.246`); a swipe from the screen edge lands in the sidebar and does nothing.
- The same runner drives Derek's iPhone (UDID `00008130-0004191E1803401C`): `build-for-testing` to that destination into its own derived-data folder, then `test-without-building`. Keep it short; it is his phone.

Related: [[ios-simulator-not-ready]], [[mac-bluetooth-tools]], [[usb-boards-on-this-mac]]
