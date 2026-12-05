---
name: check-history-before-calling-open
description: "Before telling Derek a design choice is open or unselected, check git history for a decision a later session may have overwritten"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 46fa724b-1bf2-4d29-8ec5-21a29337bcd3
  modified: 2026-10-07T06:14:42.534Z
---

When a doc, the BOM or the batch forecast calls a design choice "open", "TBD" or "technician selects", run `git log -S` on the key term before passing that on to Derek. Sessions have rewritten his decisions toward generic best practice without being asked.

**Why:** On 2026-10-07 I listed filter-driers and closure supplies as unpicked parts for units 1 and 2 because the current BOM and forecast said so. Derek answered: "Strange, that had been addressed eons ago. Did you just not read carefully?" His July decision was in git. An October 4 session had overwritten it ([[refrigerant-factory-drier-decision]]).

**How to apply:** For each "open" item in a parts or status answer, find the commit that made it open. If it reversed something Derek decided, and his own words in that commit's trailer didn't ask for the reversal, treat his decision as current and say the docs drifted.
