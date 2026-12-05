#!/usr/bin/env bash
# A speed bump on writes to the elevation every future session reads as Derek:
# any CLAUDE.md, AGENTS.md, or GEMINI.md; any calibration/ directory; and global
# or project rule files under harness/rules/, harness/codex/,
# harness/antigravity/rules/, .agents/rules/, and ~/.gemini/config/rules/. The
# first attempt on a given file is denied with the advisory below; repeating the
# same call goes through. Allowed, not forbidden — the deny is the only
# PreToolUse outcome whose message reaches the model, so the one-bounce IS the
# warning.
#
# Covers Write / Edit / MultiEdit -> tool_input.file_path (NotebookEdit has no
# business at this elevation but rides the same matcher harmlessly). Bash is
# intentionally NOT covered: no agent has written here that way, and adding
# Bash to the matcher would put the hook on every shell command.

set -euo pipefail

input=$(cat)
file_path=$(printf '%s' "$input" | jq -r '.tool_input.file_path // .tool_input.notebook_path // empty')
session_id=$(printf '%s' "$input" | jq -r '.session_id // "nosession"')

[[ -n "$file_path" ]] || exit 0

base=$(basename "$file_path")
if [[ "$base" != "CLAUDE.md" && "$base" != "AGENTS.md" && "$base" != "GEMINI.md" \
      && "$file_path" != *"/calibration/"* \
      && "$file_path" != "$HOME/Developer/harness/rules/"*.md \
      && "$file_path" != "$HOME/Developer/harness/codex/"*.md \
      && "$file_path" != "$HOME/Developer/harness/antigravity/rules/"*.md \
      && "$file_path" != *"/.agents/rules/"*.md \
      && "$file_path" != "$HOME/.gemini/config/rules/"*.md ]]; then
  exit 0
fi

state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/harness/hooks/state"
marker="$state_dir/elevation-write-$(printf '%s' "$session_id:$file_path" | md5 -q)"

if [[ -e "$marker" ]]; then
  rm -f "$marker"
  exit 0
fi

mkdir -p "$state_dir"
touch "$marker"
find "$state_dir" -type f -name 'elevation-write-*' -mtime +7 -delete 2>/dev/null || true
jq -n --arg f "$file_path" '{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": ("You are writing to \($f) — the elevation every future session reads as Derek. A rule wanting to be written here is usually a TODO for a gap in the repo: the fix that holds is the artifact — changed geometry, a tool, code that teaches by example (~/Developer/harness/calibration/Principle.md). `git why <path>:<line>` prints what was seen and said when a line was put there. If this write truly belongs at this elevation, repeat the same call and it will go through.")
  }
}'
