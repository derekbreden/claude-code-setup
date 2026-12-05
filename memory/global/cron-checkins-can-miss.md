---
name: cron-checkins-can-miss
description: "A session-only CronCreate one-shot check-in can silently never fire in the desktop app, even with the session idle; Derek caught one an hour late (2026-11-03)"
metadata:
  node_type: memory
  type: reference
  originSessionId: e9318de2-f377-4fed-a54d-e109e9620db7
  modified: 2026-11-03T18:02:48.692Z
---

On 2026-11-03, a one-shot `CronCreate` job ("4 11 3 11 *") never fired. The session was idle and its claude process never restarted. At 11:56, CronList still showed the job pending, with "next run Nov 3 11:04am". Derek noticed first: "11:04 was an hour ago." A one-shot set the night before had fired. The cause isn't known.

When promising Derek a check-in, say that it lives only in this session and may not fire. Don't present the time as certain. The desktop app's scheduled tasks (`mcp__scheduled-tasks__*`) are persisted by the app, but they are untested for resuming the same conversation.

Related: [[more-agents-goal]].
