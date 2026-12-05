---
name: session-title-changes-mid-session
description: "A session's title can change while it runs (Derek names it); a compaction summary quotes the title as it was, so whoami is the only current source for the commit trailer"
metadata:
  node_type: memory
  type: reference
  originSessionId: 43b8282b-8989-4c72-a212-eefc73e82ab6
  modified: 2026-11-13T17:31:36.520Z
---

On 2026-11-13 this session's title went from an auto-generated one to "Faucet" between two
commits. The compaction summary written before the rename carried the old title, and commit
`f1e533175` went out with it in its `Session:` trailer. The hook lands and pushes each commit, so
the trailer stays as pushed.

- `python3 ~/Developer/claude-code-setup/jsonl2md/jsonl2md.py whoami` prints the current title in
  about a second.
- A title without `(auto-generated)` is one Derek typed.

Related: [[tracing-provenance-in-transcripts]]

Index line before its 2026-11-13 trim: Derek can name a session while it runs; a compaction summary keeps the old title, so read whoami before each commit's trailer (2026-11-13)
