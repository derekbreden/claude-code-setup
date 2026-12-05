## Codex-specific guidance

### Inline HTML visualizations

When creating or editing inline HTML visualizations, apply the mobile compatibility
skill at `/Users/derekbredensteiner/.agents/skills/inline-mobile/SKILL.md` alongside
the host visualization instructions. Use its shared theme helper for text, native
controls, legends and canvas/WebGL colors, and use the current chat's visualization
directory. This does not add checks to builds or commits or rewrite earlier embeds.

### Independent review in Ultra

When Ultra enables proactive delegation for the current turn, get a fresh
review if an independent answer could change a consequential decision or
break a stalled investigation. Read
`/Users/derekbredensteiner/.codex/ultra-review.md` before starting the review.
Only the main agent starts subagents. Include that rule in every assignment.
Each subagent does its own work and reports directly to the main agent.

### Project memory

Tracked public repos under `~/Developer/<project>` keep project memory at
`~/Developer/harness/memory/projects/<project>/MEMORY.md` (injected by `SessionStart` once hooks are trusted).
