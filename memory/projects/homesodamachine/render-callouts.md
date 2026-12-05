---
name: render-callouts
description: "How to put plain-language callouts on an hsm render picture of a sandbox concept: the flags a scratch payload needs, the camera matrix in --json, ImageMagick for the overlay"
metadata:
  type: reference
---

A sandbox concept's payload lives outside `hardware/`, so `hsm render` needs both the STEP path and `--payload <step>.mesh`: `tools/run -- tools/hsm/target/release/hsm render <concept>.step out.png --payload <concept>.step.mesh ...`. Without `--payload` it fails with "a job needs `out`". Body labels (`--label`) only draw with `--annotate` or `--look`, and those add a header of camera and hiding lines. Glob lists (`--hide`, `--xray`) match the body names `show` was given, so plain names make plain labels. `show` takes any linear RGB per body, so a concept can carry its own palette and skip `--tint`.

For callouts in his words: `--json` reports `camera.view_proj`, sixteen numbers, column-major, with `width` and `height`. A world point p maps to `clip = M·[p,1]`, then `px = (clip.x/clip.w·0.5+0.5)·W`, `py = (1 − (clip.y/clip.w·0.5+0.5))·H`. It holds for `--view top` with `--span` too. This Mac has no PIL; `magick` (/opt/homebrew/bin) draws the leader lines, boxes and text. On 2026-11-28 a script did this for six views of the reservoir stands concept (`.cache/runs/reservoir-reed-rib-2026-11-28/views.py`, which a cache sweep can remove). It is a one-off; Derek has been told and has not said whether it joins the repo.

From a zsh Claude shell, put the render calls in a bash script: `$VAR` holding a command is not split. Related: [[shell-find-grep-are-wrappers]], [[inline-mockups-in-claude-desktop]].
