---
name: finding-recent-purchases
description: "Where recent purchases show up (Gmail searches, Amazon order history, per-order charges) and how the live site reports its deployed commit"
metadata:
  node_type: memory
  type: reference
  originSessionId: 1886e8e9-28a7-4a51-b407-724f495e3e59
  modified: 2026-10-13T06:24:34.893Z
---

Found while sweeping for purchases the ledger lacked, 2026-10-13:

- Gmail `category:purchases after:YYYY/MM/DD` lists order, shipment and delivery mail compactly. Anthropic receipts and Shopify-store vendors (InnoAddi, FWS, Draft Warehouse, CNC Kitchen, which ships as kb-3d) also turn up with `-category:purchases` plus receipt/invoice/order words. Gmail renders list rows lazily: a screenshot before `get_page_text` makes them readable.
- Amazon order history pages at `/gp/css/order-history?orderFilter=months-3&startIndex=N`, ten orders each; JS over `.order-card` innerText gives date, order number, total, item titles and delivery status in one pass. Household orders with project lines in them (SodaStream syrups) send no project-specific email, so only the order history shows them.
- Per-order charges: `https://www.amazon.com/cpe/yourpayments/transactions?transactionTag=<order number>` shows each charge as Completed or In Progress with its date.
- Bambu's store page for a filament shows availability without a sold-out label; Shopify stores (FWS) return variant prices and availability at `/products/<handle>.js`.
- A post-commit hook in this repo lands commits on origin/main and prints "landed N commit(s)"; `https://homesodamachine.com/api/version` reports the deployed commit, about 4 minutes after landing on 2026-10-13.

Related: [[amazon-prime-logo-check]].
