---
name: what-the-site-draws
description: "the site lists only the manifest's website selection and draws each model's payload colours; the store inventory holds hundreds of STEPs it never shows; part READMEs are not Bazel inputs"
metadata:
  node_type: memory
  type: project
  originSessionId: 3c1b4b6b-0dc3-4d92-ba05-b37de0e33971
  modified: 2026-11-05T18:07:23.453Z
---

Learned fixing the red checks on /settings (2026-11-05, commit 3afa002d6):

- **The site's models are `website.solids`.** `hardware/cad-artifacts.json` has two lists: `solids` (the store inventory builds restore, over six hundred STEPs) and `website.solids` (numbered catalog models, the only STEPs the deploy fetches). `/api/steps` returned exactly the website selection's STEPs. `curl -s https://homesodamachine.com/api/steps` reads the live list.
- **The viewer draws the payload's colours.** `web/public/js/viewer/step.js` decodes `<model>.step.mesh` and paints each mesh its header `color`; only a model with no payload is read from its STEP (occt), where `COLOUR_RGB` decides. Every site model had a payload with every mesh coloured, so a STEP's own colour showed nowhere.
- **Store entries outlive archives.** The inventory still named STEPs that the Nov 3 archive (3ea16d20d) and retirements removed. They aren't on disk, and a reader that treats an unreadable file as "no colour" reports them. Retired trees (`.retired` marker, `web/lib/retired.js`) are skipped by every site walker.
- **Docs cost no rebuild.** BUILD.bazel lists no part README or MATERIAL/print-log doc as an input, only ledger and vendor docs; `graph.json` `reads` can name a doc that BUILD.bazel drops. A commit message claiming "docs that part generators read" may be stale. Grep BUILD.bazel before avoiding a doc edit.

How to apply: a check about what Derek sees should read `website.solids` and the payload headers, not `_solids.solids()`. See [[kernel-checks-on-fine-models]], [[render-deploy-status]].

Index line before its 2026-11-13 trim: the site lists only cad-artifacts.json's website selection (== /api/steps) and paints payload mesh colours, not STEP colours; doc edits rebuild nothing (2026-11-05)
