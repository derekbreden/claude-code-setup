---
name: opencode-api-returns-keys
description: "`opencode api model.list` returns every provider's API key in plain text (settings.apiKey); never print or save its output, extract ids only"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ace6be74-d1e6-4487-ac28-f690bb5ca60e
  modified: 2026-11-28T21:09:02.260Z
---

OpenCode 2.4.2's server answers `opencode-cli api model.list` with one record per model, and each record's `settings.apiKey` holds the provider's key in plain text, read from the `{file:...}` references in ~/.config/opencode/opencode.jsonc. On 2026-11-28 a filter that printed the first 900 characters of the Sonnet and Inkling records put the Anthropic and Thinking Machines keys into a session's tool output; Derek was told to rotate both.

**Why:** Derek's rule is that no API key is ever displayed, printed or copied, and a truncated record still carries `settings`.

**How to apply:** pipe `model.list` (or any provider/model/config endpoint) straight into a filter that prints only `providerID`, `id` and the variant ids (`[v["id"] for v in r["variants"]]`). Never write the reply to a file and never print a record or its `settings`. The same goes for `opencode debug config` and any resolved-config dump.

Related: [[harness-three-way-eval-in-flight]], [[opencode-desktop-patched]].
