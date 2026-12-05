---
name: retiring-published-members
description: "How a deleted part's files leave the pointer file: delete the folder (and its frozen-asset.json), then remove the member's lines from solids, moved and made in hardware/cad-artifacts.json; what hsm-pack --prune and --write do instead"
metadata:
  node_type: memory
  type: reference
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T05:37:59.088Z
---

Deleting a published part from the tree does not take it out of `hardware/cad-artifacts.json`. `held_state` in `tools/hsm/build-data/src/publication_state.rs` starts the new member list from the old one, so a member absent on disk keeps its entry. On 2026-11-11 the pointer named 54 files that were not in the tree (old studies, trial fixtures, `reference/frizzlife-prv01`); one of them, `reference/jg-pp0308e-elbow/jg-pp0308e-elbow.stl`, is on the site's model list. I did not check which of the 54 are retired.

What retires a member is removing its lines from `solids`, `moved` and `made` in the pointer file, in a normal commit. Precedents: d14fa238b "Retire published funnel-gate study pointers" (2026-11-09), 973418160, ca67a354c, and 26ec4d767, which retired `hardware/reference/molex-micro-fit-4` (2026-11-11).

The order that worked for 26ec4d767:
1. Check `.cache/publish-now.lock` is absent and `git diff --quiet -- hardware/cad-artifacts.json`.
2. `git rm -r` the folder. A reference part is declared by its `frozen-asset.json` (`frozen_assets` scans `hardware/reference/**`), so that file has to go too, or the publisher sees the members as new and republishes them. Remove the ignored `.step.mesh` from disk as well.
3. Remove the member's lines from the three sections, check the file still parses and that nothing else changed.
4. `tools/hsm/target/release/hsm-publish --root . --check` says "nothing owed" and "index differs: hardware/cad-artifacts.json" until the commit.
5. Commit the deleted paths and the pointer file together. Afterwards `https://homesodamachine.com/meshes/<path below hardware/>` answered 404.

`hsm-pack --prune` is not this: it deletes the local files of every pointer member the graph no longer declares, for the whole tree, with no dry run. `hsm-pack --write` cuts a new download bundle only when no retained member is absent locally, so with absent members it stops at "bundle remains behind".

Related: [[publish-lock-can-be-held]], [[what-the-site-draws]], [[byte-identity-comparisons]].

Index line before its 2026-11-13 trim: a deleted part stays in cad-artifacts.json until its solids/moved/made lines are removed; delete frozen-asset.json too; `hsm-pack --prune` is tree-wide with no dry run (2026-11-11)
