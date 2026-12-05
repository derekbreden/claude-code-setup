---
name: ios-simulator-not-ready
description: "iOS tooling on this Mac: Xcode 27.2, iOS 27.2 + iPhone Duo simulator runtimes, physical devices on 27.2.1, and Duo simulator findings"
metadata:
  node_type: memory
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
  modified: 2026-12-04T17:39:00Z
---

As of 2026-12-04, Xcode 27.2 is installed on this Mac with both **iOS 27.2 (`24B8117`)** and **iOS 27.2 iPhone Duo (`24B91016s`)** simulator runtimes (the iOS 18.5 runtime was removed to free disk space). `xcodebuild -checkFirstLaunchStatus` exits 0, and `xcrun simctl` and `xcrun devicectl` work.

- **iPhone Duo simulator (`D1F3C536-09B9-41B5-9979-45D514A1E6FF`)**: exposes two integrated displays — `--display=1` (Cover, `1398×2034`, `466×678 pt` @3x, `verticalSizeClass == .compact`) and `--display=3` (Inner, `2007×2853`, `669×951 pt` @3x). `xcrun simctl io <udid> screenshot` requires `--display=1` or `--display=3`. Calling `xcrun simctl io <udid> screenConfig --display=3 power off` puts SpringBoard's `SBMainDisplayConfigurationTransformer` into a crash loop that requires `xcrun simctl erase`.
- **Simulator boot & memory**: on this 8 GB Mac, first launch after a fresh simulator boot or erase takes ~6–10 s to warm shaders (`simctl io screenshot` taken at 2 s catches `UILaunchScreen`), and booting an iPad simulator for the first time runs a ~50 s data migration.
- **Physical devices**: Derek's iPhone 15 Pro (`iPhone (89)`, UDID `00008130-0004191E1803401C`) and iPad Pro 11" 3rd gen (`Derek's iPad`, UDID `00008103-0014649E3CF1001E`) both run iOS/iPadOS 27.2.1 and are paired over local Wi-Fi.
- **Device build & signing**: from `ios/SodaMachine`, `xcodegen generate`, then `xcodebuild -project SodaMachine.xcodeproj -scheme SodaMachine -destination 'id=00008130-0004191E1803401C' -derivedDataPath <scratch>/dd -allowProvisioningUpdates build` uses Xcode's signed-in Apple ID (Team `T5WDQ2QJCS`) to auto-provision `SodaMachine`, `SodaMachineWidgets`, and App Group `group.com.derekbreden.SodaMachine` (passing `-authenticationKeyPath` for the ASC API key to `xcodebuild build` failed with `Authentication failed: Make sure a bearer token was provided`). Install via `xcrun devicectl device install app --device <UDID> <scratch>/dd/Build/Products/Debug-iphoneos/SodaMachine.app`.
- **Swift Testing suite**: `xcodebuild -project ios/SodaMachine/SodaMachine.xcodeproj -scheme SodaMachine -destination "platform=iOS Simulator,id=D1F3C536-09B9-41B5-9979-45D514A1E6FF" -derivedDataPath <scratch>/dd CODE_SIGNING_ALLOWED=NO test` runs `SodaMachineTests` on iPhone Duo.
- **iOS 27.2 `ArrangementView(.split)` behavior**: works at viewport root (`FirstRunView`, `ImageCropView`), but when placed inside an unbounded `ScrollView` its secondary region renders on top of its primary region.

Related: [[usb-boards-on-this-mac]], [[web-research-routes]], [[apple-appstoreconnect-api]]
