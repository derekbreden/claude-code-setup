---
name: concerns-told-2026-11-28
description: Four concerns told to Derek on 2026-11-28 when he asked what else is overdue; item 1 (wet tests before the pour) answered and landed, the leak item became a detection design, the cylinder and flame rating unanswered. Also where the 80 rows cut from concerns.md on 2026-10-24 can be read
metadata:
  node_type: memory
  type: project
  originSessionId: fc314ac8-4015-4a3f-8f9e-30ba8a99776e
  modified: 2026-11-28T22:23:34.874Z
---

On 2026-11-28, after agreeing that screwing the cold core down was overdue, Derek asked: "what else are we not doing here that is overdue and not being addressed?" I told him four, each chosen as physical and cheap in the way the loose core was. He had not answered any of them when the session ended, so by `hardware/concerns.md`'s own rule they still have to reach him, and none belongs in that file until he answers.

1. The wet things are buried untested. Answered: he told Astra "Please ensure this item 1 is addressed in our assembly instructions", and 2eb7488a0 added a bubble check of the plumbed carbonator and an overnight wet test of each reservoir before the pour.
2. House-pressure water with nothing watching. The inlet fitting, ASSE 1022, tee and regulator stand at house pressure and V-A and V-K are downstream of them; no wiring or firmware senses water. He had a front-removable leak tray modelled on 2026-10-04 ("Yes — model a front-removable tray"); it went to git history on 2026-10-10 (69bed61b8) and nothing entered the machine. He turned this into a leak-detection question (collect and sense, small changes): the lid groove and floor sump concepts (`tools/hsm/sandbox/examples/leak_catch.rs`, the "Leak catch in 3D" page in [[interactive-3d-artifact-recipe]]). Only 13 of 24 lid drip points fall inside the groove's U; a catcher in the lanes beside the core was offered and not yet answered.
3. The CO2 cylinder stands loose beside the machine; I found nothing in the install guide that holds it.
4. What burns. The mains splices and the compressor's relay (a 10 A Teyleten hobby module) sit in printed PET-GF wells; no document in the tree gives a flame rating for the PET-GF or the foam, and I found none on Polymaker's pages.

I also told him the ten core screws he is moving under the enclosure floor are black-oxide steel (BOM §13, SVLING class 12.9).

The 80 unanswered rows removed from `hardware/concerns.md` are in `git show d19d59a16^:hardware/concerns.md`. That commit carries his words on why: "you're really bad at qualifying what is a legitimate concern and what is not ... You need to TELL ME the concerns". The loose cold core was not among the 80. `hardware/mechanical-qualification/loads-and-retention-review.md` never took the cold core as a load case. Related: [[cold-core-stands-rework-in-flight]], [[check-history-before-calling-open]].
