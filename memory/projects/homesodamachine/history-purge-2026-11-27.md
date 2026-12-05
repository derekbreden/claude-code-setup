---
name: history-purge-2026-11-27
description: "The 2026-11-27 purge of main's history: Derek's words, what left and where it is kept, what I kept and why, how the rewrite, push and swap were done under live sessions, what git and hsm-land do that made it hard (push re-uploads without a bitmap, + defeats a lease, hsm-land replays old commits), what the repin leaves alone, and what was left open"
metadata:
  node_type: memory
  type: project
  originSessionId: c9c74e34-2b9c-47de-a1a4-37eab5bd9dd9
  modified: 2026-11-27T06:43:51.908Z
---

On 2026-11-27 (session "Git repository size investigation") Derek asked why git was so big, then wrote: "Please fix (remove) obviously pointless things like this - be sure git why continues to work through any of your rewrites. Let other agents know what you're doing, but don't let them slow you down, they need to work around you." "This" was my line that the Nov 21–22 pump-flow camera study had put 1.6 GB of frames into main and been removed the same weekend. His words on print files, 2026-11-16, are in commit messages: "So I'd rather have these be generated and purged from history. We can keep a local copy on disk but gitignore it. We can publish an asset for the website, without putting it in git."

What `.git` held before (11.3 GiB): 0.6 today's tree; 4.3 old versions on main; 5.0 print files the Nov 16 purge had moved to the print-projects release but that 26 stashes, `refs/watch`, `refs/codex-proof`, `refs/codex/snapshots` and the reflog still reached (gc.auto is 0 here, so nothing expires by itself); 1.4 unreferenced.

After the purge and two `git gc --prune=20.minutes.ago` passes `.git` is one 2.31 GiB pack (0.58 today's tree, 1.7 older versions: png 0.5, photos 0.4, zip, STL). The first pass kept 2.6 GiB of the just-orphaned objects in a cruft pack because their packs had been touched within the window; the second, 20 minutes later, dropped them in 17 seconds.

What left main (2.7 GiB of its 4.9). Which things count as "obviously pointless" was my reading, not his list:
- `hardware/reference/kamoer-flow/**` png, npz, mp4, jpg, gz (1.6 GiB). Kept as `pump-flow-camera-evidence-2026-11-22.zip` on the print-projects release (sha256 0c16b278…); the text records stayed in git; `hardware/README.md` and `tools/git-history/README.md` link the zip. I archived instead of deleting because those frames are the linked evidence behind the pump model, which my one-line summary to him had not said.
- Every version but the last of each generated guide PDF and of `output/pdf/install-guide-lulu-order.zip` (0.7 GiB), and the soda studies' `print-kit.zip` (0.1; its projects were already in the release). No archive: derivable.
- Twenty `.3mf`/`.gcode.3mf` files that sessions force-added on Nov 17–20, after the purge (0.25). They are in the release as `prints-2026-11-17-to-20-a4fc60e7efd98019.zip` and in `hardware/print-archive.json`.
- Stayed: photos; `firmware/src_front/studies/interface-variations` and other design studies a doc links; the Jun–Aug `enclosure-assembly.step.png` renders (the only picture of those states); `tee-readiness`, the Lillium prototype package and `solidcraft-lab` (archive tags name them); `xlaserlab-sup29f-xh/reference-models.zip` (a README links it as a download); STL versions.

How it was done. The scripts lived in the scratchpad and are gone:
- Rewritten by objects, since git-filter-repo is not installed: each tree minus the purged blob IDs, each commit with only its tree and parent lines replaced, nothing pruned. Every commit keeps its message, author and date and has one successor; an untouched commit keeps its ID. It is deterministic, so catching up with commits that landed meanwhile took seconds. The new objects were written into a scratch bare repo whose `objects/info/alternates` names the checkout.
- `git push` of a rewritten history lists every blob that is not in the boundary commit's tree: 2.2 GiB here, over GitHub's 2 GiB push limit. With `git multi-pack-index write --bitmap` in the scratch repo (the checkout's packs hardlinked in, its loose objects packed, refs set on the old tips) the same push was 13 MiB.
- A `+refspec` beside `--force-with-lease=<ref>:<old>` defeats the lease; plain refspecs with one lease each, and `--atomic`, hold.
- While local main and origin/main are on different histories, `hsm-land` replays the commits whose patches differ and pushes them, which would put the purged files back. The swap held `.git/hsm-land.lock` (flock, the lock hsm-land takes) and made an empty `.git/rebase-merge/` with a marker file for the seconds between the push and the local move: hsm-land leaves a checkout alone while that folder exists, and a folder survives a crash. Local main moved with `git update-ref <new> <old>`. The tip tree is identical, so the index and other sessions' uncommitted edits stayed valid.
- The repin commit (commit map extended, IDs in 722 files followed to successors) was built on the new tip with a private index and pushed as main's tip; `hsm-land` then settled it into the working tree. It wrote conflict markers into one file another session was editing; the right content was that session's file with the same ID substitution applied.
- `git why` reads notes keyed by commit, with the commit again in `vcs.revision` and in `blob/<sha>/` permalinks. One new notes commit re-keyed all 83 and replaced the 40-hex IDs. 163 recorded lines gave identical trails before and after.

What the repin left with their old IDs: a file whose sha256 or blob ID appears in another tracked file (56, mostly the print book's pages); `hardware/reference/**/frozen-asset.json` (the machine layout producers read them, so an edit reruns them); a firmware image's version label in `firmware/firmware-images.json`; 7–8 character IDs outside a commit context; all-digit tokens (the middle group of an Amazon order ID resolves as a commit abbreviation).

Other agents: the three Claude sessions took `SendMessage`. The two live Codex tasks could not be reached: `~/.codex/ipc/ipc.sock` refused connections, with and without `--force-relay`.

Open when I stopped, all told to Derek: the rig's fixture clones under `~/Developer/harness-eval` share the old packs' blocks, so `df` shows the gain only when they go, and they still hold the old history; photos are most of what remains in history; GitHub's own size figure drops only after its housekeeping.

The same night, on his "Yes, move them" to my "Move the generated guide PDFs and Lulu order ZIP out of git next?": the fourteen guide PDFs became published members (`BUNDLED_ART_FILES` in `tools/hsm/publication/config.json`, a slot that already existed and sat empty), published first while still tracked, then untracked and ignored in fc827c9bf with `web/contracts/documents.js` no longer calling them committed. The site listed the same 23 documents and served all fourteen byte-identical after two deploys from clones without them. The Lulu press files, order bundle and `output/pdf` delivery copies left the index too. Stayed tracked: the two posters and the warning proof in `output/pdf` (the posters have no builder in the tree), covers, sidecars, drawings. The last copies of the untracked files are still in history, about 0.12 GiB; I did not rewrite again for them. A guide's `.sources.json` receipt names its source files by sha256, READMEs and procedure Markdown included, so editing one of those leaves the receipt naming older bytes until the guide is next bound; nothing reads the receipts but a person.

Related: [[compressing-the-active-repo]], [[disk-on-this-mac]], [[relay-send-to-codex]], [[check-history-before-calling-open]].
