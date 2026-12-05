---
name: nothing-added-to-the-build
description: "Derek's correction of 2026-11-12: the one measure is the time from an agent trying to show him something to him seeing it on the website; never recommend stopping the build, and never add reporting, audit records or checks to the build to surface a problem"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T18:36:41.249Z
---

Never recommend a build-stopping error, and never add anything to the build to surface a problem: no audit record, sidecar, report line or check, however small. The measure is the time from an agent trying to show Derek something on the website to him seeing it there.

**What happened (2026-11-12).** While typing the installed machine's tubes I found that reservoir B's draw tube (`fluid-26`) is left out without a word when its layout ends in an error. I told Derek "a silently missing tube is worse than a failed build" and recommended stopping the build. He answered: "No, that is not true, and our repo should already make this clear. ... Failed build means I don't get to see *any* updates at all. This is the whole reason we have the visual audit on the website to begin with." He added that the old audit talked "about clashes no one could fix easily that didn't seem to matter", never said a tube was missing, and that he was glad it was deleted; and "Yes we need an audit that shows the things we care about (and not the things we don't!) visually to me the human".

I then started building that audit into the build: per-tube failure lists in `tools/hsm/layout-data`, an `audit.rs` writing a `.scorecard.json` beside the machine's model, a new declared output. He stopped me: "Hold on there haas, I don't want *anything* added to my build time please", then "The whole point here, that you seem to not be getting, is that time from agent tries to show me something on the website to the time I see it on the website is all that matters - so you can't just be adding a bunch of bullshit to the build because you misunderstood that." I took all of it back out before anything was committed. His answers are in `hardware/concerns.md` under "Designed and built".

**Why:** `AGENTS.md` already says it in "Speed" and "What Runs Every Time" (no hook, gate, scorecard row, build-stopping assertion or verification step unless he asked for that specific thing). I read "we need an audit" as a request to have the build produce one. My interpretation, not his words: an audit he wants has to cost the build nothing, so it would work on the website from what is already published; he has not asked for that to be built.

**Later the same day.** I asked him whether the machine should still publish, with the site's mark, "when a tube can't be routed" (my wording, which he then corrected: [[say-is-not-routed]]). He answered "Yes, publish it", then: "Yes of course publish it, I thought that was abundantly clear already. I want to see changes. I don't want to not see changes. Not seeing things is the worst." So that question was already answered and should not have been asked: when the choice is publishing with something missing or not publishing, publish, and say what is missing on the site ([[site-status-marks]]). Making a failure leave its part out instead of stopping the build is wanted work, not "adding to the build".

**How to apply:** When something could go missing or wrong in a build, make the build go on without it and let the site say so. Do not propose failing the build, do not ask whether to publish, and do not add reporting to it. Before building anything he describes as a need ("we need X"), ask whether he wants it built now and where it should run. Also mine to remember: internal refactoring of a producer's sources makes the next build rerun that producer and everything downstream for nothing he sees, and moving lines in geometry-making files republishes payloads; that is a cost against the same measure.

Related: [[installed-machine-typed-rewrite]], [[ask-in-his-terms]], [[questions-are-not-instructions]], [[pick-the-metric-yourself]].

Index line before its 2026-11-13 trim: the one measure is time from an agent's change to Derek seeing it on the site; never stop the build or add reporting/checks to it; publish with the part missing and don't ask; "Not seeing things is the worst" (2026-11-12)
