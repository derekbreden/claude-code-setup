---
name: slim-tree-stands-under-its-roof
description: "What Bambu's Tree Slim does with a support target: trunk under the middle of the roof, foot ~8.5 mm wide 38 mm down, blockers don't steer it; how a trial slice is run (rear corner, 2026-11-19)"
metadata:
  node_type: memory
  type: project
  originSessionId: cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc
  modified: 2026-11-20T05:04:39.993Z
---

What the slicer does, read off eleven slices of the rear-equipment corner on 2026-11-19 (BambuStudio 02.08.02.61, `tree_slim`, `tree(manual)`, branch distance 3, diameter angle 5, support line 0.62, xy distance 0.5):

- A tree's trunk comes down under the middle of its roof's extent. Area does not weight it: a roof with two thin arms reaching the far edge put the trunk where a full roof did.
- A support target box becomes roof about 1.3 mm past the box on every side (the record's boundary overlap plus the slicer's own spread).
- Between road centres the trunk is about 1.6 mm wide plus 0.175 mm per mm below the roof. The plastic is one line width wider.
- A tree rooted on the model is not steered away from the model. Its outline is clipped at the xy distance, and below an overhang it grows back to its full circle, so a trunk passing a catch ends with its foot under the catch.
- Moving a target's edge by 0.1 mm moved the trunk by nearly 1 mm in one pair of slices.
- A support blocker or a `support_free_regions` box does not keep a tree's body out. The review's count is what reports it.

How those slices were run with no source edit: the coupon's `parts/rear-equipment-corner.print-features.json` target was changed in place, `enclosure-print-prep rear-equipment-corner --printer Mark2 --output <scratchpad> --slice --review` was run, and the file was restored. `preparation.json` gives `build_rotation`, `source_center_mm` and `translation_mm` for mapping the G-code's support roads back to machine coordinates. One slice takes about four minutes.

In flight on 2026-11-19: the meter's aft shoulder stands over the Pisco receiver. The slot between the Pisco's east catch and the flank is 10.1 mm wide, and a tree's foot there is 8.7 mm. Derek asked for a tree in that slot with its foot clear of the catch ("so I can actually post process (physically remove) this support that we need"). No target carried the shoulder's open west edge and also stood clear. The committed target supports that edge from a tree standing on the Pisco receiver's underside; rays in the scene gave 0.6 mm of air between the cradle's rim and the regulator at the fore end of where it rests and 1.3 mm over the rest. I put the three arrangements to him and recommended the committed one. He answered: "The trees printed on things do leave behind circles that are visible, but the surface is smooth - no special avoidance of fitted surfaces is necessary." I took that as keeping the committed target; he did not say "keep it" in those words. His answer is a row in `hardware/concerns.md` (7fa5addbb). The same night the session "Agent handoff and commit cleanup" asked him whether his Nov 15 reply was about the Pisco's wing-tip cavity and he said "Yes. Precisely."; that session redrew the review's no-support zones as the pockets under the catches.

The site's Print tab does not follow the geometry: `print-playbacks/catalog.json` names a saved replay per material, and nothing regenerates one when its part changes. The back-top's was the Nov 18 slice until it was re-sliced. Since cc90a5381 `node tools/print-plan.mjs <plate folder> --material HSM-…` republishes a plan from a re-sliced plate.

On 2026-11-20 the back-top plan was republished after the rear relief was run to the rim (432455973). Derek answered "Yes, start it" on 2026-11-20 and Mark2 took the corner coupon and its three covers at 16:49 CST as task 1467454877 (`hardware/print-tests/rear-equipment-corner/prints/2026-11-20-mark2/print-job.json`, f71c0b937). His words on the printed article are still to come.

The slicer facts and the trial method above are not in the repo. Related: [[whose-decision-before-keeping]], [[re-recommend-when-findings-change]].
