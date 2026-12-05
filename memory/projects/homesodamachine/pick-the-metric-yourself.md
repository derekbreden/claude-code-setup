---
name: pick-the-metric-yourself
description: "Derek won't choose measurement methods or metrics; agents pick one they can actually get, aimed at large improvements, truthful over precise, and use it (2026-11-03)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e9318de2-f377-4fed-a54d-e109e9620db7
  modified: 2026-11-06T00:28:42.118Z
---

When the work needs a way to measure something, such as whether a speed piece is faster, decide it and use it. Don't offer Derek the choice of metric or method.

**Why:** Derek, 2026-11-03, after I asked whether the exporter should be re-timed with CPU seconds: "I don't want to be involved at this level of detail. I expect you all to find the most expedient and accurate (not precise!) manner to measure large improvements." By accurate he means truthful to the original. "Pick a metric that you can actually get, one way or another, and use it, and don't make me pick for you when ya'all doing this work have far more information available about what the options and tradeoffs are."

**How to apply:** Choose a robust metric that is cheap to get. The speed metric itself is defined in tools/hsm/conversion.md › Speed work; read it there, not from this note. Derek, 2026-11-05, on enclosure edits rerunning the build: "Most of our edits involve this, and will likely continue to do so." Then, on cold builds: "maybe it is not really cold I am thinking of then. Because I recall a time not long ago when it was under 10 minutes, and it was only a couple months before that it was under 5 minutes." Never quote an estimate as the build's time: an unmeasured "about an hour" for an empty-cache build was taken as the build he sees, while that day's real builds (Bazel's kept profiles) ran 49 s to 5.5 min. Ignore differences within about 10%. Have the agent doing the work decide the outcome under that rule, and report the result, not the method. Related: [[re-recommend-when-findings-change]], [[more-agents-goal]].

Wall and peak memory are not stable enough for one-run claims. On 2026-11-04 the same machine-checks program on the same inputs ran 149 s / 526 MB and then 95 s / 1,076 MB, so a commit (b4539b485) claimed a peak-memory cut that wasn't there. Never use a run with `sample` attached as the before number. Engine run records (~/Library/Caches/hsm/parts/runs) from different sessions interleave; tell your run's programs apart by their start and end times.

Index line before its 2026-11-13 trim: Derek won't choose metrics or methods; pick one you can get, truthful over precise, aimed at large wins; never quote an estimate as the build's time (2026-11-05)
