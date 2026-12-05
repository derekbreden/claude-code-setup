# transcript-index

Unified local SQLite + FTS5 search index across **Claude Code**, **Codex**,
**Antigravity**, **OpenCode**, Markdown chat archives, and `claude.ai`/ChatGPT
exports.

Raw multi-gigabyte transcripts remain offloaded in `iCloud Drive/Agent transcripts/`.
Clean spoken dialogue, session metadata, compact tool ledgers (commands and
files touched without multi-MB stdout or base64 pixels), provenance flags, and
exact raw byte offsets live locally in `~/.local/share/transcript-index/index.db`
so searching months of history takes milliseconds and downloads zero bytes from
iCloud.

## Quick usage

```sh
# Search across all runtimes (also available as `jsonl2md search ...`)
transcript-index search "calibration curve"
transcript-index search "Popper" --human-only --sort newest
transcript-index search "bezel" --runtime codex --project homesodamachine --no-tools

# Inspect a matching session locally (zero iCloud I/O)
transcript-index show claude:<uuid> --around 14 --context 5

# Drill into raw JSONL around one hit (hydrates ONLY that 1 file, then re-evicts)
transcript-index drilldown claude:<uuid> --seq 14 --allow-icloud

# Incremental local sync (Codex SQLite, Antigravity local + conversations_fts, OpenCode, local Claude)
transcript-index update

# One-time safe batched backfill of dataless iCloud transcripts (download -> index -> evict)
transcript-index backfill-icloud --dry-run
transcript-index backfill-icloud

# Import claude.ai or ChatGPT conversations.json exports (or Markdown chat folders)
transcript-index import-export ~/Downloads/conversations.json --project biography

# Index health & coverage
transcript-index stats
```

## Provenance flags (`origin`)

Every indexed turn records its `origin` so agents never confuse harness-injected
text with Derek's own words:

- `human`: normal typed user message
- `queue_op`: Claude Code `queue-operation` (`enqueue`) message (deduplicated against following identical `user` records)
- `attachment`: user prompt carrying attached screenshots/files (preserving `## My request:` text)
- `wrap_up_button`: click on a Claude `mcp__ccd_turn__wrap_up` button (agent-authored prose)
- `agent_brief`: opening brief of a subagent or spawned helper thread
- `relay`: `/relay` or `<cross-session-message>` / `<codex_delegation>` traffic
- `assistant`: visible assistant prose
- `tool`: compact per-turn tool ledger (commands run, file paths read/edited, URLs fetched)

Pass `--human-only` to search strictly across `human`, `queue_op`, and `attachment`.

## Automatic updates

`offload/transcript_offload.py` calls `index_single_file()` right before moving
and evicting each local transcript file, and runs an incremental local sync on
hourly `--apply` runs.
