---
name: pancakeslicer-nonplanar-engine
description: "PancakeSlicer 0.4.8 (OrcaSlicer fork, AGPL), the faucet video's slicer: on the Sculpted base its Slant refuses the tilted pose, its optimized field fails, its curved underside curves only bottom shells; its head check takes our head as JSON (2026-11-14)"
metadata:
  node_type: memory
  type: reference
  originSessionId: deb23c60-8c76-44b4-92c5-15fdcb5c53ed
  modified: 2026-11-14T07:00:14.646Z
---

github.com/ZimengXiong/PancakeSlicer is an OrcaSlicer-engine fork, AGPL-3.0, pushed 2026-11-14. Its YouTube explainer (cRSoVq_reGQ) is the video Derek gave the Codex "Faucet" task as the non-planar method to learn from.

Read through `gh api` on 2026-11-14, not run:
- `engine/src/libslic3r/Nonplanar/` holds ConformalBottom, ConformalSupport, ConformalLayers (max angle, ramps, a level anchor), DeformSlice (layer fields: deform the mesh, slice, map back inside the engine), HeadEnvelope (head boxes, per-azimuth slope limits, a `calibrated` flag, `from_slope_star` fitting from a reading) and FlowMod. What each does on a real part is inferred from names and headers.
- `server/method_capabilities.json` modes for 3-axis printers: auto, manual, nonplanar_top, smooth_morph, slant, conformal_layers, oneshot, plus wave modes. Multiplanar and field need rotary axes.
- Its README lists H2D, H2D Pro, H2C and X2D as "very limited/not recommended" for curved tops because of the second nozzle. Its `bambu-h2d.json` head is uncalibrated ([[published-h2c-head-models]]).
- It ships as an unsigned Mac app and a ghcr.io Docker image.

Run here on 2026-11-14 (0.4.8, Mac zip from the GitHub release; the unpacked app was deleted after the comparison, so download it again to rerun):
- The engine is `PancakeSlicer.app/Contents/Resources/engine/nonplanar_slice_tool`, an ad-hoc-signed arm64 CLI: `--vendor BBL --printer "Bambu Lab H2C 0.4 nozzle" --process "0.24mm Standard @BBL H2C" --filament "Bambu PET-CF @BBL H2C" --profiles <engine>/resources/profiles --datadir DIR --set key=value ... --json R.json --head-out H.json --gcode-3mf OUT.gcode.3mf -o OUT.gcode MODEL`. It writes numbers without leading zeros (`E.0234`), with Bambu-style `; FEATURE:` and `; Z_HEIGHT:` comments that `hsm-gcode view playback` reads.
- It always sets an STL down on the bed; `--floating` only reports road in the air.
- On the Sculpted base in the trial pose (resting on one corner of its 15° rim): Slant stops with "floating above the bed with an empty first layer" in either direction; `nonplanar_deform=optimized` fails to slice the deformed mesh and curves top shells only; manual mode with `nonplanar_support_interface=1` and `nonplanar_bottom_shells=2` slices in about 12 s but curves only the two bottom shells along the face, over sparse flat tree support, and reports the main underside as covered by flat bottom layers.
- `nonplanar_head` accepts a JSON path in its `orca.head_envelope.v1` box format; `scripts/head_from_hsm.py` in `.cache/runs/pancakeslicer-compare-20261114/` converts our left-active height map (body boxes from 2 mm cells; its nozzle, sock, carriage and gantry kept); `scripts/section.py` plots any slices' roads crossing a plane, and the run folder goes with the cleanup after three idle days.
- Its slant report gives the steepest clean slant per direction (`head_limit_deg`). For layers descending toward +Y (the Sculpted base's mounting face at production yaw): its own head 15.2°, our H2C reference 20.9°. Toward −Y: 21.5° and 21.7°.
