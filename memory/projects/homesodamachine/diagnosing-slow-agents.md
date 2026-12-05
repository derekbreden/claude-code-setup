---
name: diagnosing-slow-agents
description: "How to tell where long-running Codex/Claude agents spend their hours (raw rollout timings, machine memory) and what was found on 2026-10-07"
metadata:
  node_type: memory
  type: reference
  originSessionId: 971206d3-a14c-40c1-969b-1859a5c6ebb4
  modified: 2026-10-16T01:37:46.453Z
---

When Derek asks why agents are taking so long, measure from the raw logs; the clean transcripts carry no timings.

- **Codex rollouts:** `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`. Subagents are separate files whose `session_meta` has `forked_from_id` / `agent_nickname`. Old day folders get emptied (Sep 16–17 were empty by Sep 30), so attribution of old commits can be impossible.
- **Fields:** `event_msg` → `item_completed` with item `CommandExecution` has `started_at_ms`/`completed_at_ms`, `exit_code` and the command (130/143 = interrupted or TERM, 137 = KILL). `Reasoning` items give model time, `ContextCompaction` items give compaction time, and there is one `token_usage_record` per model response. Background jobs outlive the tool call, so take the union of command intervals across all threads for machine-wide concurrency.
- **Machine:** an 8 GB Apple M3. Check `sysctl vm.swapusage`, `vm_stat` (compressor pages, swapins) and `top -l 1 -o mem -stats pid,command,mem,cmprs`. The Codex app alone held about 8 GB. `hardware/ledger/.build-time.samples.json` shows the same generator varying 5–100x under load.
- **Claude transcripts:** time a call from its `tool_use` timestamp to its `tool_result`. Hook runs record `durationMs` only when the hook printed something. Other logs: `~/.claude/hooks/logs/*.jsonl` (one status line per hook run), `.cache/publish-now.log` (`(Ns)` per post-commit publish).
- **The geometry lint takes the global CAD lock at import** (`pick_read` → `_mesh_payload` → `_cadq_export`).
- **2026-10-15, trimesh on whole assemblies:** a nearest-surface survey over 52 solids decoded from `enclosure-assembly.step.mesh` (about 1M triangles, a fresh rtree per pair) froze the Mac for typing within a few minutes while a Codex task was also running. Ray probes on the four enclosure STLs loaded together, and on single pairs, ran in seconds without trouble.
- **2026-10-07 findings (ASSE 1022 / Drain tube):** agents set `HSM_NO_BUILD_LOCK=1` on most heavy runs, which bypasses `hardware/scripts/_run_lock.py`. That led to about 11 concurrent OpenCASCADE jobs, self-inflicted kills, and 53% of heavy job-hours wasted, followed by a chat-negotiated "CAD slot lease" that left the machine idle about a third of the time.

Related: [[shared-checkout-commits]], [[combined-native-export]], [[footprint]]
