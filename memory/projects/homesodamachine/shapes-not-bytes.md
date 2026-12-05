---
name: shapes-not-bytes
description: "Derek (2026-11-14): byte matching is never a goal; check a port or change of print stages by the shapes and plastic it lays, never by file hashes or emulated arithmetic"
metadata:
  node_type: memory
  type: feedback
  originSessionId: deb23c60-8c76-44b4-92c5-15fdcb5c53ed
  modified: 2026-11-15T22:16:57.425Z
---

Derek, 2026-11-14, after the faucet's trial stages had been ported to Rust byte for byte: "Byte matching is not a goal here - it is only ever an intermediate step if it makes your life easier to "simply byte match" - but I could not care less about the bytes actually matching ever - I care about the actual shapes and results and prints - and byte matching tells us nothing about that, so please don't care about it either."

**Why:** matching bytes had put thousands of lines into the port whose only job was reproducing Python's arithmetic and text: repr formatting, math.dist, Accelerate's fused multiplies, a GEOS buffer port. That is the "bloated mess" he had asked against. AGENTS.md › What Counts already says only what the site shows and what prints must stay the same.

**How to apply:** check a print-stage port or refactor by what it lays: `hsm-gcode compare A B` reports per feature and layer how much of each slice's beads lie on the other's, the plastic, and the stretches only one lays. `hsm-project compare A B` (19ce8ec9f) compares two projects, archives or preparer folders by value (settings, records, meshes within a tolerance) and sends their G-code through the same bead matching; never write a Python comparer again. A Hausdorff distance between unioned bead footprints reads about a bead width at touching seams, so it is not a gap measure. Use the best library for the job (Clipper2 over a GEOS port) and plain arithmetic. A byte match is fine as a shortcut where it costs nothing, but never write emulation code for it, and drop hash pins once a port is checked. Related: [[course-field-consolidation]], [[byte-identity-comparisons]].

Bambu's slice moves with sub-nanometre vertex changes. On 2026-11-15 writing the enclosure's mesh vertices at nine decimals instead of six (a move under 5e-7 mm, visible to Bambu on about 8% of front-top's vertices) changed 48 of 4782 layer/feature groups, against 6 between two slices of the same project; whole-plate bead length +0.001%. Bisect a slice difference by swapping one project member at a time (meshes vs settings) before calling it a change in the print. Two slices of one project give the noise baseline.
