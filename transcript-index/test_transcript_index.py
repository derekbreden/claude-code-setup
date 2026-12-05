#!/usr/bin/env python3
"""Unit tests for transcript_index.py (isolated temp DB and synthetic fixtures)."""

import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

import transcript_index as ti


class TranscriptIndexTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ti-test-")
        self.root = Path(self.tmp.name)
        self.db_path = self.root / "index.db"

    def tearDown(self):
        self.tmp.cleanup()

    def test_claude_queue_op_wrap_up_subagent_and_tool_ledger(self):
        jsonl = self.root / "11111111-2222-3333-4444-555555555555.jsonl"
        records = [
            {"type": "custom-title", "customTitle": "Bezel Calib"},
            {"type": "queue-operation", "operation": "enqueue", "timestamp": "2026-10-15T10:00:00Z",
             "content": "Check the mandrel wrap count"},
            {"type": "user", "timestamp": "2026-10-15T10:00:01Z", "cwd": "/Users/d/Developer/homesodamachine",
             "gitBranch": "main", "message": {"role": "user", "content": "Check the mandrel wrap count"}},
            {"type": "queue-operation", "operation": "enqueue", "timestamp": "2026-10-15T10:00:05Z",
             "content": "Also keep the bezel flush"},
            {"type": "queue-operation", "operation": "enqueue", "timestamp": "2026-10-15T10:00:06Z",
             "content": "<task-notification>ignore me</task-notification>"},
            {"type": "assistant", "timestamp": "2026-10-15T10:01:00Z", "message": {
                "role": "assistant", "model": "claude-opus-5-5",
                "content": [
                    {"type": "text", "text": "Verified mandrel wraps."},
                    {"type": "tool_use", "name": "Edit", "input": {"file_path": "hardware/mandrel.py"}},
                    {"type": "tool_use", "name": "mcp__ccd_turn__wrap_up",
                     "input": {"actions": [{"label": "Model it", "message": "Model it"}]}},
                ],
            }},
            {"type": "user", "timestamp": "2026-10-15T10:02:00Z",
             "message": {"role": "user", "content": "Model it"}},
        ]
        jsonl.write_text("\n".join(json.dumps(r) for r in records) + "\n")

        session, turns = ti.parse_claude_jsonl(str(jsonl), project_hint="-Users-d-Developer-homesodamachine")
        self.assertEqual(session["title"], "Bezel Calib")
        self.assertEqual(session["project"], "homesodamachine")
        self.assertEqual(session["model"], "claude-opus-5-5")

        # queue-op #1 deduped with following user; queue-op #2 kept; task-notification dropped;
        # wrap-up click tagged wrap_up_button; tool summary captured.
        summary = [(t["role"], t["origin"], t["text"]) for t in turns]
        self.assertEqual(summary, [
            ("user", "queue_op", "Check the mandrel wrap count"),
            ("user", "queue_op", "Also keep the bezel flush"),
            ("assistant", "assistant", "Verified mandrel wraps."),
            ("tool_summary", "tool", "Edit: hardware/mandrel.py\nmcp__ccd_turn__wrap_up"),
            ("user", "wrap_up_button", "Model it"),
        ])
        # Byte offsets match exact lines on disk.
        with open(jsonl, "rb") as fh:
            fh.seek(turns[1]["byte_offset"])
            raw = fh.read(turns[1]["byte_length"]).decode()
            self.assertIn("Also keep the bezel flush", raw)

        # Subagent file keeps isSidechain records and tags first prompt agent_brief.
        sub = self.root / "agent-abc123.jsonl"
        sub.write_text(json.dumps({
            "type": "user", "isSidechain": True, "timestamp": "2026-10-15T10:03:00Z",
            "message": {"role": "user", "content": "Investigate coil clearance"},
        }) + "\n")
        s_sub, t_sub = ti.parse_claude_jsonl(
            str(sub), is_subagent=True, parent_id="11111111-2222-3333-4444-555555555555"
        )
        self.assertTrue(s_sub["is_subagent"])
        self.assertEqual(len(t_sub), 1)
        self.assertEqual(t_sub[0]["origin"], "agent_brief")

        # Index into SQLite + verify FTS5 search & integrity check.
        con = ti.open_db(self.db_path)
        try:
            ti.upsert_session(con, session["session_key"], session, turns)
            ti.upsert_session(con, s_sub["session_key"], s_sub, t_sub)
            con.commit()
            con.execute("INSERT INTO turns_fts(turns_fts) VALUES('integrity-check')")
            con.execute("INSERT INTO sessions_fts(sessions_fts) VALUES('integrity-check')")
            # Human-only excludes wrap_up_button ("Model it")
            hits = con.execute(
                "SELECT t.origin FROM turns_fts JOIN turns t ON t.id = turns_fts.rowid "
                "WHERE turns_fts MATCH 'Model' AND t.role='user' AND t.origin IN ('human','queue_op','attachment')"
            ).fetchall()
            self.assertEqual(hits, [])
            # Normal search finds flush bezel
            hits2 = con.execute(
                "SELECT t.text FROM turns_fts JOIN turns t ON t.id = turns_fts.rowid "
                "WHERE turns_fts MATCH 'bezel'"
            ).fetchall()
            self.assertEqual(len(hits2), 1)
        finally:
            con.close()

    def test_codex_attachment_prompt_and_markdown_and_web_imports(self):
        # Codex attachment prompt preserves My request + filename
        text, origin = ti._clean_codex_user(
            "\n# Files mentioned by the user:\n\n## Shot.png: /tmp/Shot.png\n\n"
            "Distinguish instructions.\n\n## My request:\nFix the flutes."
        )
        self.assertEqual(origin, "attachment")
        self.assertEqual(text, "[Attached: Shot.png]\n\nFix the flutes.")

        # Markdown import
        md = self.root / "MayChat.md"
        md.write_text("---\n# User\n---\nHello Popper\n---\n# Assistant\n---\nHello Derek\n")
        s_md, t_md = ti.parse_markdown_transcript(md, project="may20chats")
        self.assertEqual(len(t_md), 2)
        self.assertEqual(t_md[0]["text"], "Hello Popper")

        # claude.ai & ChatGPT JSON imports
        claude_export = self.root / "claude_web.json"
        claude_export.write_text(json.dumps([{
            "uuid": "web-1", "name": "Epistemology", "created_at": "2025-01-15T00:00:00Z",
            "updated_at": "2025-01-15T01:00:00Z",
            "chat_messages": [
                {"sender": "human", "text": "Julian Jaynes bicameral mind", "created_at": "2025-01-15T00:00:00Z"},
                {"sender": "assistant", "text": "Interesting thesis.", "created_at": "2025-01-15T00:01:00Z"},
            ],
        }]))
        chatgpt_export = self.root / "chatgpt.json"
        chatgpt_export.write_text(json.dumps([{
            "id": "gpt-1", "title": "Short Big Words", "create_time": 1700000000, "update_time": 1700000100,
            "current_node": "n2",
            "mapping": {
                "n1": {"parent": None, "message": {"author": {"role": "user"}, "create_time": 1700000000,
                                                   "content": {"parts": ["Picture book for Elliott"]}}},
                "n2": {"parent": "n1", "message": {"author": {"role": "assistant"}, "create_time": 1700000050,
                                                   "content": {"parts": ["Great idea!"]}}},
            },
        }]))

        con = ti.open_db(self.db_path)
        try:
            ti.upsert_session(con, s_md["session_key"], s_md, t_md)
            self.assertEqual(ti.import_web_json(con, claude_export, project="biography"), 1)
            self.assertEqual(ti.import_web_json(con, chatgpt_export, project="biography"), 1)
            con.commit()
            rows = con.execute("SELECT runtime FROM sessions ORDER BY runtime").fetchall()
            self.assertEqual([r[0] for r in rows], ["chatgpt", "claude_web", "markdown"])
        finally:
            con.close()

    def test_dataless_guard_blocks_parse(self):
        p = self.root / "dummy.jsonl"
        p.write_text("{}\n")
        fake_st = type("S", (), {"st_mode": 0o100644, "st_flags": ti.SF_DATALESS, "st_mtime": 0, "st_size": 3})()
        with patch("os.lstat", return_value=fake_st):
            with self.assertRaises(RuntimeError):
                ti.parse_claude_jsonl(str(p))


if __name__ == "__main__":
    unittest.main()
