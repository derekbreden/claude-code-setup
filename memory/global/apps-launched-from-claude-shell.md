---
name: apps-launched-from-claude-shell
description: "`open -a Codex` from a Claude shell hands the app CLAUDECODE=1 and this session's CLAUDE_CODE_SESSION_ID, so every Codex agent signs commits with the Claude title via whoami; relaunch with `env -i … open -a` (tested 2026-11-01)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0d2ce915-f79b-428c-a233-1ad492e211df
  modified: 2026-11-01T17:15:55.257Z
---

An app opened from a Claude Code shell inherits that shell's environment, CLAUDECODE=1, CLAUDE_CODE_ENTRYPOINT and CLAUDE_CODE_SESSION_ID among it. On 2026-11-01 at 06:51Z a Claude session reopened Codex with `open -a Codex`. Every Codex agent shell then carried that Claude session's id. Because `jsonl2md.py whoami` and `caller_has_peer_channel()` trust CLAUDECODE over CODEX_THREAD_ID, whoami answered the Claude session's title. Codex commits went to main with `Session: Bigger plan review` (8a225a3a2, 284c3e800, 125263639), and `send` treated Codex agents as Claude callers.

**Why:** the Session trailer is how Derek traces which agent did what ([[tracing-provenance-in-transcripts]]). A running app's environment can't be changed, and quitting Codex aborts every agent's turn.

**How to apply:** have Derek open the app from the Dock, or launch it from a Claude shell with a Dock-like environment: `env -i HOME="$HOME" USER="$USER" LOGNAME="$LOGNAME" SHELL="$SHELL" TMPDIR="$TMPDIR" PATH="$PATH" COMMAND_MODE=unix2003 SSH_AUTH_SOCK="$SSH_AUTH_SOCK" /usr/bin/open -a /Applications/Codex.app`. This was tested on 2026-11-01 at 17:13Z. The main process carried only those variables, and the app-server then read Derek's zsh environment by itself: HOMEBREW_*, BUN_INSTALL, and OPENAI_API_KEY from `.zshrc`. So the minimal environment costs agents nothing. To quit, `osascript -e 'quit app id "com.openai.codex"'` took 90 s, and two leftover processes needed SIGTERM. The script is `restart_codex.py` in that session's scratchpad, which a reboot wipes. After a restart no window holds a thread, and the relay fails until it is reopened ([[relay-send-to-codex]]). To check a running app: `ps eww -o command= -p <pid> | tr ' ' '\n' | grep CLAUDE`.

Index line before its 2026-11-13 trim: `open -a Codex` from a Claude shell leaks CLAUDECODE and the session id into every Codex agent (2026-11-01); open apps from the Dock
