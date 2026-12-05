---
name: cron-checkins-can-miss
description: "A session-only CronCreate one-shot check-in can silently never fire in Claude Desktop, even with the session idle"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

On 2026-11-03, a one-shot `CronCreate` job (`4 11 3 11 *`) never fired in Claude Desktop even though the session sat idle and its process never restarted; `CronList` still showed it pending past its scheduled time. The cause is unknown.

When promising Derek a check-in via `CronCreate`, note that it lives only in the current session and may not fire — do not present the time as guaranteed. The desktop app's persisted scheduled tasks (`mcp__scheduled-tasks__*`) are untested for resuming the same conversation.
