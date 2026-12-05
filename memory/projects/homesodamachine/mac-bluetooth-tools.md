---
name: mac-bluetooth-tools
description: "A CoreBluetooth tool run from a Claude Code shell is killed by TCC (attributed to com.anthropic.claude-code); as its own .app launched with `open -W -n --stdout` it works, and Derek allowed \"bridgeprobe\" on 2026-10-27"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7b00ac2f-c62c-4255-891b-75058fd2c00b
  modified: 2026-10-27T22:36:46.873Z
---

A Swift CoreBluetooth binary run straight from Bash aborts (SIGABRT, exit 134): TCC attributes the request to the responsible process, `com.anthropic.claude-code`, whose Info.plist has no `NSBluetoothAlwaysUsageDescription`. An Info.plist embedded in the binary (`-sectcreate __TEXT __info_plist`) does not change that.

A bundle `X.app/Contents/{Info.plist,MacOS/X}` with `CFBundleIdentifier`, `CFBundleExecutable`, `LSUIElement` and `NSBluetoothAlwaysUsageDescription`, ad-hoc signed (`codesign --force -s -`) and launched with `open -W -n --stdout out.txt --stderr err.txt X.app --args …`, is its own responsible process. macOS asks once and the request waits on the prompt; `/usr/bin/log show --predicate 'process == "tccd"'` shows AUTHREQ_PROMPTING meanwhile. Derek allowed `com.derekbreden.bridgeprobe` on 2026-10-27, and from this Mac it spoke to the bench faucet's phone bridge over the Nordic UART service.

Related: [[usb-boards-on-this-mac]]
