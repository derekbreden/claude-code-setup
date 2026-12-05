---
name: defects-before-thickness
description: "When Derek says \"slivers\" or \"defects\" he means visible artifacts on the piece (bumps, smears, crescents), not thin-wall readings; fix those first and show them on the piece itself"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 54ea9fbb-5c45-4109-902d-33a0b4389ff3
  modified: 2026-10-22T06:05:22.161Z
---

When Derek says "slivers" or "defects" he means visible geometric artifacts on the printed piece: a boss's round poking 0.25 mm past a flat bar (2026-10-22, relay 2's bar on back-top), smears, crescents, stray lands. He does not mean 2 mm wall readings from the `thin` class, which he sets aside.

**Why:** Derek, 2026-10-22: "we really don't want to waste time chasing 2 mm thickness edges when we still have 'bumps' or other defects to solve." A whole session went to thin readings while the bumps he was pointing at went unseen, and the lint had no class for them.

**How to apply:** Look for what he looks at: run the lint's `step`, `bump` and `sliver` classes first, and treat `thin` as a ranking for him to call. Point at a feature with a site link (`pick_text.link()`, a `box:` or `face:` pick with quoted words) rather than a cross-section; he asked to see things "on the printed piece itself as I see it in the real world". See [[trace-a-face-to-its-cut]] and [[lint-footprint]].

Index line before its 2026-11-13 trim: "slivers/defects" means visible bumps, smears, crescents on the piece; run step/bump/sliver first, thin is his call; show it via a site link
