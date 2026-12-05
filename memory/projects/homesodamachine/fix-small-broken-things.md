---
name: fix-small-broken-things
description: "Small broken things found in passing (stale wording, a wrong catalog binding, a stale alias, a leftover dimension) get fixed and pushed in the same turn, not reported or asked about first (Derek, 2026-11-03)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f2959116-8e91-41bf-b9fc-681c75790cf9
  modified: 2026-11-27T09:40:00.000Z
---

When a small broken thing turns up while working, fix it, commit it and push it in the same turn. Don't stop to describe it or ask whether to fix it. The closing message can mention it in a line.

**Why:** Derek, 2026-11-03, after a closing message listed a stale tile bore as "a concern, not fixed": "Please fix that as well. Stop telling me about small broken things and just fix them." Each report spends his attention on something that only needed doing.

**How to apply:** Small means the fix is clear and contained. Examples are a doc line naming a retired part, a catalog record pointing at a superseded file, or a fallback alias pointing at the old fitting. These still go to him first:
- A design change that alters what gets made.
- Retiring something active that may be unused ([[active-process-line]]).
- A finding that changes something he approved ([[re-recommend-when-findings-change]]).

Before fixing, check the claim against the source that makes the part. On 2026-11-03 the "Ø17.3 CO2 tile" turned out to be right on the machine (rear_identification.py, Ø13.856). Only the part numbers pointed at bulkhead_ring.py's superseded plates.

Index line before its 2026-11-13 trim: stale wording, wrong catalog bindings, stale aliases: fix and push in the same turn; design changes, retirements and changed recommendations still go to Derek (2026-11-03)

2026-11-27, about 03:30, after my report named "your install" and asked whether to remove a 131k window cap I had set in his OpenCode settings: "What is this about? What is "my install"? What even is this that you are referring to? I don't want to be involved at this level of detail, if something is broken please fix it ..." The same holds for settings and tooling I set up for him: fix it and say in a line what changed, in his terms (what he sees or uses), not the setting's name.
