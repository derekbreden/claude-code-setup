---
name: scratchpad-wiped-on-reboot
description: The session scratchpad under /private/tmp is emptied when the Mac restarts; a git worktree there vanishes while its branch survives in .git
metadata:
  node_type: memory
  type: reference
  originSessionId: aedfdb67-2b84-4c13-8a18-d5bf98387f53
  modified: 2026-10-19T03:44:32.057Z
---

The Claude session scratchpad lives under `/private/tmp/claude-501/...`, and macOS empties `/private/tmp` on restart. After the Mac crashed and restarted on 2026-10-18 at about 22:38, every file there was gone: notes, helper scripts, background-watcher scripts, and a `git worktree` holding a 23-commit branch.

The branch survived, because commits live in the main checkout's `.git`: `git worktree list` marked the entry `prunable` and `git worktree prune` removed it. Only uncommitted edits and generated artifacts in that worktree are lost in such a restart. Background shells a session started also end with the restart; the session is told they "didn't finish before the previous session ended".

The crash came after hours of swap near its ceiling (13+ GB used) while a Codex task and three of its subagents ran CAD exports; after the restart swap was at 0.7 GB.

Related: [[diagnosing-slow-agents]]
