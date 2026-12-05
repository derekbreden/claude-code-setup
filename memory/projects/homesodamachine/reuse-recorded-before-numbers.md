---
name: reuse-recorded-before-numbers
description: "Before asking anyone to measure a step's \"before\", look for it already recorded (the commit that made the step, tools/hsm/conversion-results); re-measure only if the step's inputs changed since"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3c1b4b6b-0dc3-4d92-ba05-b37de0e33971
  modified: 2026-11-06T04:21:20.724Z
---

On 2026-11-05 I told the enclosure session to measure its step "before and after". It began rebuilding 26d6da2b9's crate, a private engine store and a staged workspace, about half a GB under .cache/runs, to re-time the old step. Its own commit, 6d64d3357, made an hour earlier, already held both sides on the same fixed inputs: CPU, wall, peak memory and the recompile after a recipe edit. Derek: "Do we really not have those old numbers recorded already? why does it need to re-run old things?"

**Why:** a re-measurement of something already measured is waiting on the machine for nothing, and the Mac's time is the cost Derek cares about (AGENTS.md ## Speed).

**How to apply:** before a brief asks for a before-number, look in two places:
- the message of the commit that converted or last changed the step (`git log -- <step's program>`);
- `tools/hsm/conversion-results/`.

Then check that the step's inputs haven't changed since: intersect its graph.json `reads` with `git diff --name-only <that commit> HEAD`. If nothing changed, the recorded number is the before, and only the after is measured. Related: [[pick-the-metric-yourself]].

Index line before its 2026-11-13 trim: a step's before is usually in the commit that made it; check its graph.json reads against git diff, and measure only the after (2026-11-05)
