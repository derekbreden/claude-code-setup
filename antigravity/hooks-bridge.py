#!/usr/bin/env python3
"""Runs the shared harness command hooks inside Google's Antigravity (app and CLI).

~/.claude/settings.json and a project's .claude/settings.json name command hooks by event.
~/.gemini/config/hooks.json calls this script at Antigravity's matching points, and the script
gives each of those hooks the JSON Claude Code sends, so one set of hook scripts serves Claude
Code, OpenCode and Antigravity. README.md has the table of events and what is not carried.

usage (from ~/.gemini/config/hooks.json): hooks-bridge.py <PreToolUse|PostToolUse|PreInvocation|Stop>

Antigravity's JSON arrives on stdin and its answer goes to stdout:
- PreToolUse: a hook's deny or ask becomes Antigravity's decision, with the hook's reason.
- PostToolUse: Antigravity takes no answer here, so what a hook says (a block reason or added
  context) waits in this conversation's queue and goes to the model before its next call.
- PreInvocation: delivers that queue, and when a new user turn starts on a root session, runs
  the UserPromptSubmit hooks on it and delivers what they add.
- Stop: on a root session ending normally (NO_TOOL_CALL), the Stop hooks read the turn's last
  message from a transcript file in Claude Code's record shape, written here from Antigravity's
  own transcript; a block sends the model back. Child subagents share their root's session id
  for once-per-session guards and skip UserPromptSubmit and Stop.
"""
import concurrent.futures
import fcntl
import json
import os
import re
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
STATE = os.path.join(os.environ.get("XDG_STATE_HOME") or os.path.join(HOME, ".local", "state"),
                     "harness", "antigravity-hooks")
LOG = os.path.join(STATE, "bridge.jsonl")
MAX_STOP_BLOCKS = 5
EXTRA_PATH = [os.path.join(HOME, ".local", "bin"), "/opt/homebrew/bin", "/usr/local/bin"]


def log(entry):
    try:
        os.makedirs(STATE, exist_ok=True)
        with open(LOG, "a") as fh:
            fh.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(), **entry}) + "\n")
    except OSError:
        pass


def answer(obj):
    print(json.dumps(obj))
    sys.exit(0)


# ---- Antigravity's tool calls in Claude Code's names ------------------------------------------

def expand_path(path):
    return os.path.expanduser(path) if isinstance(path, str) and path else ""


def claude_tool(name, args):
    """(Claude Code's tool name, its tool_input) for one of Antigravity's tool calls."""
    a = args or {}
    if name == "run_command":
        return "Bash", {"command": a.get("CommandLine", ""), "description": a.get("toolSummary", "")}
    if name in ("write_file", "write_to_file"):
        return "Write", {"file_path": expand_path(a.get("Path") or a.get("TargetFile", "")),
                         "content": a.get("Content") if "Content" in a else a.get("CodeContent", "")}
    if name == "edit_file":
        edits = a.get("Edits")
        if isinstance(edits, list) and (edits or "Target" not in a):
            return "MultiEdit", {
                "file_path": expand_path(a.get("Path", "")),
                "edits": [{"old_string": e.get("Target", ""), "new_string": e.get("Replacement", "")}
                          for e in edits if isinstance(e, dict)],
            }
        return "Edit", {"file_path": expand_path(a.get("Path", "")), "old_string": a.get("Target", ""),
                        "new_string": a.get("Replacement", "")}
    if name == "replace_file_content":
        return "Edit", {"file_path": expand_path(a.get("TargetFile", "")), "old_string": a.get("TargetContent", ""),
                        "new_string": a.get("ReplacementContent", "")}
    if name == "multi_replace_file_content":
        edits = [{"old_string": c.get("TargetContent", ""), "new_string": c.get("ReplacementContent", "")}
                 for c in (a.get("ReplacementChunks") or []) if isinstance(c, dict)]
        return "MultiEdit", {"file_path": expand_path(a.get("TargetFile", "")), "edits": edits}
    if name in ("read_file", "view_file"):
        return "Read", {"file_path": expand_path(a.get("Path") or a.get("AbsolutePath", ""))}
    return name, a


# ---- root conversation lookup (share once-per-session state across subagents) -----------------

def app_data_dirs(transcript_path=""):
    dirs = []
    if transcript_path:
        p = os.path.expanduser(transcript_path)
        marker = os.sep + "brain" + os.sep
        if marker in p:
            dirs.append(p.split(marker, 1)[0])
    env_dir = os.environ.get("ANTIGRAVITY_APP_DATA_DIR")
    if env_dir:
        dirs.append(os.path.expanduser(env_dir))
    dirs += [os.path.join(HOME, ".gemini", "antigravity"),
             os.path.join(HOME, ".gemini", "antigravity-cli")]
    seen = []
    for d in dirs:
        if d and d not in seen:
            seen.append(d)
    return seen


def resolve_root(conv_id, transcript_path=""):
    """(root_conversation_id, is_child) by walking parent_conversation_id in Antigravity's DB."""
    if not conv_id or conv_id == "none":
        return conv_id or "none", False
    for d in app_data_dirs(transcript_path):
        db_path = os.path.join(d, "conversation_summaries.db")
        if not os.path.isfile(db_path):
            continue
        try:
            con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=0.5)
        except sqlite3.Error:
            continue
        try:
            current = conv_id
            is_child = False
            for _ in range(8):
                row = con.execute(
                    "SELECT parent_conversation_id, nesting_depth FROM conversation_summaries WHERE conversation_id = ?",
                    (current,),
                ).fetchone()
                if not row:
                    break
                parent, depth = row[0], row[1] or 0
                if depth > 0 or parent:
                    is_child = True
                if not parent:
                    return current, is_child
                current = parent
            if is_child:
                return current, True
        except sqlite3.Error:
            continue
        finally:
            con.close()
    return conv_id, False


# ---- the hooks Claude Code would run ----------------------------------------------------------

def settings_files(project):
    files = [os.path.join(HOME, ".claude", "settings.json")]
    if project:
        files += [os.path.join(project, ".claude", "settings.json"),
                  os.path.join(project, ".claude", "settings.local.json")]
    return files


def commands_for(event, tool, project):
    found = []
    seen = set()
    for path in settings_files(project):
        try:
            hooks = (json.load(open(path)).get("hooks") or {}).get(event) or []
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


def run_hook(hook, payload, project):
    env = dict(os.environ)
    env["PATH"] = ":".join(EXTRA_PATH + [env.get("PATH", "/usr/bin:/bin:/usr/sbin:/sbin")])
    if project:
        env["CLAUDE_PROJECT_DIR"] = project
    try:
        done = subprocess.run(hook["command"], shell=True, input=json.dumps(payload), capture_output=True,
                              text=True, encoding="utf-8", errors="replace", env=env, cwd=project or HOME,
                              timeout=hook.get("timeout") or 60)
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
        if event == "UserPromptSubmit":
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
    payload = {"session_id": ctx["session"], "transcript_path": ctx["transcript"], "cwd": ctx["cwd"],
               "hook_event_name": event, **extra}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(hooks)) as pool:
        results = list(pool.map(lambda h: run_hook(h, payload, ctx["project"]), hooks))
    outcomes = []
    for hook, result in zip(hooks, results):
        outcome = outcome_of(event, result)
        failed = result["timed_out"] or result["code"] not in (0, 2)
        if failed or outcome:
            log({"event": event, "tool": tool, "hook": os.path.basename(hook["command"].split()[0]),
                 "session": ctx["session"], "code": result["code"], "timed_out": result["timed_out"],
                 **{k: v[:300] for k, v in outcome.items()},
                 **({"stderr": result["stderr"][-300:]} if failed else {})})
        outcomes.append(outcome)
    return outcomes


# ---- per-conversation state -------------------------------------------------------------------

def state_path(kind, session):
    folder = os.path.join(STATE, kind)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, re.sub(r"[^A-Za-z0-9_.-]", "_", session or "none") + ".json")


def load(kind, session, default):
    try:
        return json.load(open(state_path(kind, session)))
    except (OSError, ValueError):
        return default


def save(kind, session, value):
    path = state_path(kind, session)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh:
        json.dump(value, fh)
    os.replace(tmp, path)


def update_pending(conv_id, item=None):
    """Locked append (item != None) or atomic drain (item is None) of a conversation's queue."""
    path = state_path("pending", conv_id)
    with open(path + ".lock", "w") as lock_fh:
        fcntl.flock(lock_fh, fcntl.LOCK_EX)
        try:
            queue = json.load(open(path))
            if not isinstance(queue, list):
                queue = []
        except (OSError, ValueError):
            queue = []
        if item is not None:
            queue.append(item)
            save("pending", conv_id, queue)
            return queue
        if queue:
            save("pending", conv_id, [])
        return queue


def note(label, text):
    return f"<system-update>\n{label}\n{text}\n</system-update>"


# ---- the turn's last message, in Claude Code's transcript shape -------------------------------

def transcript_candidates(transcript_path, conv_id=""):
    candidates = []
    if transcript_path:
        base = os.path.expanduser(transcript_path)
        candidates += [base.replace("transcript.jsonl", "transcript_full.jsonl"), base]
    if conv_id and conv_id != "none":
        for d in app_data_dirs(transcript_path):
            logs = os.path.join(d, "brain", conv_id, ".system_generated", "logs")
            candidates += [os.path.join(logs, "transcript_full.jsonl"),
                           os.path.join(logs, "transcript.jsonl")]
    seen = []
    for p in candidates:
        if p and p not in seen:
            seen.append(p)
    return seen


def last_reply(transcript_path, conv_id=""):
    """Text of the newest model reply that holds text, read from Antigravity's log."""
    for path in transcript_candidates(transcript_path, conv_id):
        try:
            with open(path, errors="replace") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        for line in reversed(lines):
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            if rec.get("type") == "PLANNER_RESPONSE" and isinstance(rec.get("content"), str) and rec["content"].strip():
                return rec["content"]
    return None


def last_user_step_key(transcript_path, conv_id=""):
    """Monotonic identifier of the newest USER_INPUT step, so identical prompts still reset Stop."""
    for path in transcript_candidates(transcript_path, conv_id):
        if path.endswith("transcript_full.jsonl"):
            continue  # compact transcript.jsonl is much smaller and carries step_index + created_at
        try:
            with open(path, errors="replace") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        for line in reversed(lines):
            if '"USER_INPUT"' not in line:
                continue
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            if rec.get("type") == "USER_INPUT":
                return f"{rec.get('step_index')}:{rec.get('created_at', '')}"
    return None


def write_claude_transcript(ctx, text):
    os.makedirs(os.path.dirname(ctx["transcript"]), exist_ok=True)
    # Stamp current UTC time, not PLANNER_RESPONSE.created_at (which is when the step started
    # before thinking/generation and looks stale to _last_assistant_text.py's 5s freshness check).
    record = {"type": "assistant", "timestamp": datetime.now(timezone.utc).isoformat(),
              "message": {"role": "assistant", "content": [{"type": "text", "text": text}]}}
    with open(ctx["transcript"], "w") as fh:
        fh.write(json.dumps(record) + "\n")


# ---- Antigravity's events ---------------------------------------------------------------------

def main():
    event = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    conv_id = data.get("conversationId") or "none"
    transcript_path = data.get("transcriptPath") or ""
    root_id, is_child = resolve_root(conv_id, transcript_path)
    workspaces = data.get("workspacePaths") or []
    project = workspaces[0] if workspaces else ""
    cwd = data.get("cwd") or project or HOME
    ctx = {"session": root_id, "project": project, "cwd": cwd,
           "transcript": os.path.join(STATE, "transcripts", re.sub(r"[^A-Za-z0-9_.-]", "_", root_id) + ".jsonl")}

    if event == "PreToolUse":
        call = data.get("toolCall") or {}
        tool, tool_input = claude_tool(call.get("name", ""), call.get("args"))
        outcomes = fire("PreToolUse", tool, {"tool_name": tool, "tool_input": tool_input}, ctx)
        denies = [o["deny"] for o in outcomes if o.get("deny")]
        asks = [o["ask"] for o in outcomes if o.get("ask")]
        contexts = [o["context"] for o in outcomes if o.get("context")]
        if contexts:
            update_pending(conv_id, note(f"{tool} hook:", "\n\n".join(contexts)))
        if denies:
            answer({"decision": "deny", "reason": "\n\n".join(denies)})
        if asks:
            answer({"decision": "ask", "reason": "\n\n".join(asks)})
        answer({"decision": "allow"})

    if event == "PostToolUse":
        call = data.get("toolCall") or {}
        tool, tool_input = claude_tool(call.get("name", ""), call.get("args"))
        tool_response = {}
        if data.get("error"):
            tool_response["error"] = data["error"]
        for key in ("result", "output", "stdout", "stderr"):
            if key in data and data[key] is not None:
                tool_response[key] = data[key]
        extra = {"tool_name": tool, "tool_input": tool_input, "tool_response": tool_response}
        outcomes = fire("PostToolUse", tool, extra, ctx)
        notes = [o.get("block") or o.get("context") for o in outcomes if o.get("block") or o.get("context")]
        if notes:
            update_pending(conv_id, note(f"{tool} hook:", "\n\n".join(notes)))
        answer({})

    if event == "PreInvocation":
        steps = []
        prompt = data.get("lastUserInput") or ""
        if not is_child and prompt:
            seen = load("prompt", root_id, {})
            step_key = last_user_step_key(transcript_path, conv_id)
            is_new = (step_key is not None and step_key != seen.get("step")) or (
                step_key is None and prompt != seen.get("text"))
            if is_new:
                save("prompt", root_id, {"text": prompt, "step": step_key})
                save("stop", root_id, {"blocks": 0})
                outcomes = fire("UserPromptSubmit", None, {"prompt": prompt}, ctx)
                blocks = [o["block"] for o in outcomes if o.get("block")]
                contexts = [o["context"] for o in outcomes if o.get("context")]
                if blocks:
                    answer({"injectSteps": [{"systemMessage": {"systemMessage": note("UserPromptSubmit hook:", "\n\n".join(blocks))}}],
                            "terminationBehavior": "terminate"})
                if contexts:
                    steps.append({"systemMessage": {"systemMessage": note("UserPromptSubmit hook:", "\n\n".join(contexts))}})
        queue = update_pending(conv_id)
        if queue:
            steps += [{"systemMessage": {"systemMessage": text}} for text in queue]
        answer({"injectSteps": steps} if steps else {})

    if event == "Stop":
        if is_child:
            answer({"decision": "stop"})
        term_reason = data.get("terminationReason")
        if term_reason and term_reason != "NO_TOOL_CALL":
            answer({"decision": "stop"})
        stop = load("stop", root_id, {"blocks": 0})
        text = last_reply(transcript_path, conv_id)
        if text is None or stop.get("blocks", 0) >= MAX_STOP_BLOCKS:
            answer({"decision": "stop"})
        write_claude_transcript(ctx, text)
        outcomes = fire("Stop", None, {"stop_hook_active": stop.get("blocks", 0) > 0}, ctx)
        blocks = [o["block"] for o in outcomes if o.get("block")]
        if blocks:
            save("stop", root_id, {"blocks": stop.get("blocks", 0) + 1})
            answer({"decision": "continue", "reason": note("Stop hook:", "\n\n".join(blocks))})
        answer({"decision": "stop"})

    answer({})


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:  # a broken bridge must never stop the agent
        log({"event": sys.argv[1] if len(sys.argv) > 1 else "", "problem": repr(error)[:300]})
        print(json.dumps({"decision": "allow"} if (len(sys.argv) > 1 and sys.argv[1] == "PreToolUse") else {}))
