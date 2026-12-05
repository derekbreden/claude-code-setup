---
name: interactive-3d-artifact-recipe
description: "How the 2026-11-28 leak-catch page was built: sandbox NPZ + the machine scene's shared mesh files, Blender thinning, base64 text (the artifact host refuses .bin), three r147 with stencil-capped cuts"
metadata:
  node_type: memory
  type: reference
  originSessionId: fc314ac8-4015-4a3f-8f9e-30ba8a99776e
  modified: 2026-11-28T22:23:29.949Z
---

Built for Derek's 2026-11-28 ask for interactive 3D views and cross sections of the leak-catch proposals; the working copy is `.cache/runs/reservoir-reed-rib-2026-11-28/interactive/` (extract.py, decimate.py, pack.py, page/), which a cache sweep can remove. Published as the private artifact "Leak catch in 3D", slug b338cd74-39b5-481a-80e6-bdfe09e5cc6a.

- Concept bodies: the sandbox `show()` writes `<name>.step.npz` with `V{i}` f64, `T{i}` u32, `names` and `colors` as JSON bytes; read with numpy.
- Real parts: `hsm where` (no pattern) lists all 753 solids with `asset`, `triangles` and an optional `transform` (rows of [R|t]). Each asset is `.cache/meshes/scene-assets/<sha>.mesh`: u32 header length, JSON `{"meshes":[{pos,idx,nrm,fac:[byte offset, count]}]}`, then data (pos f32, idx u32). Several members share one asset; match a member to its mesh by triangle count in order. Check the transformed bounds against `min_mm`/`max_mm`.
- The valve models are about 750k triangles each. Blender 5.1 is at /opt/homebrew/bin/blender; `blender -b --factory-startup --python` with a DECIMATE collapse modifier thinned 4.9M to 314k triangles in 11 s.
- publish_files refuses `.bin` ("renaming does not convert it"); base64 in a `.txt` file and `atob` in the page works. three@0.147.0 is the last with UMD `examples/js/controls/OrbitControls.js` on jsdelivr.
- Cuts: one clipping plane kept always (far away when off, so no shader recompiles), and per closed body a back/front stencil pair plus a cap plane (three's webgl_clipping_stencil pattern). Only kernel solids are closed; thinned parts get DoubleSide and no caps.
- Local check: a `leak-catch-page` entry in the git-ignored `.claude/launch.json` serves page/ on 8766. A hidden Browser pane pauses requestAnimationFrame, so `__vizReady` stays false until a screenshot.
