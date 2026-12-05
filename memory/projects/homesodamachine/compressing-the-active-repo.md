---
name: compressing-the-active-repo
description: "Derek's compression of the active repo, begun 2026-11-20: his words, the four archive tags that hold what left, what stayed and why, how leftover references and release-held files were treated, what reads a print or coupon folder, and what is left"
metadata:
  node_type: memory
  type: project
  originSessionId: 4158a8ae-9b83-456d-af21-347356133552
  modified: 2026-11-21T09:24:16.175Z
---

On 2026-11-20 Derek began removing documents that answer every search and that nothing uses. His words:

- 2026-11-20, session "Repo noise and regulatory documentation": "NAMES.md is a failed experiment I'd like to delete - mostly because of how loud/high it (necessarily so for its purpose) in terms of findability in our repo. I have a feeling there is quite a lot of similar inconsiderately loud noise in our repo."
- 2026-11-21, session "Compress" (his fork of that one), after I listed candidates: "All of them. Tag it and if you see a tail end reference somewhere where it'd be helpful to link to the archive then put a SHA or whatever on it so it can still be found from a motivated agent - you know what I mean?" and "We're compressing the active repo here, and if we discover we went to far at any point we can always bring it back."
- Later that day, quoting my list of what was left (print trials, review folders, `docs/plumbing.md`), including my caveats that some trials were active and some review folders held build source: "Clean it out, catalogued and/or tagged as you see fit. Compress it out of active."

- Asked "Should the older print folders under each part's prints/ go next?", he answered: "Yes, archive them".
- Asked "Should the coupon and study folders beside the parts go next?", he answered the same: "Yes, archive them".

Where it all stands, each tag's message listing its contents and `git log --grep=<tag>` listing the removing commits:

- `archive-compression-2026-11-21` names c4c14e076: NAMES.md, the biography, competitors, old snapshots, `tee-readiness/`.
- `archive-trials-and-reviews-2026-11-21` names 1cc889852: thirteen finished trials from `hardware/print-tests/`, the review records under `hardware/printed-parts/`, `docs/plumbing.md`.
- `archive-print-records-2026-11-21` names eca139d1b: 78 print folders from the parts' `prints/` folders.
- `archive-coupons-and-studies-2026-11-21` names 2fe626524: the faucet finish coupons, magnet retention, the first Aero float prints, the October Lillium back-top package, drain readiness and the smaller coupon, study and proposal folders beside the parts.

What I kept in the second round, by my own reading and not his words: `hardware/print-tests/` foam-fill (the foam model's source and the /foam page's test pieces), rear-equipment-corner and vb-return-clip (prints awaiting his words); `enclosure/enclosure/heat-set-review` whole (`print_regions.rs` and the regions file current preparers read); `route-snap-review/README.md` (another session had rewritten it the day before as the description of the routing clips, and the cable guide links it); and `faucet/industrial/prints/2026-10-11-infill-only-reinforcement-review`, which is a print folder. I archived the incline comparison plates although `printed-parts/AGENTS.md` called them active: their README said prepared and unprinted, and `support-D-rollout.json` says the faucet plates no longer use tree interfaces there.

In the third round the line was mine, not his: a print folder stayed when something reads it or when it was printed or given a result in the week before; `future/` and `hardware/print-tests/` were left alone. What reads a print folder, which the build graph does not show because preparers are run by hand: `print-playbacks/catalog.json` (`slice`, `recipe`, `launch`), constants in the preparers and in `tools/hsm/layout-data/src/soda.rs` and `tools/hsm/ledger/src/printing.rs` (`git grep -n '/prints/' -- '*.rs' '*.mjs'`), `reservoir.print.json` and `faucet/industrial/production-selection.json` (settings sources), and `hardware/cad-artifacts.json` (solids inside two print folders). Thirty-eight folders stayed.

In the fourth round, again my line: a coupon or study folder stayed when something reads it, and so did folders that hold a current part's acceptance evidence (`reservoir/water-hold-evidence`, `nameplate/physical-fit`, `lever-replica/evidence`, `funnel-mold/print-photos`, `display-cover/wired-led-fit`, `lillium-prototype-2026-10-18`). The readers I found: `tools/hsm/print-prep/faucet-plate.json` takes its tip anchor from `finish-coupons/2026-10-15-tip-root-anchor/mark1/preparation.json`; `pieces.json` names `rear-equipment-caps/entry-study`; `pisco-access` is a live study with models on the site; `calibration/dual-nozzle-registration` is read by `labels.rs`, the pointer file and the book. I archived the preserved Lillium back-top package of October 7 and told him so, since it is the one item that was neither coupon nor study.

How the leftover references were treated:

- Markdown links, change entries and the print book's links became `https://github.com/derekbreden/homesodamachine/blob/<full sha>/<path>`. A scratch script resolved every link in the tree against the list of leaving files.
- JSON records kept the paths they were written with; several have their sha256 pinned in other manifests (search the tree for a file's hash to find out). Current config was pinned by hand: `fitted.json` record fields, `support-D-rollout.json`, two lint answers, the book's `art/manifest.json` revisions.
- `repo-tools paths` reads Markdown and source files, not JSON or HTML, and checks a `blob/<sha>/<path>` URL against its commit. It listed 39 dangling references after the second round, none new.
- A trial's `.3mf` and `.gcode.3mf` are git-ignored and stay on disk after `git rm`. `hardware/print-archive.json` maps each path to a blob in the print-projects release; `git hash-object <file>` equal to the `checkout` entry means the release holds those bytes, and the local file can go. I left the index entries: `node tools/print-archive.mjs <path>` restores by them.
- Three faucet review folders had store members in `hardware/cad-artifacts.json`. `curl -I https://homesodamachine.com/objects/s-<sha256>.gz` says whether the object store holds one. Their lines left `solids` and `moved` with the folders, as [[retiring-published-members]] describes, once `.cache/publish-now.lock` was absent.
- An `Edit` to any AGENTS.md is bounced once by a hook; the same call repeated goes through.
- The book binder gives each leaf 180 seconds. With another session's print build running, a leaf missed it and the bind failed, leaving the PDF and receipt as they were; the same command passed later.
- The print book's part is in [[print-book-sample]].

My own error, not his words: I had described `tee-readiness/` to him as "records for the tee carrier deleted in September", from the folder's name. It held the enclosure's print records from September 21 to October 4. I said so in the first closing message of 2026-11-21.

What is left of this kind after the fourth round, none of it read by me in full: loose review and check JSONs in the part folders (about fifty in `enclosure/enclosure`), `hardware/mechanical-qualification/enclosure-above-core` (34), `tools/hsm/conversion-results` (38), `hardware/manifold-layout/studies` (38) and `future/` (37). I told him this was where I would stop the bulk archiving and did not ask for another round.

Related: [[active-process-line]], [[retired-python-in-git]], [[what-an-edit-reruns]], [[regulatory-stance-lost-paragraph]].

Index line before its 2026-11-27 trim: his 2026-11-20/21 words; four archive tags; what stayed and why; what reads a print or coupon folder; what is left
