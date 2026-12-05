---
name: reading-a-plate-recipe
description: "Quick reads of what a faucet plate archive commands: the cooling-stage marker, where per-object settings live, tying a Mark2 job to the one before it, object ids, stage comments (2026-11-14)"
metadata:
  node_type: memory
  type: reference
  originSessionId: bd2be6c8-2902-4826-94aa-d54fdd535ab4
  modified: 2026-11-15T05:11:49.390Z
---

Found out on 2026-11-14 while comparing four complete Sculpted faucet plates (Mark2 tasks 1440074146, 1441898884, 1444586315, 1444820141) and one October plate.

- A plate that went through the PET-GF bridge-foundation cooling stage (`tools/hsm/shared-data/src/cooling_foundation.rs`) starts with `; HSM bridge-foundation cooling` and ends with a `; HSM bridge-foundation result:` JSON line giving the moves it changed and the seconds it added. `grep -c 'HSM bridge-foundation' plate.gcode` returning 0 means the stage did not run. The seven-courses plate, sliced with the Bambu CLI inside a trial chain, had 0; the October plates predate the stage and also have 0.
- A `.gcode.3mf` carries only plate-level settings in its G-code header. Per-object settings, such as the faucet base's scarf seam (`seam_slope_type`), are in the editable project's `Metadata/model_settings.config`. A project rewritten with ElementTree has the moved settings after the object's `<part>` children, so a reader that stops at the first `<part` misses them.
- On the complete faucet plates the G-code object ids are 1901 base, 1902 tip, 1903 cover, 1904 mounting plate, 1905 lever. Trial plates mark their stages with `; HSM_PHASE:` and `; HSM_NEXT_GROUP:` comments; the planar plates have neither.
- "Outer wall" in the G-code includes the bore-side perimeter, so a slow stretch has to be placed by radius before calling it visible.
- A `launch.json` written while the printer is in PREPARE still shows the previous job's `layer_num`. That tied the plug-ramp job to the Nov 13 job before it on Mark2.
- Archived print folders come back with `git show <rev>:<path>`. `hardware/printed-parts/faucet/sculpted/prints/2026-11-14-rear-base-oval/physical-result.json` lists archive paths and revisions for the October and November plates.
- Outside-wall speed by height for one object across several plates was written as a throwaway twice in one evening (Codex's `measure.py`, and `profile.py`/`slowshare.py` in a session scratchpad). `hsm-gcode speeds` reads one place per layer.

- A faucet trial plate sliced straight with the Bambu CLI and then stitched by `sculpted-trial` skips what the standing path does around the slice. Three counts show it in the plate's G-code: `HSM bridge-foundation` (the cooling stage), the share of the tip's last two centimetres laid with the fan on (the tip-end cooling, `finish-selection.json` `tip_end_cooling`), and `^M73 L`, `^M991`, `^M1003`, `^M73 P` (the slicer's layer-change commands, which a stitched plate drops unless the sequencer writes them). The 2026-11-14 seven-courses plate had lost all three kinds; `sculpted-trial cool-tip-end`, `progress` and `petgf-cooling` put them back on the restored plate (Mark2 task 1445263169).
- Bambu Studio 02.08.02.61 reads the four overhang speeds as points on one curve (wall speed at none, then the 10, 25, 50 and 75 percent points), so a wall with any overhang at all is already slowed. A height range that changes overhang speed on one object makes the slicer rebuild that object's tree supports from the bed.
- `hsm-gcode view playback SLICE --layers A-B --inline` numbers a stitched plate's layers by its course groups. Wrapped in a bare HTML page, its output plays in the built-in browser from a `file://` path, and `window.__hsmPlayback.seek(t)` moves it.

Related: [[shapes-not-bytes]], [[print-footage-analysis]], [[codex-rollout-shows-the-work]]
