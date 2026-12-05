---
name: relay-send-to-codex
description: "jsonl2md send to a live Codex task: no-client-found needs --force-relay; when ~/.codex/ipc/ipc.sock refuses connections (Errno 61), computer-use fallback caveats"
metadata:
  node_type: memory
  type: reference
  originSessionId: 9f50c5f0-89d6-4f1c-9b1e-c1879a8d4e4a
  modified: 2026-11-01T17:15:57.801Z
---

Codex tasks don't appear in ListAgents, so SendMessage can't reach them. The route is `jsonl2md send "<task title or thread id>" "<message>" --from "<title>"` (`~/.local/bin/jsonl2md` -> `~/Developer/harness/jsonl2md/jsonl2md.py`).

On 2026-10-15 that plain send to the live Codex task "faucet tine" returned `[relay] 'faucet tine': no-client-found` and queued nothing. The same send with `--force-relay` returned `accepted into the active turn` (status `steered`), and every later send that way was delivered. To an idle Codex task, `--force-relay` returned `started a new turn`.

no-client-found means no Codex window owns the thread (the relay's `thread-owner-discovery` over `~/.codex/ipc/ipc.sock`). After Codex restarts, no window holds any thread, so the error comes back even with `--force-relay`. `open "codex://threads/<thread id>"` loads the thread in the app, and the next plain send started a new turn (2026-11-01, the coordinator).

If `~/.codex/ipc/ipc.sock` refuses connections (`Codex desktop delivery failed: [Errno 61] Connection refused`, seen with and without `--force-relay` when Codex Desktop isn't listening on that socket), `open codex://threads/...` will not help. Workarounds: have Derek screenshot the reply into the Codex task, or use computer-use on the Codex window (`request_access` for `com.openai.codex` at tier full, `app_screenshot` to inspect the thread and message box). Look at the box before typing so you don't send an unsent annotation chip of Derek's. `app_click` on the AXTextArea "Work with Codex" focuses it ("caret could NOT be placed"), `app_type` with `target: "focused"` types one paragraph (no newlines, since Return sends), and `app_key return` sends. Take a fresh screenshot afterward before deciding a send failed (a screenshot in the same batch as Return still shows unsent text), and never press Return twice. For long messages, write a file and type one paragraph pointing to it. Never switch Codex away from the thread Derek is looking at unless he asks. Check the rollout first (`response_item` user messages starting with `# Files mentioned by the user`) to avoid duplicating something Derek already relayed.

Long messages pass cleanly as `"$(cat file)"` from a heredoc-written scratch file to avoid quoting trouble with apostrophes.

Reading a Codex task's answer: `jsonl2md delta "<title>"` only knows Claude sessions and fails for a Codex title. Use `jsonl2md export-codex-session "<title>" --tail N` (last N turns to stdout). A reply the Codex task sends back with `--reply-to` arrives in the Claude session as a cross-session message.
