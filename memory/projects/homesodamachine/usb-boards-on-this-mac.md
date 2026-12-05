---
name: usb-boards-on-this-mac
description: "Seeing what a USB board is doing on this Mac; system_profiler SPUSBDataType is empty here, and ioreg's Port-USB-C entries show whether the port sees anything at all"
metadata:
  node_type: memory
  type: reference
  originSessionId: fd7036ca-8667-4b61-bc2f-608e260510d7
  modified: 2026-10-17T05:06:24.548Z
---

On this Mac (Darwin 25, two USB-C ports on AppleT8122USBXHCI), `system_profiler SPUSBDataType` prints nothing. `system_profiler SPUSBHostDataType` and `ioreg -p IOUSB -l -w0` list what is attached, with `USB Product Name` and `USB Serial Number`; an ESP32-S3 reports its MAC as the serial number, which is how `tools/boards.py` names it.

`ioreg -r -n "Port-USB-C@1" -d1 -l -w0` (and `@2`) reports the port itself. `"ConnectionActive" = No` with `"TransportsActive" = ()` is a port that sees nothing on CC, the state before any USB enumeration. `Yes` with `("CC","USB2")` is a device on the bus. Reading it separates a cable that is not reaching the Mac from a board that is attached and not enumerating.

On 2026-10-16 a new faucet display read `No` on both ports until its cable was reseated, then came up as `/dev/cu.usbmodem101` with `("CC","USB2")`.
