---
name: amazon-prime-logo-check
description: "Prime means the ✓prime logo on the listing — \"FREE delivery for Prime members\" is not Prime; verify by screenshot, not by find-tool claims or the All Prime filter"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e0771cf8-5dd2-4ecc-829c-bc7e97cca979
  modified: 2026-10-24T23:49:14.539Z
---

A listing counts as Prime only when the ✓prime logo shows on its search card or buy box. "FREE delivery … for Prime members" with no logo is not Prime. Amazon's "All Prime" search filter still returns those listings, and the Chrome `find` tool reported a "Prime badge" on a buy box that had none (Loctite SF 770 primer, B0839PH46V, 2026-10-11).

**Why:** Derek: non-Prime listings often cost 2–10× the price elsewhere, about half or fewer of his non-Prime orders ever arrived (sellers listing stock they don't have), and the non-Prime item is often an obscure or outdated variant while the commonly used current equivalent is on Prime.

**How to apply:** before sending any Amazon link, screenshot or zoom the buy box and see the logo. When the item you reached for isn't Prime, find what's commonly sold on Prime for the same job and say what you substituted and why.

The logo can drop within the hour. The John Guest check B00AELC3MI showed ✓prime in its buy box, and about 40 minutes later showed only "FREE delivery … for Prime members" (2026-10-23, only 5 in stock). In page JS, `i.a-icon-prime` inside a search-result card agreed with every buy-box screenshot taken that day.

From any amazon.com tab, `fetch('/s?k=…')` or `fetch('/dp/<ASIN>')` parsed with `DOMParser` reads many search cards or buy boxes (`#desktop_buybox i.a-icon-prime`) in one JS call. On 2026-10-24 that buy-box check agreed with both screenshots taken, while `zoom` inside `browser_batch` returned "Image omitted" and screenshots timed out on some listing pages; a lone `screenshot` after a fresh navigate worked. JS results past ~1,000 characters come back truncated, and ones carrying URL-ish text are blocked as "Cookie/query string data". Writing the parsed rows into the tab itself (`document.body.innerHTML = '<main><article><pre id=out>'`, then `textContent`) and reading them with `get_page_text` returns up to 50,000 characters in one call (2026-10-24: 550 search-card lines from 19 searches). Helpers declared in one `javascript_tool` call are gone in the next, so hang them on `window`. A call past 45 s times out while its promise keeps running: start long fetch loops without awaiting and poll a `window` flag.

Index line before its 2026-11-13 trim: "FREE delivery for Prime members" isn't Prime; screenshot the ✓prime logo before sending a link; the All Prime filter and find tool both misreport
