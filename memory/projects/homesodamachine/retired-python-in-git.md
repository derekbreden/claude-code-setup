---
name: retired-python-in-git
description: "Where the deleted Python lives in Git and how the docs point at it: 239a5b9d6 holds the last full Python tree, docs link blob/<sha>/<path>, trial records carry an 'in Git at' line; how to count stale .py names without overcounting"
metadata:
  node_type: memory
  type: reference
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T04:54:08.864Z
---

`239a5b9d66dbaa215ea6ebe78ce86b5c255bf417` (2026-11-09) is the commit the docs use for the last full Python tree: 664 `.py` files. The tree went in 8d155839a (2026-11-10). Trial print scripts went earlier, in 93ccce001 (2026-11-07) and a few other commits. `git log --diff-filter=D --name-only --format='@%H %ad' -- '*.py'` lists every deleted Python path under its deleting commit, newest first; the parent of that commit still holds the file.

The docs point at a retired script in two forms:
- a link, `https://github.com/derekbreden/homesodamachine/blob/<sha>/<path>`, with the name or the whole command as its label;
- for a fenced command block in a finished trial, a line before it: "The scripts these commands run are in Git at [`<short sha>`](…/tree/<sha>)."

Counting stale names needs the Markdown links parsed. A plain search for `.py` in tracked Markdown found 683 mentions on 2026-11-11; 311 were already such links, 8 named the kernel's reference scripts that exist (`tools/hsm/README.md` writes them relative to `tools/hsm/kernel/`), and 177 needed work. a2cc19789 dealt with those. Left on purpose: the bare words inside the `calibration/principle/` transcripts, sentences in `drain-readiness/README.md` and `future/pump-elbow-exploration/README.md` that already name their archive, and `hardware/printed-parts/faucet/faucet-shell/faucet_shell.md`, which is a companion to the deleted `faucet_shell.py` as a whole.

`tools/hsm/print-prep/src/slice.rs` and `tools/hsm/shared-data/src/cooling.rs` name `/cadlib/petgf_cooling.py` on purpose: they recognize the old post-process script inside saved print projects.

Related: [[check-history-before-calling-open]], [[shell-find-grep-are-wrappers]].
