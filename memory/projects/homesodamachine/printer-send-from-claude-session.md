---
name: printer-send-from-claude-session
description: "`hsm-printer send` works from a Claude desktop session since Derek switched Screen Recording on for the row `claude` (Claude Code) on 2026-11-20; what to check if it stops, the macOS alert he declined once, and the by-hand finish if the access is ever off"
metadata:
  node_type: memory
  type: reference
  originSessionId: cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc
  modified: 2026-11-21T03:34:10.046Z
---

The rule is in the repo: `tools/bambu-printers.md`, "Print submission" and "What the application will not show". What is not in the repo:

- **State.** On 2026-11-20 about 9:15 pm Derek switched Screen Recording on for the row **claude** (lower case, plain icon) under Privacy & Security > Screen & System Audio Recording. That row is Claude Code (`com.anthropic.claude-code`, at `~/Library/Application Support/Claude/claude-code/<version>/<hash>/claude.app`, started through `Claude.app/Contents/Helpers/disclaimer`). The row **Claude** is the desktop app and was already on. I had told him the row would read "Claude Code". It does not, and he found it anyway. A dry run of `hsm-printer send ... H2C --dry-run` on idle Mark1 then mapped Ext PET-CF by itself, from this session.
- **The macOS alert.** At the first capture after the switch, macOS put up its own acknowledgement alert for claude. The system log reads "user acknowledgement refused" eight seconds later, so its declining choice was picked. Access stayed on and the alert did not return in the dry runs that followed. I never saw the alert's wording. macOS shows it for an app that reads the screen without the system's own picker.
- **If a send from a Claude session refuses again**, the refusal names the app as System Settings lists it. Tell Derek that name. A scratch Swift file confirms it in a second: `responsibility_get_pid_responsible_for_pid(getpid())` (declare it with `@_silgen_name`), `proc_pidpath` of that pid, `AXIsProcessTrusted()` and `CGPreflightScreenCaptureAccess()`.
- **Reading macOS's decisions.** The TCC database is not readable from the shell, but its log is: `/usr/bin/log show --last 5m --info --predicate 'subsystem == "com.apple.TCC" AND eventMessage CONTAINS "ScreenCapture"'`. Plain `log` is a zsh builtin. `process == "replayd"` shows captures and the alert (`SCAlert`).
- **Finishing a send by hand if the access is off.** `mcp__computer-use__request_access` for "Bambu Connect" (Derek approves). `bambu-ax` opens the device page, the Print tab and the dialog in the background. `app_click` on the `? ?` tile opens the list, `app_screenshot` shows it, and `app_click` on the `Ext <type>` choice picks it. Read the dialog back with `bambu-ax tree`, then `bambu-ax press "confirm" --role AXButton` once, and read the task number with `hsm-printer status H2C` (`job_id`). No launch receipt is written, so the print-job record says the send was by hand.
- In the chooser, Open acts on whichever row is selected. A scratch test of mine that evening pressed Open with a neighbouring row selected and loaded an old file into the Print tab (nothing was sent; I reloaded the right one). `bambu-ax import` and `select` now check the selection first.
- With the printer list open in the send dialog, one press of `cancel` left the dialog open that evening. Read the tree after a cancel instead of trusting the press.
- Every dry run on an idle printer borrows the front of Derek's screen for a few seconds. He was at the Mac for all of that evening's runs.
- `grep` across the whole transcripts folder ran past three minutes and had to be stopped; archived transcripts are links into iCloud. Search one named transcript instead.

Related: [[apps-launched-from-claude-shell]], [[mac-bluetooth-tools]], [[archived-transcripts-in-icloud]].
