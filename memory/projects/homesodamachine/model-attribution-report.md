---
name: model-attribution-report
description: The Data artifact charting which models wrote main (2026-11-27); its commits file is a fixed snapshot; where the script lives and how to refresh it
metadata:
  node_type: memory
  type: reference
  originSessionId: 18d89e8f-bdea-4f92-957a-40bd8edf8f13
  modified: 2026-11-27T09:23:54.959Z
---

"Which models wrote Home Soda Machine": https://claude.ai/artifact/SMHFTNKf1AfsGQDBbUAwnq (slug `cd495b18-0e1f-484e-8e48-7aa19d171cd2`, Data type), made 2026-11-27 for Derek's ask for pie charts by lab, model family and model (all time and the past three months), by commits and by lines of code, and a profile per model with a pie of what its commits changed.

Its one dataset is an uploaded `commits.json`, fixed at main `e27661819a`. The script that wrote it, `commits.py`, is in that file's meta, readable from the page's Sources: run it from the repo root, upload the output with `upload_asset`, and point `datasets/commits` at the new `/_blob/` url with a new `updated`. The page itself is `files/index.html`, `files/report.js` and `files/report.css` in the artifact's store, written with `db_write`; the scratchpad copies vanish on reboot. Its shares are `dash.calc`s in report.js.

Counting: a commit's model is its `Model:` trailer, else its note on `refs/notes/model`, else its `Co-Authored-By` line. The build's own commits are left out. Lines of code are capped per commit at the 99th percentile. Areas come from path rules in commits.py; a `tools/hsm` crate named for a part counts as Parts. The page's numbers came out as: 88.6% of 11,551 commits name a model, May the weakest month at 65%.

Related: [[tracing-provenance-in-transcripts]], [[what-a-session-loaded]].
