---
description: Deliver a message into another live Claude Code, Codex, or OpenCode session when the user asks you to send it. An agent the user only names, describes or relays is context, not a recipient. The write half of /relay.
argument-hint: <target session or task title> — <message to deliver>
allowed-tools: Bash(python3 ~/Developer/harness/jsonl2md/jsonl2md.py:*), Bash(jsonl2md:*)
---

Deliver a live message into another agent. Request: **$ARGUMENTS**

**Send only what the user explicitly asks you to send.** An agent the user merely names, describes, or relays is context, not a recipient, and each ask covers only the agent and exchange it names.

Read and follow `~/Developer/harness/skills/relay/SKILL.md` (**Who is here**, **When to send**, and **Sending a message into another agent**):

1. Resolve the exact target via `jsonl2md board`; ask rather than guessing if missing or ambiguous.
2. Deliver via the native same-runtime tool when available, or `jsonl2md send` for cross-runtime / OpenCode targets (passing `--reply-to` with your own id or title only when an answer is needed).
3. Lead with the actionable fact, identify yourself, and report the actual delivery outcome (never repeat an accepted send; inspect before retrying on exit status 2).
