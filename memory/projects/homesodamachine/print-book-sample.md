---
name: print-book-sample
description: "\"Printing the Machine\", the FDM print book sorted by plastic: published 2026-11-13 as hardware/printing-the-machine, replacing Codex's guide at Derek's word; what he said along the way; what is unwritten; what is still his to answer; where the generator is archived"
metadata:
  node_type: memory
  type: project
  originSessionId: f08a8255-97ac-445e-9478-10dd59e4e1e7
  modified: 2026-11-22T01:36:06.644Z
---

"Printing the Machine" is in the repo at `hardware/printing-the-machine/` (59 HTML leaves since 2026-11-20, `README.md` index, `art/`, bound PDF), published 2026-11-13 in commit 1b3552e4b. Asked whether to keep Codex's twelve-page `hardware/fdm-print-guide/` beside it, Derek answered "Replace it" (2026-11-13), so that guide is gone (commit ee73c56ed) and root `AGENTS.md` (## FDM printing), `hardware/README.md`, `hardware/printed-parts/AGENTS.md` and `tools/bambu-printers.md` point to the book's index, which carries a table of the owning recipe files. Bind with `tools/run hsm-manual-guides bind printing-the-machine` (`--pages N` redraws one leaf).

How it went, in Derek's words (all 2026-11-13):
- After my first answer, an audit: "not quite what I was hoping for ... I was imagining we had this vast treasure trove you would be amazed at as you dug in ... a beautiful guide that would help anyone (agent or human) with FDM printing ... something I could share with people".
- After an eight-page sample: "Yes, build it. I would caution, I already see things in your sample such as the "plate seasoning" which are specific to PET-GF and that is a big part of why I was emphasizing that the book be broken up by filament, because you may not even realize how much is actually filament specific if you don't look deeply enough into things."
- Nine chapter writers hit his Fable usage limit; he said "Try again", then minutes later "Please stop." (no reason given), then "Please find some way to commit what you have, the end result, or at least *an* end result, thanks."

So the book is what was finished or drafted when he stopped it, reviewed and assembled by me without new writers. He has not read it. My reading, not his words: he may still want the unwritten pages written; ask before spending more of his usage on it.

Not written (listed on the book's last page and in its README): how far PET-GF leans, its bridges and fins; fewer edges; the faucet as a print; screws and heat-set inserts; why clear PETG moved to a glued plate; molds; the lost recipe; reading back what the printer receives; recording every print.

Still his to answer, raised and unanswered:
- The float is bare ASA Aero in the drink path; `asa-aero-research.md` records the maker calling it unsuitable for food contact; `hardware/concerns.md` has no row.
- Plate seasoning: he says it is specific to PET-GF. The page (14) scopes it to black PET-GF on Mark2's textured PEI and notes the one clear-PETG job the rule stopped (commit 0855e73cf, 2026-10-06).

**2026-11-21, his doubt about the whole attempt.** After the rule page came out he asked what I think of "our attempt to encode everything we learned/learn about printing in PDF guide that I can read too", and said "I'm uncertain about the feasibility of this period, regardless of where our current guide stands". What I found, and told him:
- The removed page had his 25 October quote on the wrong part. "inner supported areas that could be filled entirely solid" was about the stock above the pumps in front-top ("Why stop printing the slab? Why not carry it forever up?"): Codex thread `01a174ce-5afd-7192-b5b7-0934d2540328` in `~/.codex/thread_history_1.sqlite`, 25 Oct 16:15 local. The commit that carries the quote (1712e8d09) opened cleanouts beside the display, which the agent added on its own later that day. The display-cover screws exchange is thread `01a19503-4047-7cf0-ad82-9e42d010912e`, 5 Nov 23:50 local. Both quotes left the book with that page.
- Use, read from that database's `commandExecution` commands since ee73c56ed: 55 Codex threads ran three or more slicer, preparation or G-code commands; 44 of them read the book's index or a page, 21 a page, 11 neither. Claude transcripts for those days were archived and not counted.
- No page was added between 13 and 21 November. The trim page was edited five times by the sessions that moved the trim. 45 commits recorded a print result or a hand fit elsewhere in that time.
- My view as given to him, not his words: a book can hold what a print did; it cannot hold the choice at the next spot, which turns on what the feature is for and what he accepts there.
- Offered and unanswered when written: checking every page's rule against what he said and what the print showed.

Mechanics worth keeping:
- The generator (Python page kit, chapter modules, the writers' brief) and the seven research reports are archived in Git at f22824473 under `hardware/printing-the-machine/workshop/`; restore it into `.cache/runs/<name>/` to run it. Pages are edited as HTML now.
- Leaves are 2550 x 3300 px; a current setting is `{{source:/json/pointer}}` filled by the binder from `guide-inputs.json` (any guide folder that has that file gets this). The binder fails on any page that overflows, clips or runs into its footer.
- Phone photos are stored sideways: bake the orientation in (`magick -auto-orient`), because a CSS background ignores the tag. SVG pattern fills made each page several MB in the PDF; draw strokes.
- `tools/run hsm-manual-guides` runs the installed launcher, not the checkout's build. It was older than the reed-sweep and FDM guides until I installed the rebuilt tool (`~/.local/bin/hsm-run --install-tools "$PWD" tools/hsm/target/release/hsm-manual-guides`); a guide added to `html.rs` needs that again. On 2026-11-20 the installed build was older than `html.rs` again and stopped with `cannot read Metadata/project_settings.config in …profile.json`; the checkout's `tools/hsm/target/release/hsm-manual-guides` bound the book in under two minutes and I installed that build.
- The binder wants leaves numbered with no gap. A leaf's number is in its file name, its `folio` span, `03-contents.html` and the README's links; no page links another by file name. On 2026-11-20 the page "Plan a support from its way out" came out at Derek's word ("Yes, remove it", commit 008ce4527) and the later leaves moved up one.
- A bound source must be tracked in Git: one page had bound two counts to a print folder listed in `.git/info/exclude`, which no other checkout could read.
- An input in `guide-inputs.json` that carries a `revision` is read with `git show <revision>:<path>` and left out of the receipt. Since 2026-11-21 two inputs read that way from the archived `tee-readiness/` folder, and that photo's `revision` is set in `art/manifest.json` (commit 6447e0d59, see [[compressing-the-active-repo]]).
- `bind printing-the-machine --pages 18 19 20` redraws those leaves, reuses the rest from the git-ignored `out/`, and still writes a receipt holding the current hash of every input. On 2026-11-21 three inputs had changed since the last bind. Resolving every `{{name:/pointer}}` at the last bind's commit and in the tree showed no displayed value had changed, so seven redrawn leaves gave the same book; they took 44 seconds.
- Which inputs changed since the last bind: `printing-the-machine.sources.json` holds `source_sha256`, every input's hash at that bind. Hashing the files as they stand against it named exactly the pages I had edited on 2026-11-21, with no placeholder resolving.
- `pieces.json` is a book input (`petgf-setup-pieces`, `h2c-pieces`; 13 placeholders on 2026-11-21) and other sessions change it often, so the receipt check names it on most partial binds. Resolving those placeholders at the last bind's commit and in the tree says whether any other page has to be redrawn.
- Checking a bind: `pdftotext -layout` on the old and new PDF gave identical text, and `pdfinfo -url` lists every link with its page. The site's PDF bytes are at `/docs/printing-the-machine/printing-the-machine.pdf?raw=1`; `/read/…` is the HTML reader. The served file matched three minutes after the push.

Index line before its 2026-11-13 trim: "Printing the Machine", the FDM book sorted by plastic, published 2026-11-13 in hardware/printing-the-machine, replacing Codex's guide at his word; he stopped the build part-way and has not read it; what is unwritten, what he still has to answer, the generator archived at f22824473

Index line before its 2026-11-27 trim: "Printing the Machine" in hardware/printing-the-machine; he has not read it; what is unwritten and unanswered; his 2026-11-21 doubt that it is feasible, and how many print threads open it
