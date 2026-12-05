#!/usr/bin/env bash
# Wire this repo's Claude Code, Codex and OpenCode customizations into their clients.
#
# This is the single place that registers everything touching ~/.claude, so the
# convention can't drift: add an artifact, register it here. Re-runnable.
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 1) Slash commands MUST live under ~/.claude/commands/ (no settings entry exists
#    for them), so symlink each tracked command file into place. Global user
#    instructions live at ~/.claude/CLAUDE.md.
mkdir -p "$HOME/.claude/commands"
for cmd in "$REPO"/jsonl2md/commands/*.md; do
  [ -e "$cmd" ] || continue
  ln -sfn "$cmd" "$HOME/.claude/commands/$(basename "$cmd")"
  echo "command  -> ~/.claude/commands/$(basename "$cmd")"
done
ln -sfn "$REPO/claude/CLAUDE.md" "$HOME/.claude/CLAUDE.md"
echo "claude   -> ~/.claude/CLAUDE.md"

# 2) Hooks are referenced by ABSOLUTE PATH from ~/.claude/settings.json (there is
#    no ~/.claude/hooks/ auto-load). This script keeps them executable and prints
#    the base path to use; it does not rewrite the hand-curated settings.json.
chmod +x "$REPO"/hooks/*.sh 2>/dev/null || true
echo
echo "hooks live at: $REPO/hooks/"
echo "reference them in ~/.claude/settings.json as:  $REPO/hooks/<name>.sh"

# 3) Codex discovers personal skills under ~/.codex/skills/. Keep the tracked
#    source here and expose the directory itself, so edits take effect without a
#    copied installation drifting away from the repo.
mkdir -p "$HOME/.codex/skills"
ln -sfn "$REPO/codex/skills/relay" "$HOME/.codex/skills/relay"
echo
echo "skill    -> ~/.codex/skills/relay"

# 4) OpenCode loads plugin directories from ~/.config/opencode/plugins/. Expose the tracked
#    plugins there: claude-hooks, so OpenCode sessions run the hooks settings.json names,
#    shell-tools, so its shell runs the grep and find that Claude Code's shell runs, and
#    inkling-thinking, so Inkling 2 Mini keeps its thinking from one step to the next. The
#    instruction files are named by path in the hand-curated ~/.config/opencode/opencode.jsonc.
mkdir -p "$HOME/.config/opencode/plugins"
ln -sfn "$REPO/opencode/claude-hooks" "$HOME/.config/opencode/plugins/claude-hooks"
ln -sfn "$REPO/opencode/shell-tools" "$HOME/.config/opencode/plugins/shell-tools"
ln -sfn "$REPO/opencode/inkling-thinking" "$HOME/.config/opencode/plugins/inkling-thinking"
echo
echo "plugin   -> ~/.config/opencode/plugins/claude-hooks"
echo "plugin   -> ~/.config/opencode/plugins/shell-tools"
echo "plugin   -> ~/.config/opencode/plugins/inkling-thinking"

# 5) Antigravity discovers global hooks, MCP config, rules and skills under ~/.gemini/config/.
#    Project-specific MEMORY.md lives inside each project's .agents/rules/memory-index.md so it
#    stays scoped to that repo rather than loading globally.
mkdir -p "$HOME/.gemini/config/rules" "$HOME/.gemini/config/skills"
chmod +x "$REPO/antigravity/claude-hooks.py" 2>/dev/null || true
ln -sfn "$REPO/antigravity/hooks.json" "$HOME/.gemini/config/hooks.json"
ln -sfn "$REPO/antigravity/mcp_config.json" "$HOME/.gemini/config/mcp_config.json"
ln -sfn "$REPO/antigravity/rules/memory-notes.md" "$HOME/.gemini/config/rules/memory-notes.md"
ln -sfn "$REPO/antigravity/rules/chrome.md" "$HOME/.gemini/config/rules/chrome.md"
ln -sfn "$REPO/antigravity/rules/visuals.md" "$HOME/.gemini/config/rules/visuals.md"
ln -sfn "$REPO/codex/skills/relay" "$HOME/.gemini/config/skills/relay"
if [ -L "$HOME/.gemini/config/rules/memory-index.md" ]; then
  rm -f "$HOME/.gemini/config/rules/memory-index.md"
fi
echo
echo "agy      -> ~/.gemini/config/{hooks.json,mcp_config.json,rules/{memory-notes,chrome,visuals}.md,skills/relay}"

# 6) The transcript offload is a LaunchAgent: every hour it moves the transcripts
#    of archived sessions into iCloud Drive and brings back any session that has
#    returned to the sidebar. The plist is rendered from the tracked template
#    (launchd resolves nothing itself: no $HOME, no PATH lookup) and
#    (re)bootstrapped in the login domain.
LABEL="com.derekbredensteiner.transcript-offload"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PYTHON=/opt/homebrew/bin/python3
[ -x "$PYTHON" ] || PYTHON=/usr/bin/python3
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/.config/transcript-offload"
sed -e "s|__PYTHON__|$PYTHON|g" -e "s|__REPO__|$REPO|g" -e "s|__HOME__|$HOME|g" \
  "$REPO/launchd/$LABEL.plist.in" > "$PLIST"
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo
echo "agent    -> $PLIST  (log: ~/.config/transcript-offload/offload.log)"
