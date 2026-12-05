---
name: fable-reads-derek-literally
description: "Derek's 2026-11-15 observations on Fable 5.2 (literal reading, louder effort range, why no model-specific rule sits in global instructions) plus active CLAUDE_CODE_SUBAGENT_MODEL and Claude Code usage/settings facts"
metadata:
  type: reference
  model: Antigravity, gemini-4-neon, xhigh effort
---

On 2026-11-15 Derek reviewed his Fable 5.2 sessions and asked that this be remembered as description (not a rule):

- **Derek's observations:**
  - Open questions ("your thoughts on this?") got an answer and no edits, whereas asks naming a change got it made; he noticed he had over-exaggerated prompts out of habit from other models ("I over-exaggerated in a way that I've found to be necessary with some of the other models, and I think that might actually be the main contributing factor here, and pretty much the only lesson to learn here.").
  - Effort range feels louder on Fable: Medium feels like high/extra-high elsewhere, Max like pressing "keep going" repeatedly.
  - He found real value in Fable on hard solo problems that other agents struggled to engage with, and what mattered most across good runs was "actually making the change(s) I expected".
  - He removed the experimental "Fable Sessions" section from `AGENTS.md` because putting Fable-specific wording into instructions read by all models degraded Opus sessions: "If we can't say something to Fable only, then it is better for us to say nothing at all so we get our default behavior back."

- **Active Claude Code settings & tool facts:**
  - `"CLAUDE_CODE_SUBAGENT_MODEL": "opus"` is set in `~/.claude/settings.json` (by Derek's choice, Nov 15) so subagent calls that omit a model do not inherit Fable. It reaches `general-purpose` and `claude` helpers, **not** `Explore` or `Plan` (which define `model: "inherit"`). `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` stays off so explicit model requests still work.
  - No static instruction file in Claude Code targets a single model (`CLAUDE.md`, `AGENTS.md`, and memory load for all models; `modelSettings` in `settings.json` holds only `effortLevel`, `maxEffortLevel`, and `autoCompactWindow`).
  - `/advisor <model>` writes `advisorModel` globally in `~/.claude/settings.json` and sends full uncached context on each call (`usage.iterations` `advisor_message`); Derek turned it off on Nov 15.
  - `mcp__ccd_session_mgmt__get_usage` reports only the current allowance percentage (resets to 0 after a limit/"Try again").
  - Stored thinking blocks in Claude transcripts are empty; only their duration is recorded. Pure read/write swarms hit no local Mac bottleneck and are paced only by model throughput.

Related: [[what-a-session-loaded]], [[subagent-one-hour-cache-on]], [[subagent-waiting]].
