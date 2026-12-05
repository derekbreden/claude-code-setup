---
name: build-environment
description: Python, Chrome screenshot, and sibling-repo facts on this laptop for building and proofing Short Big Words
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

- `python3` on PATH resolves to PlatformIO's venv (`~/.platformio/penv/bin/python3`), which lacks `weasyprint` and `Pillow`. Book build and image-processing scripts run under `/opt/homebrew/bin/python3`.
- Headless Chrome (`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome --headless=new`) captures mid-scroll when navigated to a `#section` hash on pages with `html { scroll-behavior: smooth; }`, even with `--virtual-time-budget`. Capturing the unhashed URL at full page height and cropping produces deterministic screenshots. On macOS, headless Chrome also clamps `--window-size` layout widths below roughly 500px.
- Sibling book repository `polite-confessions` lives at `/Users/derekbredensteiner/Developer/polite-confessions` (`github.com:derekbreden/polite-confessions.git`, published at `https://politeconfessions.com/`) and shares the same `8.5" × 8.5"` WeasyPrint + Lulu Press Hardcover Casewrap workflow.
