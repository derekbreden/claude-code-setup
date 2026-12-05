---
name: site-status-marks
description: "How Derek wants the site to say something is broken (2026-11-12): a small green check or red x that covers and pushes nothing, with the issues behind a click on the x; my large notice over the model was wrong"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T18:36:49.025Z
---

When the site says whether something is broken, it is a small mark: a green check when things are good, a red x when they are not, and a click on the x shows the issues. It covers no other control and moves nothing on the screen.

**What happened (2026-11-12).** For a machine missing a tube I first built a red notice across the top of the 3D canvas. Derek: "regarding the audit that tells me something is broken, I do want to see it, and I want to see it red, but it should be small and unobstrusive and *NOT* covering anything else or pushing anything else on the screen. Basically a green check when things are good and a red x when they are not, and I can click the red x to see the actual issue(s)."

What I built from that (3504b18c7): `web/public/js/viewer/missing-parts.js` puts a round mark above Reset view on the machine's model, absolutely placed so nothing moves; the list opens only on a click. The theme's `--err` is a pale salmon on the dark viewer, so the mark uses a plain red and green of its own. His words are in `hardware/concerns.md` under "Designed and built".

**Why:** He wants to see the problem, in red, without it taking the screen from the model he is looking at. My interpretation: the earlier scorecard badge he was glad to see deleted failed on content (clashes nobody could fix), not on being a badge.

**How to apply:** For any status the site shows about a model or a build, start from a small check-or-x in a spot nothing else uses, details behind a click. Check at phone width that it meets no other control. Don't lay banners, bars or panels over the model unless he opens them.

Related: [[nothing-added-to-the-build]], [[what-the-site-draws]].
