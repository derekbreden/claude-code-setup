---
name: float-petg-jacket
description: "Sealing the ASA Aero level float in PETG, opened by Derek 2026-11-13: what the record already holds (a never-printed September PETG-shell design), the trade of skin thickness against float height, and the three-capsule plate I proposed, awaiting his word"
metadata:
  node_type: memory
  type: project
  originSessionId: f08a8255-97ac-445e-9478-10dd59e4e1e7
  modified: 2026-11-13T09:28:09.249Z
---

On 2026-11-13, after I had raised three times that the level floats are bare ASA Aero in the drink (the maker calls it unsuitable for food contact), Derek wrote: "Let's talk about what it takes to seal it in PETG ... and let us discuss how we want to go about getting the PETG sealed around the ASA Aero, considering all that we know so far. Tell me what real print or test print you would like us to do next." So it is work to do, not a row for `hardware/concerns.md`.

What the record already holds (read before redoing it):
- `hardware/printed-parts/cold-core/magnetic-float/petg-shell.md` and `petg-bench-reference.md`: a September design of exactly this, a clear PETG shell (3 mm walls, 1.8 mm bore lining) closed over foam at a pause, the foam pressed in level with the rim. Its envelope had to grow to 36 x 60 mm to float. The shell was never printed; only its foam core and insert were, on the night of 2 to 3 October. Its recipe (0.6 mm nozzle, textured plate, ironing) predates October's reservoir lessons. Its generator and STLs (`body-petg`, `body-aero`, `insert-aero`) are still in the tree.
- 3 October: Derek chose "no PETG" and the one-piece Aero float with the magnet pushed in at a pause; his report of that print is in `all-aero/physical-observations.json`. Level with the rim was too tight for the first covering layer.
- Foam density and water uptake were never measured; the designs assume 0.55 or 0.65. The slicer's feed accounting for the Aero insert works out near 0.51. Carbonator: 43.5 psi working, 125 psi relief; the one printed-PETG pressure result on record is a sphere whose threaded port wept at 5 psi or less.
- Tools he owns for testing: a vacuum chamber with a glass lid and a vacuum pump, a hydrostatic test pump with a gauge, a scale that reads to a tenth of a gram.

My arithmetic (it reproduces the record's 4.96 g): at 36 mm wide, float height for 5 g of spare lift at foam 0.46 / 0.55 / 0.65 is 24 / 28 / 36 mm with a 0.8 mm skin, 31 / 37 / 49 mm at 1.6 mm, 48 / 60 / 85 mm at 3.0 mm. Today's float is 28 mm. A hollow 3 mm PETG float of today's size would have about 5.8 g of lift, so the foam costs lift and need not be solid.

What I proposed, not yet approved when this was written:
1. No print: weigh a dry Aero float (photo of the scale); its volume is known, so the weight gives the foam density (about 18 / 20 / 23 g at 0.46 / 0.55 / 0.65). Soak it and weigh again for uptake. (Reading how proud it floats in a glass was dropped: a light float tips over off its rod.)
2. One plate of three clear PETG capsules on Mark 1, reservoir recipe unchanged, each with the reservoirs' 3 mm floor so all three pause at one height; outer wall, centre tube and roof 3.0, 1.6 and 0.8 mm; the same white Aero ring in each (September's `insert-aero` as drawn), dropping in rather than pressing in, its top a layer or two below the rim. Three rings print first on Mark2.
3. Test: capsules held under dyed water in the vacuum chamber at a partial vacuum (a full one boils the water); bubbles show where a leak is, and dye pushed in on release shows on the white foam through the clear skin. Then weeks in syrup.
4. The carbonator float after the reservoirs, with a pressure soak of its own.

Related: [[print-book-sample]], [[measure-by-rig-not-by-hand]].

Index line before its 2026-11-13 trim: sealing the Aero float in PETG, opened by Derek 2026-11-13; September's unprinted shell design, skin thickness against float height, the three-capsule plate proposed and awaiting his word
