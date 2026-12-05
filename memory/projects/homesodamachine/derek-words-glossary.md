---
name: derek-words-glossary
description: "Draft glossary of Derek's words with his exact quotes, in a Claude Doc awaiting his feedback (2026-11-05); how its corpus of every message he typed to Claude and Codex was built"
metadata:
  node_type: memory
  type: reference
  originSessionId: 9e129559-5fd5-4e95-8bf2-f111dc0e15dc
  modified: 2026-11-06T02:06:58.166Z
---

The draft is a Claude Doc, "Derek's words: a working glossary": https://claude.ai/artifact/F5Lrccrcir9uXBsBcQzAgT. His comments on it, and his answers to its open questions (the first asks where it should live), decide what any entry means. He sent the same request to the Codex task "Glossary" the same evening and approved two wordings there ("That is good."): obvious/reasonable used correctively, and the geometric side of simple. The doc quotes both.

How the corpus was built, in minutes:
- Queue `brctl download` on every dataless transcript under `~/.claude/projects/*/` (iCloud symlinks), then read each file as it lands. A plain sequential read waits on iCloud for half an hour or more. The offload job evicts them again later.
- Claude: import `extract_message`/`user_speech` from `~/Developer/claude-code-setup/jsonl2md/jsonl2md.py`, then drop wrap-up button clicks, "Background (from the session that started this one)" briefs, compaction summaries and fork duplicates.
- Codex: userMessage items in `~/.codex/thread_history_1.sqlite`, minus threads whose `state_5.sqlite` source is a subagent spawn. Drop `<codex_delegation` (peer tasks) and `<heartbeat` (automations). His words follow "## My request"; his answers to Codex's questions are JSON inside `<send_user_message_question_reply>`. A comment he types on an annotation is the item's `annotation` key inside `<response-annotations>`, beside the selected `text`; a message can carry only that, with "## My request" empty.

Related: [[tracing-provenance-in-transcripts]], [[archived-transcripts-in-icloud]].
