---
trigger: always_on
description: Driving Derek's Chrome on this Mac through the browse MCP
---

@[Chrome](~/Developer/harness/rules/chrome.md)

In Antigravity, use the `browse` MCP (not the built-in unauthenticated browser)
to drive Derek's Chrome on this Mac. Open your own tab with `tabs`
(`action: "new"`) or `execute` (`page.goto(url)`).
