---
name: board-change-from-worktree
description: "A main-board (pcba.tsx) change made in a worktree — push.py won't push there, the fab set is only the order set once rendered at the landed commit, and it reaches the site only via the main checkout's out/"
metadata:
  node_type: memory
  type: reference
  originSessionId: fb46ec30-13da-401c-9f17-05545adfd2d8
  modified: 2026-10-19T20:05:45.750Z
---

Observed 2026-10-19 landing the R28/R29 sense-resistor change from a `.claude/worktrees/` checkout.

- `tools/push.py` exits 0 without pushing in a linked worktree ("a linked worktree is not a checkout to push from"). Landing from the worktree was `git fetch origin main && git rebase origin/main && git push origin HEAD:main`.
- A fresh worktree has no `hardware/pcb/pcba/node_modules` or `tools/cad-venv`; symlinks to the main checkout's copies render fine (both are gitignored). `board-3d.py --cache-dir <main>/hardware/pcb/pcba/.cad-cache` reuses its STEP cache.
- The board's silk stamp is the date + short SHA of the last commit touching `hardware/pcb/pcba/` (`+` when that source is dirty), so a render before the push (or before a rebase) stamps the wrong commit.
- `hardware/pcb/pcba/out/` is gitignored at the root. The bundle and site take it from the main checkout's disk at the next `publish_now.py` (post-commit there); with no dev-server running, nothing re-renders it there. Copying the landed render into `<main>/hardware/pcb/pcba/out/` made `pack.py --check` report the board files as drifted.
- The render is ~10 s and ~1.5 GB RSS. A small wrapper calling `_run_lock.acquire()` from `hardware/scripts/` queued it and `board-3d.py` behind other sessions' CAD builds.
- JLCPCB's parts search answers `POST /api/overseas-pcb-order/v1/shoppingCart/smtGood/selectSmtComponentList/v2` (JSON body with `keyword`, `pageSize`, `stockFlag`) via `fetch` from any jlcpcb.com page, with stock, library type and attributes per row.

Related: [[scratchpad-wiped-on-reboot]], [[diagnosing-slow-agents]].
