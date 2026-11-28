#!/usr/bin/env python3
"""Runs Claude Code's command hooks inside Google's Antigravity, the app and the CLI.

~/.claude/settings.json and a project's .claude/settings.json name command hooks by event.
~/.gemini/config/hooks.json calls this script at Antigravity's matching points, and the script
gives each of those hooks the JSON Claude Code sends, so one set of hook scripts serves Claude
Code, OpenCode and Antigravity. README.md has the table of events and what is not carried.

usage (from ~/.gemini/config/hooks.json): claude-hooks.py <PreToolUse|PostToolUse|PreInvocation|Stop>

Antigravity's JSON arrives on stdin and its answer goes to stdout:
- PreToolUse: a hook's deny or ask becomes Antigravity's decision, with the hook's reason.
- PostToolUse: Antigravity takes no answer here, so what a hook says (a block reason or added
  context) waits in this conversation's queue and goes to the model before its next call.
- PreInvocation: delivers that queue, and when the user's latest message is new, runs the
  UserPromptSubmit hooks on it and delivers what they add.
- Stop: the Stop hooks read the turn's last message from a transcript file in Claude Code's
  record shape, written here from Antigravity's own transcript; a block sends the model back.
"""
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
STATE = os.path.join(os.environ.get("XDG_STATE_HOME") or os.path.join(HOME, ".local", "state"),
                     "antigravity-claude-hooks")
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

def claude_tool(name, args):
    """(Claude Code's tool name, its tool_input) for one of Antigravity's tool calls."""
    a = args or {}
    if name == "run_command":
        return "Bash", {"command": a.get("CommandLine", ""), "description": a.get("toolSummary", "")}
    if name in ("write_file", "write_to_file"):
        return "Write", {"file_path": a.get("Path") or a.get("TargetFile", ""),
                         "content": a.get("Content") if "Content" in a else a.get("CodeContent", "")}
    if name == "edit_file":
        return "Edit", {"file_path": a.get("Path", ""), "old_string": a.get("Target", ""),
                        "new_string": a.get("Replacement", "")}
    if name == "replace_file_content":
        return "Edit", {"file_path": a.get("TargetFile", ""), "old_string": a.get("TargetContent", ""),
                        "new_string": a.get("ReplacementContent", "")}
    if name == "multi_replace_file_content":
        edits = [{"old_string": c.get("TargetContent", ""), "new_string": c.get("ReplacementContent", "")}
                 for c in (a.get("ReplacementChunks") or []) if isinstance(c, dict)]
        return "MultiEdit", {"file_path": a.get("TargetFile", ""), "edits": edits}
    if name in ("read_file", "view_file"):
        return "Read", {"file_path": a.get("Path") or a.get("AbsolutePath", "")}
    return name, a


# ---- the hooks Claude Code would run ----------------------------------------------------------

def settings_files(project):
    files = [os.path.join(HOME, ".claude", "settings.json")]
    if project:
        files += [os.path.join(project, ".claude", "settings.json"),
                  os.path.join(project, ".claude", "settings.local.json")]
    return files


def commands_for(event, tool, project):
    found = []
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
                if hook.get("type", "command") == "command" and hook.get("command"):
                    found.append(hook)
    return found


def run_hook(hook, payload, project):
    env = dict(os.environ)
    env["PATH"] = ":".join(EXTRA_PATH + [env.get("PATH", "/usr/bin:/bin:/usr/sbin:/sbin")])
    if project:
        env["CLAUDE_PROJECT_DIR"] = project
    try:
        done = subprocess.run(hook["command"], shell=True, input=json.dumps(payload), capture_output=True,
                              text=True, env=env, cwd=project or HOME, timeout=hook.get("timeout") or 60)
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
    with open(state_path(kind, session), "w") as fh:
        json.dump(value, fh)


def note(label, text):
    return f"<system-update>\n{label}\n{text}\n</system-update>"


# ---- the turn's last message, in Claude Code's transcript shape -------------------------------

def last_reply(transcript_path):
    """(text, ISO time) of the newest model reply that holds text, read from Antigravity's log."""
    candidates = []
    if transcript_path:
        base = os.path.expanduser(transcript_path)
        candidates = [base.replace("transcript.jsonl", "transcript_full.jsonl"), base]
    for path in candidates:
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
                return rec["content"], rec.get("created_at")
    return None, None


def write_claude_transcript(ctx, text, when):
    os.makedirs(os.path.dirname(ctx["transcript"]), exist_ok=True)
    record = {"type": "assistant", "timestamp": when or datetime.now(timezone.utc).isoformat(),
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
    session = data.get("conversationId") or "none"
    workspaces = data.get("workspacePaths") or []
    project = workspaces[0] if workspaces else ""
    ctx = {"session": session, "project": project, "cwd": project or HOME,
           "transcript": os.path.join(STATE, "transcripts", re.sub(r"[^A-Za-z0-9_.-]", "_", session) + ".jsonl")}

    if event == "PreToolUse":
        call = data.get("toolCall") or {}
        tool, tool_input = claude_tool(call.get("name", ""), call.get("args"))
        if tool == "Bash" and (call.get("args") or {}).get("Cwd"):
            ctx["cwd"] = call["args"]["Cwd"]
        outcomes = fire("PreToolUse", tool, {"tool_name": tool, "tool_input": tool_input}, ctx)
        denies = [o["deny"] for o in outcomes if o.get("deny")]
        asks = [o["ask"] for o in outcomes if o.get("ask")]
        contexts = [o["context"] for o in outcomes if o.get("context")]
        if contexts:
            queue = load("pending", session, [])
            queue.append(note(f"{tool} hook:", "\n\n".join(contexts)))
            save("pending", session, queue)
        if denies:
            answer({"decision": "deny", "reason": "\n\n".join(denies)})
        if asks:
            answer({"decision": "ask", "reason": "\n\n".join(asks)})
        answer({"decision": "allow"})

    if event == "PostToolUse":
        call = data.get("toolCall") or {}
        tool, tool_input = claude_tool(call.get("name", ""), call.get("args"))
        extra = {"tool_name": tool, "tool_input": tool_input,
                 "tool_response": {"error": data.get("error")} if data.get("error") else {}}
        outcomes = fire("PostToolUse", tool, extra, ctx)
        notes = [o.get("block") or o.get("context") for o in outcomes if o.get("block") or o.get("context")]
        if notes:
            queue = load("pending", session, [])
            queue.append(note(f"{tool} hook:", "\n\n".join(notes)))
            save("pending", session, queue)
        answer({})

    if event == "PreInvocation":
        steps = []
        prompt = data.get("lastUserInput") or ""
        seen = load("prompt", session, {})
        if prompt and prompt != seen.get("text"):
            save("prompt", session, {"text": prompt})
            save("stop", session, {"blocks": 0})
            outcomes = fire("UserPromptSubmit", None, {"prompt": prompt}, ctx)
            blocks = [o["block"] for o in outcomes if o.get("block")]
            contexts = [o["context"] for o in outcomes if o.get("context")]
            if blocks:
                answer({"injectSteps": [{"systemMessage": {"systemMessage": note("UserPromptSubmit hook:", "\n\n".join(blocks))}}],
                        "terminationBehavior": "terminate"})
            if contexts:
                steps.append({"systemMessage": {"systemMessage": note("UserPromptSubmit hook:", "\n\n".join(contexts))}})
        queue = load("pending", session, [])
        if queue:
            save("pending", session, [])
            steps += [{"systemMessage": {"systemMessage": text}} for text in queue]
        answer({"injectSteps": steps} if steps else {})

    if event == "Stop":
        stop = load("stop", session, {"blocks": 0})
        text, when = last_reply(data.get("transcriptPath"))
        if text is None or stop.get("blocks", 0) >= MAX_STOP_BLOCKS:
            answer({"decision": "stop"})
        write_claude_transcript(ctx, text, when)
        outcomes = fire("Stop", None, {"stop_hook_active": stop.get("blocks", 0) > 0}, ctx)
        blocks = [o["block"] for o in outcomes if o.get("block")]
        if blocks:
            save("stop", session, {"blocks": stop.get("blocks", 0) + 1})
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
