# Codex

OpenAI Codex (desktop app and CLI) wired to match Claude Code, OpenCode, and Antigravity
on this Mac: shared global rules and public global memory, Ultra review guidance, and the
`relay` skill.

Everything global below is linked or rendered into `~/.codex/` by [`../install.sh`](../install.sh).

| File here | Reaches Codex as | What it does |
| --- | --- | --- |
| `AGENTS.extra.md` | concatenated with `../rules/` and `../memory/global/MEMORY.md` into `~/.codex/AGENTS.md` | Codex-specific Ultra review guidance |
| `ultra-review.md` | `~/.codex/ultra-review.md` | independent-review rubric read when Ultra enables proactive delegation |
| `../skills/relay` | `~/.codex/skills/relay` | cross-runtime transcript export and peer relay skill |
