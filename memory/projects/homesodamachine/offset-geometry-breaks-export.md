---
name: offset-geometry-breaks-export
description: BRepOffsetAPI_MakeOffset outlines pass isValid() and every gate yet break the STEP round trip and empty the printed STL; compare STL volumes and read STEPs back before pushing
metadata:
  node_type: memory
  type: project
  originSessionId: aedfdb67-2b84-4c13-8a18-d5bf98387f53
  modified: 2026-10-19T21:41:15.968Z
---

Faces built from `BRepOffsetAPI_MakeOffset` (the 2026-10-19 "opened" disposal legend) fused into back-bottom
as one solid that passed `isValid()` and every scorecard gate, including connected-pieces. Yet the STEP read
back as 35 loose shells, and the 0.005 mm tessellation left two 3-vertex holes. The manifold clear in
`_export_pieces` then returned empty, so the published STL held only the letters (1.6 cm³ against 1241).
Nothing in the build flags a piece STL that lost its body: the export check only asks for watertightness.

**Why:** a rebuild that passes the scorecard can still ship a gutted STL, and the slicer would print it.

**How to apply:** after any enclosure rebuild, before pushing, compare each quadrant STL's volume and body
count with main's copy, and read each STEP back with STEPControl_Reader (expect 1 solid, 1 shell). Keep
offset-built outlines out of fused solids, or rebuild them without the offset's tiny edges first. Related:
[[scratchpad-wiped-on-reboot]].
