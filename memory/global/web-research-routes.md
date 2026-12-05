---
name: web-research-routes
description: WebSearch and WebFetch run with no hook; Google through the built-in browser or Claude in Chrome works; Chrome refuses reddit.com; gh reads GitHub issues and PRs fastest; how to search and read AliExpress listings in the built-in browser; Amazon review counts by aspect and keyword; YouTube transcripts
metadata:
  node_type: memory
  type: reference
  originSessionId: 4d91d1a9-341f-47ba-b386-fd12e1e9efa0
  modified: 2026-11-29T04:59:16.758Z
---

WebSearch and WebFetch run here with no hook in front of them (2026-11-19). In a browser, Google results pages read well with `get_page_text`.

Claude in Chrome refuses reddit.com ("not allowed due to safety restrictions"). Google's snippet is all you get of a Reddit thread; the same findings often turn up in GitHub issues, Mastodon threads or bugs.webkit.org, which all load.

`gh issue view` / `gh pr view --json body` / `gh api repos/O/R/issues/N/timeline` read other projects' GitHub threads faster than the browser does. A Mastodon post (henshaw.social) returned no text until about two seconds after navigation.

The desktop app's built-in browser (`mcp__Claude_Browser__*`) reads Google results pages with `get_page_text` too, with no Chrome needed (2026-10-23). A subagent's 370 tool calls over about 37 minutes, many of them Google searches, left the built-in browser on Google's "unusual traffic" CAPTCHA page (2026-10-23).

AliExpress reads in the built-in browser, signed out (2026-10-23). Search with `aliexpress.us/w/wholesale-<words>.html?SearchText=<query>`; a `/` in the path 404s, so keep slashes in `SearchText` only. `get_page_text` misses the product cards, and `innerText` comes back empty while the pane is hidden: walk `a[href*="/item/"]` and read each card's `textContent`. On an item page the specs sit under `[class*="specification--prop"]` after clicking "View more", and the seller's description is inside a shadow root under `#product-description`. The $1.09-ish prices are new-shopper welcome deals; click each SKU for the real price. Gallery images are WebP behind `_960x960q75.jpg_.avif` suffixes: strip the suffix, `curl`, then `sips -s format jpeg`. Alibaba.com threw a slider CAPTCHA on its first search page, so it's not a route.

Amazon review sentiment comes out of `fetch` + `DOMParser` in the signed-in Chrome. A product page's "Customers say" block holds per-aspect counts as plain text (`11 customers mention "Drawer smoothness"11 positive0 negative`). `/product-reviews/<ASIN>?filterByKeyword=<word>` gives the matching-review count in `[data-hook="cr-filter-info-review-rating-count"]` and up to 10 bodies in `[data-hook="review-body"]`. 150 such fetches at 250 ms spacing drew no CAPTCHA (2026-10-24). By the end of that afternoon, after roughly 300 product, review and search fetches, Chrome tabs started landing on a "Click the button below to continue shopping" page. That is a bot check, so it is Derek's to click; spread heavy Amazon reads across sessions. The listing Q&A pages (`/ask/questions/asin/<ASIN>`) return 404.

YouTube transcripts: "Show transcript" in the description opens a panel whose text lands in `document.body.innerText`, with no `ytd-transcript-segment-renderer` elements. Pause and mute the `video` element first. YouTube's Trusted Types refuse `innerHTML`, so build a dump for `get_page_text` with `createElement` + `replaceChildren` (2026-10-24).

PDFs in Claude in Chrome: `get_page_text` returns nothing, but the viewer renders, so read them by screenshot. `#page=22&zoom=300` on the URL jumps and zooms once the file has loaded (a large one took about ten seconds and showed blank until then); `cmd+f` typed through the tool does not reach the viewer's find bar, and the page-number box takes a typed number. A CAD-drawn exploded view is to scale, so one known part in it sizes its neighbours (2026-11-12).

Shopify stores answer `/products/<handle>.js` with the full description, variants, price in cents and tags, which carry facts the page hides (HowdyBrewer's `apex-special-order-2wk`). `javascript_tool` withholds any output holding a URL with a query string ("BLOCKED: Cookie/query string data") and cuts long strings near a thousand characters: strip query strings, and for long text write it into an `article` element and read it with `get_page_text`. An async IIFE comes back as `{}`; use top-level `await` (2026-11-12).

igus.com product pages in Claude in Chrome: `get_page_text` returns the description only. Click the "Technical data" tab, then read `innerText` of an ancestor of the cell holding a known value (density) for the whole data table, with print temperatures and food approvals (2026-11-27).

formlabs.com design guides, white papers and store prices read in full through a web-fetch subagent. mdpi.com answers it with 403, and pmc.ncbi.nlm.nih.gov with a reCAPTCHA page (2026-11-28).

Part datasheets for an LCSC/JLCPCB number: littelfuse.com answers WebFetch with 403, and `lcsc.com/datasheet/C<n>.pdf` is a title-only stub. `wmsc.lcsc.com/ftps/wm/product/detail?productCode=C<n>` returns JSON whose `pdfUrl` is the real PDF. A web-fetch subagent can't extract its text, but the harness saves the bytes under the session's `tool-results/`, and Read opens that file with its drawings. `jlcpcb.com/partdetail/C<n>` gives the part's "PCBA Type" (Economic and Standard, or Standard only). jlcpcb.com help and capabilities pages read in full through a web-fetch subagent, though its table extraction drops columns (2026-11-28).

haascnc.com answers WebFetch with 403. In Claude in Chrome a machine page's `get_page_text` returns only the breadcrumb; the `article` dump of `document.body.innerText` gives price, stock wording, specs and configuration. The configuration list shows only standard items until its "View all available options" switch is on (2026-11-19).

As of 2026-10-20; built-in browser line and AliExpress paragraph 2026-10-23; Amazon review and YouTube paragraphs 2026-10-24. PDF and Shopify paragraphs 2026-11-12.
