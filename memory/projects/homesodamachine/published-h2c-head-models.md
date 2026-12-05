---
name: published-h2c-head-models
description: "No complete H2C/H2D toolhead model is published anywhere; the usable pieces are a scan of the shared part-cooling duct, two hotend STEPs and a fan back cover, all behind MakerWorld or GrabCAD sign-in (2026-11-13)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 76b7a7ec-9ac1-4a08-b9bb-40365dd6e1e9
  modified: 2026-11-13T08:33:02.994Z
---

Searched 2026-11-13 for the Faucet task's tilted-print clearance check: MakerWorld, Printables, GrabCAD, Thingiverse, Sketchfab, the Bambu forum. Bambu has published no toolhead CAD, and nobody has published a whole H2D/H2C head.

Usable pieces:
- Part-cooling fan air duct scan: MakerWorld 2113625 (FunOrNothing), raw file `H2D_FANDUCT_3D_SCAN.zip`. Bambu sells one duct, FAF012, for H2D, H2D Laser, H2C and H2C Laser.
- H2C induction hotend (right): GrabCAD `bambu-lab-h2c-induction-hotend-1` (Jake Allen), STEP + F3D, reverse-engineered.
- H2D-type hotend (left): MakerWorld 1891089 (einfach_CM), `H2S D düse v4.step`, caliper-measured.
- H2C Toolhead Enhanced Cooling Fan back cover: MakerWorld 2562914 (AOne), scan-based STEP. The fan itself snaps in above the extruder.

Not usable for clearance: GrabCAD "Bambu H2D" (exterior SLDPRT, inches), the front-cover models (Fyrby on Printables 1275163, VerusIndustries on MakerWorld 1318014), MakerWorld "H2S CAD" (panels), and PancakeSlicer's `bambu-h2d.json` (calibrated=false; its body boxes are estimates from photos).

Nothing published places the duct against the tips or models the toolhead underside; that needs Derek's own H2C (his Revopoint MINI 2 scanner is in hardware/ledger/tools.md).

MakerWorld model pages carry `__NEXT_DATA__` whose `design.designExtension.model_files` lists raw file names, sizes and notes without a sign-in; downloads need one. Fetching pages faster than about one every 1.5 s drew Cloudflare's "Just a moment" 403. Related: [[web-research-routes]].

Index line before its 2026-11-13 trim: no whole H2C/H2D toolhead model exists; the duct scan, two hotend STEPs and a fan cover are the usable pieces, behind MakerWorld/GrabCAD sign-in (2026-11-13)
