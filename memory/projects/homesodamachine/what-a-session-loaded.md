---
name: what-a-session-loaded
description: "Before blaming CLAUDE.md or memory for an agent's behaviour, diff what each session actually loaded — the transcript records it; and Derek's 2026-09-28 memory reset is his, never to be restored"
metadata:
  node_type: memory
  type: reference
  originSessionId: 5ba232cc-570f-4b4c-95fa-b2dee7ca8db2
  modified: 2026-10-09T03:00:28.863Z
---

Every Claude session's `.jsonl` records what it started with:
- `attachment.type == "instructions"`: CLAUDE.md and MEMORY.md as loaded. They load once, at session start. An edit made mid-session never reaches that session.
- `attachment.type == "prompt_snapshot"`: the harness system prompt.
- `"effort"` on each assistant line, `message.model`, and `version` (the CLI build).

Hash and diff these across sessions before calling something a recent change.

2026-10-08, the session "Fix":
- It loaded the same CLAUDE.md as every session since 10-04. "What Runs Every Time" landed 46 min after it started.
- It ran the same model and effort (Opus 5.5, max) as the rest.
- What it did have was four new memory lines on provenance and gates. It spent its first answer digging through transcripts with them.
- Its bench misses (ffmpeg, Photo Booth, asking Derek to hold Prime) came from not reading `firmware/` docs. 9393667f4 put the bench tools in `firmware/README.md`.

Derek replaced MEMORY.md himself on 2026-09-28, which took 137 entries out of the index. His words that morning: "Every agent puts too much trust in past agents, and it just creates a horrible mess." Do not restore the old memories. Put tool knowledge in the repo's docs.

Related: [[diagnosing-slow-agents]], [[check-history-before-calling-open]]

Index line before its 2026-11-13 trim: transcripts record each session's CLAUDE.md/MEMORY.md, system prompt, model, effort; diff them before blaming a change; Derek's 09-28 memory reset is his
