---
name: trace-a-face-to-its-cut
description: "To find which operation made a face on an enclosure piece, build that one piece with HSM_BUILD_SOURCE=trace and hook cq Shape+Compound booleans with an isInside probe; pick_read \"curved\" on a flat face means a sheared or lofted cutter"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7dd94ce2-e122-4714-b223-3ce3fcb325d5
  modified: 2026-10-16T02:09:02.098Z
---

A face Derek asks about can be the leftover of two unrelated cuts meeting, so grep and `git log -S` find no code that names it.

- `HSM_BUILD_SOURCE=trace` makes `enclosure.machine_of()` read `hardware/manifold-layout/enclosure-box.json` instead of re-placing the pack. `enclosure.build_piece(box, "front", "top")` then builds one piece in about 35 s, about 2 min with the hooks below.
- CadQuery's `Compound` overrides `cut`, `fuse` and `intersect`, so hooking `Shape` alone misses calls. Hook both, plus `Shape.clean`. On each call with a large base (Volume > 2e5), test `isInside` at a probe just inside the removed region before and after, and print the stack frames outside site-packages.
- `pick_read.py` reports a flat face as "curved" when its STEP surface is a B-spline. On enclosure pieces that comes from `transformGeometry` with a non-orthogonal matrix, such as the Z-rail crossing's shear, or from a loft.
- Example, 2026-10-15: front-top's 2.3 mm triangular facet at (±98.5, 217.8, 195.8) is the top corner of `_z_rail_channels`' sheared crossing roof, which stands above the flat Z195.8 clearance for back-top's lower hub.
- Other sessions edit enclosure.py and fits.py while you work, so replay a frozen tree: `git archive HEAD hardware/scripts hardware/printed-parts hardware/manifold-layout hardware/reference tools/docgen | tar -x` into the scratchpad, then copy in the gitignored `hardware/manifold-layout/enclosure-box.json`. The replay is right when its piece's face count matches the published STEP (front-top 560, back-top 768).
- A line tracer over the build (sys.settrace on project frames, watching the `piece`/`solid`/`front`/`back` locals) names both operations at once: the probe just inside a face flips to in at the line that made the material, and the one just outside flips to out at the line that cut the air. Drop a frame's bookkeeping on its `return` event, because frame ids get reused. Build one `BRepClass3d_SolidClassifier` per shape and call `Perform` per point; `Shape.isInside` re-initialises on every call and made a 1.5 min replay take more than 20 min.
- The repo's build lock is global, and a scratchpad replay waits on it like any other build. Running the lint on a bottom piece alongside a build filled 16 GB of swap, so run them one at a time.
- To see a site: `tools/render/render-step-posed.js --jobs` with `target`, `span` and `ortho` aims the site's own viewer at a point, at about 1 s a picture. A small block `intersect`ed out of the piece and written with `export_assembly` into `hardware/assembly/scenes/out/` (ignored) reads far better than an x-ray of a busy interior.
- Lint enclosure findings are mostly unanswered, and the lint's face classes cannot see small faces tilted on three axes. A census of the B-rep finds them: flat faces whose normal has three nonzero components, faces narrower than 0.6 mm (2·area/perimeter), and faces under 1 mm².

Related: [[tracing-provenance-in-transcripts]]
