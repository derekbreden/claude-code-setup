---
name: say-what-was-held-still
description: "When a new feature is squeezed between existing tubes or parts, work out what moving a neighbour would buy and tell Derek which positions were held still and what that cost, before calling it a recommendation (2026-11-20)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc
  modified: 2026-11-21T01:12:48.017Z
---

On 2026-11-20 the lid's aft snap pair for reservoir A was drawn with every tube route and part held where it was. That fused one clip's wing to the other clip's post. Derek, on seeing it:

"I see that one wing there is going to be restricted from bending because of its fusion to a larger body. I am okay with this - but it makes me wonder if you compromised to avoid shifting any position of anything at all. Is what you produced just now your recommendation for how those tubes should be held near there?"

**Why:** he had not asked for positions to stay put. Holding them was the session's own unstated choice, and it shaped what he would print. Earlier commit trailers carry the same theme in his words: "The problematic things are not moving too many things - the problematic thing is moving the wrong thing to the wrong place." (2026-10-27) and "And in fact, larger movements are okay too." (2026-10-31).

**How to apply (my reading, not his instruction):** before building a feature into a crowded spot, measure what pins the spot and what a shift of each neighbour would buy. In the report, say which positions were held and what that cost, and give the recommendation with positions free. Look for a fit he has already settled for the same case: his east-wall tube snap has one wing fixed on a corbel, and the wing settings and his words are in its commits (`git log -- hardware/print-tests/tube-snap-corbel`).

Related: [[re-recommend-when-findings-change]], [[questions-are-not-instructions]], [[check-history-before-calling-open]].
