---
name: derived-file-leftovers
description: "Why derived files sit modified in the shared tree, and how to clean them (2026-11-14): local print builds write different bytes than the derive workflow; since 4c16c4060 the landing takes main's copy of generated files instead of merging them"
metadata:
  node_type: memory
  type: project
  originSessionId: deb23c60-8c76-44b4-92c5-15fdcb5c53ed
  modified: 2026-11-14T19:02:59.104Z
---

On 2026-11-14 Derek said of conflict markers in an install-guide SVG that had piled up since 11-12: "it is just you and this other Codex session. This is something you need to clean up or it does ... there is no "someone else" to be responsible here." Every leftover in the tree is ours to clean.

What makes them:
- A local print build writes every changed declared output into the tree ("carried ..."). Local publishing reads them there.
- `.github/workflows/derive.yml` rebuilds everything daily (08:00 UTC) and commits only `--derived-only` outputs: ledger, docs, deck, print-features. Part outputs (numbers JSON, STLs, assembly facts) land only when a session commits them with its source change. 8466e41fd didn't, so rear-identification.numbers.json stayed stale.
- Kit-art SVGs and STL bytes come out different on this Mac than on the Linux runner, with the same geometry in a different order. A local build therefore always re-dirties workflow-owned files.
- The post-commit landing (`tools/hsm/git-tools` `settle`) three-way merges main's copy into a dirty text file, and writes conflict markers when both sides changed. It warns "CONFLICT MARKERS: ... resolve and commit this path". Binary files are left alone.

Cleanup that worked:
- Restore workflow-owned files to HEAD.
- Regenerate stale part outputs with `tools/run -- hsm-print-build -- //:target ...`, then commit the ones with real content changes; restore the ones that differ only in bytes.
- Delete regenerable untracked leftovers (AGENTS.md says without asking).
- Commit evidence a record names, such as a trial's launched .gcode.3mf.

Fixed at Derek's "Yes, fix it" (4c16c4060): the landing now gives a file in some producer's graph.json `writes`, and in none's `rewritten`, main's copy when both sides changed it, text or binary. The ledger documents a producer rewrites still merge as text. Dirty generated copies still appear after a local build until main's next copy lands.

`hardware/manifold-layout/machine-export-physical.numbers.json` is untracked and stale (11-06), and no producer writes it. `enclosure-print-regions` (heat-set-review/print_regions.rs) still reads it as PLACEMENT, so it was kept.
