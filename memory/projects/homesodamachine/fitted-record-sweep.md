---
name: fitted-record-sweep
description: "State of Derek's 2026-11-12 request to record which printed parts he has fitted: the record and site marks are live; the sweep of chat history for his approvals was still running; where its files are and what is left to do"
metadata:
  node_type: memory
  type: project
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T22:42:20.826Z
---

Derek asked on 2026-11-12 for a record of every printed part he has tried in hand and said yes to, shown on the site, filled from history and kept up from now on. What exists (a1d8e5b55, 4fe7863b9): `hardware/ledger/fitted.json` (rows of material, date, said, tried, record), the `## Fitted` section of `AGENTS.md`, `web/contracts/fitted.js`, `web/lib/fitted.js` (on the catalog `/api/materials` serves), a line under a part's name in the materials pane, and the mark above Reset view on a printed part's page (green check or quiet dash) and behind the machine's mark ("Not fitted yet: N of M printed parts"). Wording he had not settled: I chose "Fitted" / "Not fitted yet". A printed part is a material whose model has an STL in `hardware/cad-artifacts.json`.

**Where it stands (2026-11-12, 208387a2f, f75fce406).** The two sweeps finished: 75 statements from the Claude sessions and 169 from Codex, merged in the session scratchpad (`…/61afa808-…/scratchpad/fitted/merged.json`, with both corpora of his typed messages; the scratchpad is wiped on reboot). The record holds 21 rows. The rule I applied, mine and not yet confirmed by him: a row only where he tried a print of the part itself in its place (fitted, snapped, assembled, used, filled with water), his latest word on it is a yes, the part is still in the catalog, and the words are his exact text. Left out and put to him as his call: tries of a sample or of one feature of a big part (soda inlet bend holder, back top's RJ11, C14 and keystone, lower pump retainer just before its clamps changed), parts whose latest word is mixed or a no (tube collars, Sculpted display cover and tip, ASSE snap cap, reservoir channel A, funnel mold), and prints he only said looked good (Sculpted shell base, tube thimble, port identification plates). 93 statements are about parts no longer in the catalog. Also open with him: retiring HSM-0019 and HSM-0022.

**His bar, in his words (2026-11-12, after I showed him my "mixed" list).** "The bar is "good enough" ... maybe I should have specified that phrase, because I am relatively certain on some of those like ASSE snap cap and tube collars I said *something* along those lines ... so your "mixed" list includes things I was pretty sure were going to be "good enough" already." My rule of "his latest word must be a yes" was stricter than he meant: a part he called pretty good, fine or good enough counts even when he named a flaw beside it. I then added the four tube collars (2026-08-17 "works beautifully"), the ASSE snap cap (2026-11-02 "pretty good shape") and the six port identification plates (2026-11-09 "either would be fine"), 32 rows in all, and told him what he said after of the first two (collars "a bit loose" on 09-09, ASSE "still lifting" on 11-04). `AGENTS.md` now states the bar as "good enough". Still held back: parts being reworked that day (Sculpted display cover and tip), reservoir A, the funnel mold, tries of a sample or one feature, and prints he only said looked good.

**Traps found.**
- An approval can be for a design since retired. On 2026-10-29 he approved a cup and lid cropped from the cold core's earlier two-piece top; the top is one lid now, so I took those two rows back out. Check the part is still what was tried, and say in `tried` when it was a test piece and not the whole part.
- 128 `physical-result.json` / `physical-acceptance.json` / `physical-fit.json` files are in the tree and 29 more only in Git history; many paraphrase him ("Derek reports…"), so the exact words have to come from the chat.
- Three catalog materials were used by nothing on 2026-11-12: HSM-0019 and HSM-0022 (leftover cap pieces no build step writes, still published and still counted in `hardware/ledger/labor.md`'s "four cold-core caps and lids" row and `print-playbacks/catalog.json`) and HSM-0091 (a John Guest union the collet press is shaped around, with no relation to it). I asked Derek before retiring the two cap pieces.

Related: [[site-status-marks]], [[retiring-published-members]], [[tracing-provenance-in-transcripts]].

Index line before its 2026-11-13 trim: the fitted record and site marks are live (2026-11-12); the chat-history sweep for his approvals was in flight; where its files are, what is left, traps
