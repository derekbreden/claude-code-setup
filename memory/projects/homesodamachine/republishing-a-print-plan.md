---
name: republishing-a-print-plan
description: "Steps to re-slice and publish a part's print plan after its mesh changes (lid, 2026-11-21): the commands, the slicer scratch to delete before staging, retiring the replaced plate, checking the plan is stale, and why a replay can lose its infill"
metadata:
  node_type: memory
  type: reference
  originSessionId: cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc
  modified: 2026-11-21T09:24:16.872Z
---

The commands are in the repo (`hardware/printed-parts/enclosure/trial-preparation/README.md`, the header of `tools/print-plan.mjs`). What is not, from re-publishing the cold-core lid's plan on 2026-11-21 (commit 06a4d948a):

- **A plan goes stale without anyone saying so.** `print-plan.json` beside the plate folder names `source_stl_sha256`; compare it with `shasum -a 256 <piece>.stl`. Another agent's change to the part (the V-B return clip, 3d133ff46) rebuilt the lid and left the lid's plan on the old mesh.
- **Order for a cold-core piece:** build the part, `tools/run -- tools/hsm/target/release/foam-cap-print-regions` (its record binds each piece's STEP and STL, and the preparer refuses a piece whose exports moved), then `tools/run -- tools/hsm/target/release/enclosure-print-prep <piece> --printer Mark1 --output <plan folder> --slice --review`, then `node tools/print-plan.mjs <plate dir> --material HSM-NNNN --dry-run` and the same without `--dry-run`. Commit the source change first: the record takes HEAD as its `source_revision`.
- **Slicer scratch lands in the plate folder:** `native/` (a 35 MB G-code, a second copy of the archive) and `slice-command.json`. Published plates keep six files (`preparation.json`, `project-check.json`, `review.json`, `show-faces.npz`, `slice-result.json`, `support-audit-*.json`); the two `.3mf` files are git-ignored. `git add <plate dir>` stages the scratch, so delete it first.
- **A new mesh gives the plate folder a new name.** `git rm -r` the replaced plate, then delete its two ignored `.3mf` files once `hardware/print-archive.json` shows their blobs in a ZIP that `gh release view print-projects` lists.
- **Check the supports did not move:** compare `bbox_cad_xyz_mm` of each tree in the two `support-audit-*.json` files.
- **The replay can change kind.** `hsm-gcode view playback --data` drops to surface paths (no inner walls or infill drawn) when the slice has more than 350,000 roads at its loosest tolerance (`ARCHIVE_BEAD_ROADS` in `tools/hsm/inspection/src/gcode_playback_inline.rs`). The lid crossed that line with this slice. `sampled.surface_paths` in the replay says which kind it is.
- The live Print tab (`https://homesodamachine.com/print-playback/HSM-NNNN`, its `"source"` field) served the new slice about four minutes after the push.
- **Which plans are behind their meshes** (nothing in the repo lists this; I compared by hand on 2026-11-21): for each `kind: plan` entry in `print-playbacks/catalog.json`, `model_sha256` against the SHA-256 of the STL its `recipe_target` names in `pieces.json` (`pieces[target].parts[].stl`, single-part pieces only). That morning the shell (HSM-0018, sliced Nov 10, before the nameplate recesses of Nov 18) was behind and I re-published it (dbcbb0a8b). Still behind, reported to Derek and left for his word: bottom cap HSM-0021, front bottom HSM-0078, front top HSM-0079, funnel frame HSM-0072 (the last two were mid-change in other sessions).
- **A piece with no plan folder yet** (the shell's catalog entry named a bare `slice` file): give `--output` a new `prints/<date>-<piece>-production-<printer>` folder; `print-plan.mjs` keeps the entry's title and hand-written `process` lines, so read the new project's `Metadata/project_settings.config` and `review.json` (`support_roads`) to see the lines still hold. The shell's prepare, slice and review took 13.5 minutes and its archive is 50 MB.

Related: [[retiring-a-fitted-coupon]], [[print-tab-at-a-layer]], [[what-an-edit-reruns]].

Index line before its 2026-11-27 trim: re-slice and publish after a mesh change: stale-plan check and which plans were behind on 2026-11-21, slicer scratch to delete before staging, retiring the replaced plate, why a replay loses its infill
