#!/usr/bin/env python3
"""Runs the shared harness command hooks and project memory injection inside Codex.

~/.claude/settings.json and a project's .claude/settings.json name command hooks by event.
~/.codex/hooks.json calls this script at Codex's matching points, and the script gives each
hook the JSON Claude Code sends so one set of hook scripts serves Claude Code, OpenCode,
Antigravity, and Codex. README.md has the event table and what is not carried.

usage (from ~/.codex/hooks.json):
    hooks-bridge.py <SessionStart|UserPromptSubmit|PreToolUse|PostToolUse|Stop>

Codex's JSON arrives on stdin and its answer goes to stdout (empty stdout + exit 0 allows):
- SessionStart: injects ~/Developer/harness/memory/projects/<project>/MEMORY.md when cwd
  belongs to a tracked public repo under ~/Developer/<project>, and runs any SessionStart
  hooks configured in Claude settings.
- UserPromptSubmit: resets the per-session Stop block counter and forwards root prompts to
  shared UserPromptSubmit hooks.
- PreToolUse: normalizes shell commands to Bash and parses apply_patch into per-file Write,
  Edit, or MultiEdit calls; any deny (or ask, which Codex rejects) blocks the tool call.
- PostToolUse: normalizes the same tools and returns any block reason or added context as
  PostToolUse additionalContext.
- Stop: writes last_assistant_message (falling back to Codex's rollout JSONL) into a fresh
  1-line Claude-format transcript, runs shared Stop hooks, and blocks up to MAX_STOP_BLOCKS.
"""
import concurrent.futures
import json
import os
import re
import shlex
import subprocess
import sys
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
REPO = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
STATE = os.path.join(
    os.environ.get("XDG_STATE_HOME") or os.path.join(HOME, ".local", "state"),
    "harness",
    "codex-hooks",
)
LOG = os.path.join(STATE, "bridge.jsonl")
MAX_STOP_BLOCKS = 5
TAIL_BYTES = 400_000
EXTRA_PATH = [os.path.join(HOME, ".local", "bin"), "/opt/homebrew/bin", "/usr/local/bin"]


def log(entry):
    try:
        os.makedirs(STATE, exist_ok=True)
        with open(LOG, "a") as fh:
            fh.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(), **entry}) + "\n")
    except OSError:
        pass


def answer(obj=None):
    if obj:
        print(json.dumps(obj))
    sys.exit(0)


# ---- project root and public project memory lookup --------------------------------------------

def resolve_path(path, cwd):
    if not isinstance(path, str):
        return ""
    p = path.strip()
    if not p:
        return ""
    p = os.path.expanduser(p)
    if not os.path.isabs(p) and cwd:
        p = os.path.join(cwd, p)
    return os.path.normpath(p)


def resolve_project_root(cwd):
    """Nearest ancestor directory holding .git (file or dir), or cwd itself."""
    if not cwd:
        return ""
    start = os.path.abspath(os.path.expanduser(cwd))
    cur = start
    while True:
        if os.path.exists(os.path.join(cur, ".git")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return start
        cur = parent


def tracked_project_memory(project_root):
    """(project_name, memory_dir, memory_file) for a tracked public repo under ~/Developer."""
    if not project_root:
        return None
    real_root = os.path.realpath(project_root)
    dev_dir = os.path.realpath(os.path.join(HOME, "Developer"))
    if os.path.dirname(real_root) != dev_dir:
        return None
    name = os.path.basename(real_root)
    if not name:
        return None
    mem_dir = os.path.join(REPO, "memory", "projects", name)
    mem_file = os.path.join(mem_dir, "MEMORY.md")
    if os.path.isfile(mem_file):
        return name, mem_dir, mem_file
    return None


# ---- Codex's tool calls in Claude Code's names ------------------------------------------------

def parse_apply_patch(patch_text, cwd):
    """Parse Codex's apply_patch text into per-file (tool_name, tool_input) calls."""
    if not isinstance(patch_text, str) or not patch_text.strip():
        return []
    lines = patch_text.splitlines()
    ops = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        if line.startswith("*** Add File: "):
            path = resolve_path(line[len("*** Add File: "):], cwd)
            i += 1
            added = []
            while i < n and not lines[i].startswith("*** "):
                if lines[i].startswith("+"):
                    added.append(lines[i][1:])
                i += 1
            if path:
                ops.append(("Write", {"file_path": path, "content": "\n".join(added)}))
            continue

        if line.startswith("*** Delete File: "):
            path = resolve_path(line[len("*** Delete File: "):], cwd)
            i += 1
            if path:
                ops.append(("Edit", {"file_path": path, "old_string": "", "new_string": ""}))
            continue

        if line.startswith("*** Update File: "):
            src_path = resolve_path(line[len("*** Update File: "):], cwd)
            dest_path = src_path
            i += 1
            if i < n and lines[i].startswith("*** Move to: "):
                moved = resolve_path(lines[i][len("*** Move to: "):], cwd)
                if moved:
                    dest_path = moved
                i += 1

            hunks = []
            cur_old = None
            cur_new = None
            while i < n:
                cur = lines[i]
                if cur == "*** End of File":
                    i += 1
                    continue
                if cur.startswith("*** "):
                    break
                if cur == "@@" or cur.startswith("@@ "):
                    if cur_old is not None and (cur_old or cur_new):
                        hunks.append(("\n".join(cur_old), "\n".join(cur_new)))
                    cur_old, cur_new = [], []
                elif cur.startswith("+"):
                    if cur_old is None:
                        cur_old, cur_new = [], []
                    cur_new.append(cur[1:])
                elif cur.startswith("-"):
                    if cur_old is None:
                        cur_old, cur_new = [], []
                    cur_old.append(cur[1:])
                i += 1

            if cur_old is not None and (cur_old or cur_new):
                hunks.append(("\n".join(cur_old), "\n".join(cur_new)))

            if src_path and dest_path and src_path != dest_path:
                ops.append(("Edit", {"file_path": src_path, "old_string": "", "new_string": ""}))
            if dest_path:
                if len(hunks) > 1:
                    ops.append((
                        "MultiEdit",
                        {
                            "file_path": dest_path,
                            "edits": [{"old_string": o, "new_string": nw} for o, nw in hunks],
                        },
                    ))
                elif len(hunks) == 1:
                    o, nw = hunks[0]
                    ops.append(("Edit", {"file_path": dest_path, "old_string": o, "new_string": nw}))
                else:
                    ops.append(("Edit", {"file_path": dest_path, "old_string": "", "new_string": ""}))
            continue

        if line == "*** End Patch":
            break
        i += 1

    return ops


def normalize_tool_calls(tool_name, tool_input, cwd):
    """List of (Claude tool_name, Claude tool_input) tuples for one Codex tool call."""
    if tool_name in ("Bash", "exec_command", "shell_command", "shell", "local_shell"):
        inp = dict(tool_input) if isinstance(tool_input, dict) else {}
        cmd = inp.get("command") if "command" in inp else inp.get("cmd", "")
        if isinstance(cmd, list):
            cmd = shlex.join(str(part) for part in cmd)
        elif cmd is None:
            cmd = ""
        else:
            cmd = str(cmd)
        workdir = inp.get("workdir")
        if isinstance(workdir, str) and workdir.strip():
            resolved_wd = resolve_path(workdir, cwd)
            if resolved_wd and cwd and os.path.normpath(resolved_wd) != os.path.normpath(cwd):
                cmd = f"cd {shlex.quote(resolved_wd)} && {cmd}"
        normalized = {k: v for k, v in inp.items() if k not in ("cmd", "command")}
        normalized["command"] = cmd
        return [("Bash", normalized)]

    if tool_name in ("apply_patch", "applypatch"):
        if isinstance(tool_input, str):
            patch_text = tool_input
        elif isinstance(tool_input, dict):
            patch_text = (
                tool_input.get("command")
                or tool_input.get("input")
                or tool_input.get("patch")
                or ""
            )
        else:
            patch_text = ""
        parsed = parse_apply_patch(patch_text, cwd)
        if parsed:
            return parsed
        return [(tool_name, tool_input if isinstance(tool_input, dict) else {"command": str(patch_text)})]

    inp = dict(tool_input) if isinstance(tool_input, dict) else {}
    if tool_name in ("Write", "Edit", "MultiEdit", "Read") and isinstance(inp.get("file_path"), str):
        inp["file_path"] = resolve_path(inp["file_path"], cwd)
    return [(tool_name, inp)]


# ---- the hooks Claude Code would run ----------------------------------------------------------

def settings_files(project):
    files = [os.path.join(HOME, ".claude", "settings.json")]
    if project and os.path.realpath(project) != os.path.realpath(HOME):
        files += [
            os.path.join(project, ".claude", "settings.json"),
            os.path.join(project, ".claude", "settings.local.json"),
        ]
    return files


def commands_for(event, tool, project):
    found = []
    seen = set()
    for path in settings_files(project):
        try:
            with open(path) as fh:
                hooks = (json.load(fh).get("hooks") or {}).get(event) or []
        except (OSError, ValueError):
            continue
        for entry in hooks:
            matcher = entry.get("matcher") or ""
            if tool is not None and matcher not in ("", "*"):
                try:
                    if not re.fullmatch(matcher, tool):
                        continue
                except re.error:
                    if matcher != tool:
                        continue
            for hook in entry.get("hooks") or []:
                cmd = hook.get("command")
                if hook.get("type", "command") == "command" and cmd and cmd not in seen:
                    seen.add(cmd)
                    found.append(hook)
    return found


def run_hook(hook, payload, project, cwd):
    env = dict(os.environ)
    env["PATH"] = ":".join(EXTRA_PATH + [env.get("PATH", "/usr/bin:/bin:/usr/sbin:/sbin")])
    if project:
        env["CLAUDE_PROJECT_DIR"] = project
    run_cwd = cwd if cwd and os.path.isdir(cwd) else (project if project and os.path.isdir(project) else HOME)
    try:
        done = subprocess.run(
            hook["command"],
            shell=True,
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            cwd=run_cwd,
            timeout=hook.get("timeout") or 60,
        )
        return {"code": done.returncode, "stdout": done.stdout, "stderr": done.stderr, "timed_out": False}
    except subprocess.TimeoutExpired:
        return {"code": -1, "stdout": "", "stderr": "", "timed_out": True}
    except OSError as error:
        return {"code": -1, "stdout": "", "stderr": str(error), "timed_out": False}


def outcome_of(event, result):
    """What a finished hook asks for, in Claude Code's terms: exit 2 blocks with stderr as the
    reason; exit 0 with JSON on stdout carries a decision or added context."""
    out = {}
    if result["timed_out"]:
        return out
    if result["code"] == 2:
        reason = result["stderr"].strip() or "Blocked by a hook."
        out["deny" if event == "PreToolUse" else "block"] = reason
        return out
    if result["code"] != 0:
        return out
    text = result["stdout"].strip()
    if not text:
        return out
    data = None
    if text.startswith("{"):
        try:
            data = json.loads(text)
        except ValueError:
            pass
    if data is None:
        if event in ("UserPromptSubmit", "SessionStart"):
            out["context"] = text
        return out
    specific = data.get("hookSpecificOutput") or {}
    if event == "PreToolUse":
        decision = specific.get("permissionDecision") or {"block": "deny", "approve": "allow"}.get(data.get("decision"))
        reason = specific.get("permissionDecisionReason") or data.get("reason") or ""
        if decision == "deny":
            out["deny"] = reason or "Denied by a hook."
        elif decision == "ask":
            out["ask"] = reason or "A hook asks for confirmation."
    elif data.get("decision") == "block":
        out["block"] = data.get("reason") or "Blocked by a hook."
    context = specific.get("additionalContext")
    if isinstance(context, str) and context.strip():
        out["context"] = context
    return out


def fire(event, tool, extra, ctx):
    hooks = commands_for(event, tool, ctx["project"])
    if not hooks:
        return []
    payload = {
        "session_id": ctx["session"],
        "transcript_path": ctx["transcript"],
        "cwd": ctx["cwd"],
        "hook_event_name": event,
        **extra,
    }
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(hooks)) as pool:
        results = list(pool.map(lambda h: run_hook(h, payload, ctx["project"], ctx["cwd"]), hooks))
    outcomes = []
    for hook, result in zip(hooks, results):
        outcome = outcome_of(event, result)
        failed = result["timed_out"] or result["code"] not in (0, 2)
        if failed or outcome:
            log({
                "event": event,
                "tool": tool,
                "hook": os.path.basename(hook["command"].split()[0]),
                "session": ctx["session"],
                "code": result["code"],
                "timed_out": result["timed_out"],
                **{k: v[:300] for k, v in outcome.items()},
                **({"stderr": result["stderr"][-300:]} if failed else {}),
            })
        outcomes.append(outcome)
    return outcomes


# ---- per-session state and Claude-format Stop transcript --------------------------------------

def safe_id(session):
    return re.sub(r"[^A-Za-z0-9_.-]", "_", session or "none")


def state_path(kind, session):
    folder = os.path.join(STATE, kind)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, safe_id(session) + ".json")


def load_state(kind, session, default):
    try:
        with open(state_path(kind, session)) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def save_state(kind, session, value):
    path = state_path(kind, session)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh:
        json.dump(value, fh)
    os.replace(tmp, path)


def last_codex_reply(transcript_path):
    """Newest assistant text in a Codex rollout JSONL, used when last_assistant_message is absent."""
    if not isinstance(transcript_path, str) or not transcript_path:
        return None
    path = os.path.expanduser(transcript_path)
    try:
        size = os.path.getsize(path)
        with open(path, "rb") as fh:
            if size > TAIL_BYTES:
                fh.seek(size - TAIL_BYTES)
                fh.readline()
            blob = fh.read()
    except OSError:
        return None

    for line in reversed(blob.splitlines()):
        try:
            rec = json.loads(line)
        except (ValueError, UnicodeDecodeError):
            continue
        if not isinstance(rec, dict):
            continue
        rtype = rec.get("type")
        payload = rec.get("payload") or {}
        if rtype == "response_item" and payload.get("type") == "message" and payload.get("role") == "assistant":
            parts = []
            for part in payload.get("content") or []:
                if isinstance(part, dict) and isinstance(part.get("text"), str) and part["text"]:
                    parts.append(part["text"])
            text = "\n\n".join(parts).strip()
            if text:
                return text
        if rtype == "event_msg" and payload.get("type") == "agent_message":
            msg = payload.get("message")
            if isinstance(msg, str) and msg.strip():
                return msg.strip()
    return None


def write_claude_transcript(ctx, text):
    path = ctx["transcript"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    record = {
        "type": "assistant",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
    }
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh:
        fh.write(json.dumps(record) + "\n")
    os.replace(tmp, path)


# ---- Codex's events ---------------------------------------------------------------------------

def main():
    event = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    if not isinstance(data, dict):
        data = {}

    session_id = data.get("session_id") or "none"
    raw_cwd = data.get("cwd") or ""
    cwd = os.path.abspath(os.path.expanduser(raw_cwd)) if raw_cwd else HOME
    project = resolve_project_root(cwd)
    ctx = {
        "session": session_id,
        "project": project,
        "cwd": cwd,
        "transcript": os.path.join(STATE, "transcripts", safe_id(session_id) + ".jsonl"),
    }

    if event == "SessionStart":
        contexts = []
        mem = tracked_project_memory(project)
        if mem:
            proj_name, mem_dir, mem_file = mem
            try:
                with open(mem_file, encoding="utf-8", errors="replace") as fh:
                    body = fh.read().strip()
            except OSError:
                body = ""
            if body:
                contexts.append(
                    f"Project memory for `{proj_name}` ({mem_file}; topic notes live in {mem_dir}/):\n\n{body}"
                )
        extra = {"source": data.get("source") or "startup"}
        for outcome in fire("SessionStart", None, extra, ctx):
            for key in ("context", "block"):
                val = outcome.get(key)
                if isinstance(val, str) and val.strip():
                    contexts.append(val)
        if contexts:
            answer({
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": "\n\n".join(contexts),
                }
            })
        answer()

    if event == "UserPromptSubmit":
        save_state("stop", session_id, {"blocks": 0})
        if data.get("agent_id"):
            answer()
        outcomes = fire("UserPromptSubmit", None, {"prompt": data.get("prompt") or ""}, ctx)
        blocks = [o["block"] for o in outcomes if o.get("block")]
        contexts = [o["context"] for o in outcomes if o.get("context")]
        if blocks:
            out = {"decision": "block", "reason": "\n\n".join(blocks).strip() or "Blocked by a hook."}
            if contexts:
                out["hookSpecificOutput"] = {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": "\n\n".join(contexts),
                }
            answer(out)
        if contexts:
            answer({
                "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": "\n\n".join(contexts),
                }
            })
        answer()

    if event == "PreToolUse":
        tool_name = data.get("tool_name") or ""
        calls = normalize_tool_calls(tool_name, data.get("tool_input"), cwd)
        tool_use_id = data.get("tool_use_id")
        denies = []
        contexts = []
        for norm_tool, norm_input in calls:
            extra = {"tool_name": norm_tool, "tool_input": norm_input}
            if tool_use_id is not None:
                extra["tool_use_id"] = tool_use_id
            for outcome in fire("PreToolUse", norm_tool, extra, ctx):
                if outcome.get("deny"):
                    denies.append(outcome["deny"])
                elif outcome.get("ask"):
                    # Codex rejects permissionDecision: "ask"; treat as deny with the hook's reason.
                    denies.append(outcome["ask"])
                if outcome.get("context"):
                    contexts.append(outcome["context"])
        if denies:
            specific = {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": "\n\n".join(denies).strip() or "Denied by a hook.",
            }
            if contexts:
                specific["additionalContext"] = "\n\n".join(contexts)
            answer({"hookSpecificOutput": specific})
        if contexts:
            answer({
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "additionalContext": "\n\n".join(contexts),
                }
            })
        # Codex rejects explicit permissionDecision: "allow"; empty stdout + exit 0 allows.
        answer()

    if event == "PostToolUse":
        tool_name = data.get("tool_name") or ""
        calls = normalize_tool_calls(tool_name, data.get("tool_input"), cwd)
        tool_use_id = data.get("tool_use_id")
        tool_response = data.get("tool_response")
        notes = []
        for norm_tool, norm_input in calls:
            extra = {
                "tool_name": norm_tool,
                "tool_input": norm_input,
                "tool_response": tool_response if tool_response is not None else {},
            }
            if tool_use_id is not None:
                extra["tool_use_id"] = tool_use_id
            for outcome in fire("PostToolUse", norm_tool, extra, ctx):
                for key in ("block", "context"):
                    val = outcome.get(key)
                    if isinstance(val, str) and val.strip() and val not in notes:
                        notes.append(val)
        if notes:
            answer({
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "additionalContext": "\n\n".join(notes),
                }
            })
        answer()

    if event == "Stop":
        stop_active = bool(data.get("stop_hook_active"))
        blocks = load_state("stop", session_id, {"blocks": 0}).get("blocks", 0) if stop_active else 0
        if not stop_active:
            save_state("stop", session_id, {"blocks": 0})
        if blocks >= MAX_STOP_BLOCKS:
            answer()
        text = data.get("last_assistant_message")
        if not isinstance(text, str) or not text.strip():
            text = last_codex_reply(data.get("transcript_path"))
        if not text:
            answer()
        write_claude_transcript(ctx, text)
        outcomes = fire("Stop", None, {"stop_hook_active": stop_active or blocks > 0}, ctx)
        block_reasons = [o["block"] for o in outcomes if o.get("block")]
        if block_reasons:
            save_state("stop", session_id, {"blocks": blocks + 1})
            answer({
                "decision": "block",
                "reason": "\n\n".join(block_reasons).strip() or "Blocked by a hook.",
            })
        save_state("stop", session_id, {"blocks": 0})
        answer()

    answer()


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:  # a broken bridge must never stop the agent
        log({"event": sys.argv[1] if len(sys.argv) > 1 else "", "problem": repr(error)[:300]})
        sys.exit(0)
