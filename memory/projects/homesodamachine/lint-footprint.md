---
name: lint-footprint
description: Measured time and peak memory of hardware/scripts/geometry_lint.py per enclosure piece on this 8 GB Mac (2026-10-20)
metadata:
  node_type: memory
  type: reference
  originSessionId: 54ea9fbb-5c45-4109-902d-33a0b4389ff3
  modified: 2026-10-29T08:07:26.102Z
---

`/usr/bin/time -l tools/cad-venv/bin/python hardware/scripts/geometry_lint.py <piece>.stl --all`, one piece at a time, 2026-10-20, with swap already at 2.6–2.8 GB and Codex sessions running:

| piece | facets | wall time | peak RSS |
|---|---|---|---|
| front-bottom | 276k | 15 s | 1.44 GB |
| front-top | 540k | 19 s | 1.59 GB |
| back-top | 616k | 29 s | 1.85 GB |
| back-bottom | 767k (826k before the letters' relief stopped being meshed twice) | 58–60 s (102 s at 826k) | 1.4–1.7 GB |
| pump-cartridge | 191k | 11 s | 1.45 GB |
| receivers, keepers, cap, cradle, frame, covers | < 50k | 1–3 s | 0.4–0.9 GB |

Swap grew by about 0.2 GB over the whole set. The baseline is about 0.4 GB, and memory does not scale linearly with facet count. The whole-appliance build (`hardware/manifold-layout/enclosure_assembly.py`) is far heavier and was not measured. See [[diagnosing-slow-agents]].

The cold-core foam shell (48k facets) took 389–486 s and peaked at 0.9 GB on 2026-10-29, with swap at 7–9 GB and other sessions building; its time doesn't follow its facet count.

The header's "N findings" counts ranked `thin`/`ledge` rows whether answered or not. With `--all`, an answered row has an `answered:` line under it, or, for `sliver`, `· answered` in its class tag with the reason on the same line.
