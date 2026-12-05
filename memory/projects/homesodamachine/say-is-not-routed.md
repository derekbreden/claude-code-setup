---
name: say-is-not-routed
description: "Say a tube, wire or part \"is not\" routed or made, never \"can't be\" or \"cannot be\": the build only knows its written route ended in an error, and no check should try to decide whether a route is possible (Derek, 2026-11-12)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T21:44:21.666Z
---

Say "is not routed", "is not made", "is not in the machine". Never "can't be routed", "cannot be made", "could not be laid out", in chat, in a question to Derek, in a site label, in a comment or a doc.

**What happened (2026-11-12).** After making the machine build without a tube whose layout or sweep errors, I asked him "Do the same next for a wire that can't be routed?" and had written "a tube that can't be made" throughout. Derek: "I'd love to click "Yes, wires next" but I just can't when you say "can't be routed". I think the only thing your audit could possibly answers is "*is* not routed", not "can't be" ... like ... can't be, especially for a wire, and considering the fact that "routing something" means making room for its route ... please don't pretend that is what you're checking, because it's not, and it would be a really heavy resource intensive check for you to try, and that would be even further from what I want ... so just say "is not" instead of "cannot be"." Then: "This is true of the tubes too ... you said "can't be made" ... and it's just ... really aggravating, why would you even say that?"

**Why:** The build runs the one route written down for a tube or a wire. When that ends in an error, all that is known is that the thing is not routed. Whether it could be routed depends on making room for it, which is design work nobody ran a check on. "Can't" claims a result nothing produced, and it suggests a search for a route, which would be heavy on this Mac and is the opposite of what he wants from the build. My reading of why I wrote it: I narrated an error return as an impossibility because it sounded more definite.

**How to apply:** Describe what was observed, in the present tense: "is not routed", "the build left it out", "its sweep ended in an error". Check a question or a button label for "can't" and "cannot" before sending it. Do not propose or build anything that tries to find out whether a route exists. His words are in `hardware/concerns.md` under "Designed and built".

Related: [[nothing-added-to-the-build]], [[site-status-marks]], [[ask-in-his-terms]].
