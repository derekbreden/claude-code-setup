---
name: retiring-a-fitted-coupon
description: "When Derek says a fit coupon fits, what to record and where a coupon's entries live so retiring it leaves nothing behind; precedents cdc806ac3 and c26c52168 (2026-11-20)"
metadata:
  node_type: memory
  type: reference
  originSessionId: cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc
  modified: 2026-11-21T05:31:25.834Z
---

The rule is in AGENTS.md ("Fitted", "History"). The steps are only in two commits: cdc806ac3 (another session, back-top fill snap) and mine, 62ee60e57 + c26c52168 (lid's aft clip pair, 2026-11-20).

- **Two commits, in this order.** First the evidence: his photo and `physical-result.json` in the print's folder (`physical-result/`), and the print-job record no longer saying "untried". That commit's landed SHA is what everything else links. Then the fitted row and the retirement.
- **A coupon's entries are in five places:** its folder under `hardware/print-tests/`; its piece in `hardware/printed-parts/enclosure/trial-preparation/pieces.json`; its `[[bin]]` in `tools/hsm/tooling/Cargo.toml`; links to it from change entries, part READMEs, assembly steps and `tools/bambu-printers.md`; and its two git-ignored project files (`.3mf`, `.gcode.3mf`), which stay on disk after `git rm` and are held by the print-projects release (`hardware/print-archive.json` indexes them; `gh release view print-projects` shows the ZIP).
- **The fitted row goes on the part the crop was cut from**, with the record link at the evidence SHA. The site showed the lid's row three minutes after the push (`/api/materials` → `fitted.rows`).
- **Then look for what the fitted design made unused.** The aft saddle was the last `tie_windows` recipe feature, so the preparer's tie-window step had no user; I removed it (adb683a39). Derek asked "Is this entirely implemented?" and this was the part I had missed when I made the change.
- My read, not his words: he asks "is this entirely implemented?" right after "Fit is good", so answer it from the model, the site and the print plan (same mesh hash in all three), not from memory.

Related: [[fitted-record-sweep]], [[active-process-line]], [[retiring-published-members]].
