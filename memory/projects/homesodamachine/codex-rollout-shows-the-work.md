---
name: codex-rollout-shows-the-work
description: "export-codex-session gives only a Codex task's dialogue; its tool calls, sub-agents and peer messages are in the raw rollout, partly plaintext"
metadata:
  node_type: memory
  type: reference
  originSessionId: fa9b3a5e-5f50-4458-8df3-3c39f1dc07c7
  modified: 2026-11-28T03:43:05.800Z
---

`jsonl2md.py export-codex-session` renders only the user and assistant messages of a Codex task. It does not show what the task actually ran, edited, spawned or sent. For that, read the raw rollout `~/.codex/sessions/YYYY/MM/DD/rollout-<local start time>-<thread id>.jsonl`. The thread id is also the task's `~/.codex/visualizations/.../<thread id>` workspace root. Timestamps inside are UTC.

Plaintext in the rollout (as of 2026-10-24):
- `response_item` / `custom_tool_call` arguments. These are the task's JS `exec` scripts, including `mcp__codex_app__send_message_to_thread({... prompt:"..."})`, which carries the full text of its messages to peer tasks.
- Sub-agent `agent_message` items whose `input_text` starts `Message Type: FINAL_ANSWER`. These are the sub-agents' full reports.
- `<codex_delegation>` blocks in tool outputs, which hold replies from peer tasks.

Encrypted (`gAAAA...`): `spawn_agent` / `send_message` / `followup_task` bodies to the task's own sub-agents, and their interim messages.

The export also leaves out Derek's messages that carry attachments. On 2026-11-19 three of his messages in the Codex task "Snaps", each with screenshots or photos, were missing from the exported dialogue, including the one that asked for the fix. They are in the rollout as `response_item` user messages whose text starts `# Files mentioned by the user:`, with each attachment's path: a screenshot under `/var/folders/.../TemporaryItems/`, a phone photo under `/tmp/codex-remote-attachments/<thread id>/`. Read the rollout before trusting an export as everything he said.

A live task's rollout runs to hundreds of MB; `tail -n 400` it before parsing. A whole 285 MB rollout also streams through Python in a few seconds when each line is first filtered on a substring (2026-11-13). Derek's typed messages are `response_item` lines whose payload is `type: message`, `role: user`, text in `content[].input_text`; there is no `user_message` event for them. A rollout is filed under the day its task started, so a chat still in use sits in an older day's folder; find it by modification time. An archived task's rollout leaves the day folders for the flat `~/.codex/archived_sessions/`, same file name, and a forked continuation is a second file named `<thread id>_<fork id>` (2026-11-27). `~/.codex/session_index.jsonl` maps each thread id to its `thread_name`, the title the app shows. Related: [[tracing-provenance-in-transcripts]], [[relay-send-to-codex]].

Index line before its 2026-11-13 trim: export-codex-session is dialogue only; tool calls, peer-task messages and sub-agent FINAL_ANSWERs are plaintext in the raw rollout
