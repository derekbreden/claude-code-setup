---
name: course-field-consolidation
description: "The faucet's trial stages, `sculpted-plate` and production's underside run in plain Rust in hsm-print-prep; job 1441898884 regenerates exactly; all Python-matching code removed from print prep 2026-11-15; meshes now nine decimals everywhere, and Derek kept the enclosure's new slices"
metadata:
  node_type: memory
  type: project
  originSessionId: deb23c60-8c76-44b4-92c5-15fdcb5c53ed
  modified: 2026-11-15T21:23:45.188Z
---

Derek's goals (2026-11-14): "we are back to rust and not python", "we can generate a faucet plate that matches the one printing now" (he meant the one Mark2 *will* print, Codex's plug-ramp plate, job 1441898884), "we have simple solutions and not a bloated mess".

State on 2026-11-15:
- `sculpted-trial` covers every stage behind that plate: warp, supports, tape, foundation, continued-base, cool-shaft-join, rings, sequence, sequence-shaft, merge, cap-feed, bind-capped, package and fill. Chained from the trial's run-inputs.zip, they reproduce its G-code byte for byte, and its archive member for member. The exception is slice_info.config, which keeps the slicer's layout with the same values (9d566bd37).
- Production's Sculpted and Industrial underside is Rust (ff2ef8511): `filled_base.rs`, then `base_foundation.rs` with Clipper2 geometry in `sloped_courses.rs`. The trial's foot shares that module.
- Byte-parity code is gone ([[shapes-not-bytes]]). From the trial and plate stages: python_text.rs, deleted 2026-11-15 (302cfc0ee), with merge's hash-pin options. From the print preparation every part uses, at Derek's "Yes, remove it" (2026-11-15, d9fe8dae7..020e03b70): `src/json.rs` (everything uses serde_json), `derive::g`, `read_stl_exact`, the Python number forms and the two mesh forms. Every project now writes mesh vertices at nine decimals; the enclosure's used six, so its pieces slice slightly differently (bridges and fill on a couple dozen layers of front-top, plastic within a few percent per layer) while the solids moved under a nanometre. The mesh form alone accounts for it (the before project with only the after meshes reproduces every non-noise group exactly). Derek kept it on 2026-11-15: asked "Keep the enclosure pieces' new, slightly different slices?", he answered "Keep them", so the enclosure stays at nine decimals with its new slices. Kept on purpose: the NPY header, the name-based UUIDs, `%g` in region names (modifier identities), and slice.rs/shared-data cooling.rs recognising the retired petgf_cooling.py hook for Python-era projects.
- `sculpted-plate OUT_DIR` (the Faucet plate session) prepares the standing Sculpted plate in one command over these stages.
- Check a stage change with `hsm-gcode compare A B` (139e0671c), not cmp.

Codex ("Assess dispense face options") iterates the base seam and tip in Rust with Derek. The golden trial folders `.cache/runs/faucet-port-golden-{tip,shaft}` are its inputs; leave them.
