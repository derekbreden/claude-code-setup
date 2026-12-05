---
name: kernel-checks-on-fine-models
description: "measuring a piece on its .step.npz fine model — face records can name a plane the triangle isn't on; a new hand-run Rust program goes in a crate's src/bin so no Bazel-listed manifest changes"
metadata:
  node_type: memory
  type: project
  originSessionId: 3c1b4b6b-0dc3-4d92-ba05-b37de0e33971
  modified: 2026-11-05T17:20:34.639Z
---

Learned porting the enclosure mating-clearance check to the kernel (2026-11-05, commit acdbfbc82):

- **Fine models are the exact source.** `<piece>.step.npz` holds f64 vertices and one face record per triangle (`hsm_kernel::import::model_bodies`). The site's `.step.mesh` payload names the STEP it descends from by SHA-256, and the STEP and npz are written together, so the npz is what /3d shows. The tessellated STEP itself gives CadQuery one invalid face and no solids.
- **Records can lie.** A few triangles carry a PLANE record they don't lie on: front-top's outer ±X walls (off by up to ~1e-2 mm), loft facets, and two front-bottom 45° triangles. Accept a triangle as planar only if its corners are within `TOLERANCE` of the record's plane and its winding agrees.
- **Manifests are build inputs.** Every Rust genrule in BUILD.bazel lists its crate's Cargo.toml, the workspace Cargo.toml and Cargo.lock; editing enclosure-shell's manifest reruns about ten enclosure steps. A file in `tools/hsm/<crate>/src/bin/` is auto-discovered (edition 2024) with no manifest edit, as kernel's route-preview is, and `_rust_part.check(crate, name, numbers)` builds and runs it.
- **Independent cross-check.** Möller–Trumbore ray casts in numpy over the npz confirmed every patch gap to ~1e-9 mm. Cast inside the overlap, not at its centroid: ring- and L-shaped overlaps have centroids outside themselves.

Related: [[byte-identity-comparisons]], [[probe-one-step-in-place]].

Index line before its 2026-11-13 trim: measure pieces on what /3d shows; some PLANE records name planes their triangles are not on, so verify the corners; ray-cast inside overlaps, not at centroids (2026-11-05)
