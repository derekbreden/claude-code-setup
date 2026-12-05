---
name: side-projects-in-icloud-archive
description: Non-soda folders from ~ and ~/Developer live in iCloud Drive/Archive since 2026-10-29; tscircuit-forks and soda-edit stay local because repo docs name their paths
metadata:
  node_type: memory
  type: reference
  originSessionId: f159d106-ce9b-4d5b-881c-9a10b08dbaa3
  modified: 2026-10-30T05:20:09.365Z
---

On 2026-10-29, at Derek's go-ahead, folders unrelated to the soda machine moved from this Mac's disk into iCloud Drive (`~/Library/Mobile Documents/com~apple~CloudDocs/Archive/`), and their local copies are evicted once uploaded:

- `Archive/Home/`: truce-web, truce-ios, truce-db-backup-20260607-044044.json, tts, flint.js, Mere Metaphor 5.25 x 8.25 (which differs from the older copy at the iCloud Drive root)
- `Archive/Developer/`: meremetaphor, deepseek-harness, may20chats, may24chats, PersistentLog, homesodamachine-uncommitted-2026-10-08

Their `node_modules` were deleted first; each has a package-lock.json.

`~/Developer/tscircuit-forks` and `~/Developer/soda-edit` stay local. `hardware/pcb/pcba/FORKS.md` names the forks' checkout path, and `marketing/video/workflow.md` keeps the video working dir off iCloud because iCloud evicts files mid-encode.

Related: [[archived-transcripts-in-icloud]]

Index line before its 2026-11-13 trim: non-soda folders (truce, tts, flint.js, …) moved to iCloud Drive/Archive on 2026-10-29; tscircuit-forks and soda-edit stay put on purpose
