---
name: relay-send-to-codex
description: "jsonl2md.py send to a live Codex task: no-client-found needs --force-relay; since 2026-11-27 the IPC socket refuses every send, and what reaches the task instead"
metadata:
  node_type: memory
  type: reference
  originSessionId: 9f50c5f0-89d6-4f1c-9b1e-c1879a8d4e4a
  modified: 2026-11-01T17:15:57.801Z
---

Codex tasks don't appear in ListAgents, so SendMessage can't reach them. The route is `python3 ~/Developer/claude-code-setup/jsonl2md/jsonl2md.py send "<task title or thread id>" "<message>" --from "<title>"`.

On 2026-10-15 that plain send to the live Codex task "faucet tine" returned `[relay] 'faucet tine': no-client-found` and queued nothing. The same send with `--force-relay` returned `accepted into the active turn` (status `steered`), and every later send that way was delivered. To an idle Codex task, `--force-relay` returned `started a new turn`.

no-client-found means no Codex window owns the thread (the relay's `thread-owner-discovery` over `~/.codex/ipc/ipc.sock`). After Codex restarts, no window holds any thread, so the error comes back even with `--force-relay`. `open "codex://threads/<thread id>"` loads the thread in the app, and the next plain send started a new turn (2026-11-01, the coordinator).

From 2026-11-27 the socket itself is dead: `send` to a live Codex task answers `Codex desktop delivery failed: [Errno 61] Connection refused`, with and without `--force-relay`, and no process listens on `~/.codex/ipc/ipc.sock` (the file dates from Nov 19; `lsof -U` shows the app, version 158.0.8127.89 installed Nov 26, on other sockets only). `open codex://threads/...` does not help this case. What worked on 2026-11-28 instead: Derek screenshots the reply into the Codex task himself, or computer-use reaches the Codex window (`request_access` grants `com.openai.codex` at tier full, and `app_screenshot` shows the thread and its message box). Look at the box before typing: his own unsent annotation chip sat in it, and a send would have carried it. A note went in this way on 2026-11-28 with the Cold core thread already open and idle: `app_click` on the AXTextArea "Work with Codex" only focuses it ("caret could NOT be placed"), `app_type` with `target: "focused"` then types (one paragraph, no newlines, since Return sends), and `app_key return` sends. The screenshot taken in the same batch as the Return still showed the text unsent; a fresh one showed the bubble and "Thinking". Take a fresh screenshot before deciding a send failed, and never press Return twice. For anything long, write a file and type one paragraph that points to it. Driving the window to another thread changes what Derek is looking at, so do it only when the wanted thread is already the open one or he says to. The rollout shows what he has already relayed (`response_item` user messages with `# Files mentioned by the user`), so read it before sending a duplicate.

Long messages pass cleanly as `"$(cat file)"` from a heredoc-written scratch file; that avoids quoting trouble with apostrophes.

Reading a Codex task's answer: `jsonl2md.py delta "<title>"` only knows Claude sessions and fails for a Codex title. Use `jsonl2md.py export-codex-session "<title>" --tail N` (last N turns to stdout). A reply the Codex task sends back with `--reply-to` arrives in the Claude session as a cross-session message (2026-10-27, the "iOS" task).
