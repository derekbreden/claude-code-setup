---
name: fable-reads-derek-literally
description: "What Derek and a Fable session found on 2026-11-15 about Fable 5.2 on this project: how it read his words, what the print-book swarm cost and why, and what the usage tools show"
metadata:
  node_type: memory
  type: reference
  originSessionId: ed27cec1-e1f9-4a39-aec7-cc738292539b
  modified: 2026-11-16T00:50:21.574Z
---

On 2026-11-15 Derek asked a Fable session what Fable 5.2 is good at. An Opus helper read his six Fable-led sessions of Nov 12–14 and measured the print-book run ("Printing the Machine", session "PETG float"). At the end he said: "Well, I'll try to remember this, but it would be cool if you remembered too." This is the record, as description.

His words about it:
- "my "your thoughts on this?" was my attempt to see how far it would go on its own, like some models in some modes will just start making changes or at least showing you possible changes ... since Fable didn't even show me a possible change, I thought I had to ask for way more to get it to do anything at all. I overcorrected."
- "I over-exaggerated in a way that I've found to be necessary with some of the other models, and I think that might actually be the main contributing factor here, and pretty much the only lesson to learn here."
- "it might be the case that Fable just has ... a louder volume, a louder range." Medium on Fable feels to him like high or extra-high elsewhere; Max like pressing "keep going" many times.
- What his good runs share, the part he called most important: "actually making the change(s) I expected".
- The "Fable Sessions" section of AGENTS.md: "This is an experiment. I'm uncertain of results so far." Later on Nov 15 he had it taken out (44c16f761), after Opus sessions started handing helpers work they had done themselves: "If we can't say something to Fable only, then it is better for us to say nothing at all so we get our default behavior back."
- On a long solo physics-to-print run: "That is definitely a place where I found value in Fable on a hard problem that I had difficulty engaging other agents on successfully."

What the transcripts showed (the helper's reading, not rechecked):
- His open questions to Fable got an answer and no change; his asks that named a change mostly got it made.
- The book lead's plan and briefs tracked the emphatic phrases in his ask ("vast treasure trove", "look deeply enough", "all the little details") closely. The lead's thinking is stored empty, so that link is the session's inference.
- The book ran one lead, seven readers and nine writers. It told him "roughly ninety pages" and nothing about agents, model or usage.

What the tools do:
- An Agent call that names no model or effort runs the helper on the lead's own. Before `CLAUDE_CODE_SUBAGENT_MODEL` was set on Nov 14, a Fable lead at Max started Fable helpers at Max. It stays set (Derek, Nov 15: "Do that please"): it puts no words in front of any session. In Claude Code 2.1.325 it reaches only a helper whose call names no model and whose type sets none: general-purpose (the default type) and `claude`. Explore and Plan are defined with `model: "inherit"`, so under a Fable lead they still run on Fable. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` would cover them, but it also drops any model a call or type names, Opus sessions' included (they named Fable twice and Haiku twice in this project Nov 1–15); it is off. Between that setting and the AGENTS.md section's removal, no Fable lead had yet started a helper without naming a model, so the setting alone was unproven in a transcript.
- Nothing Claude Code 2.1.325 loads speaks to one model only: CLAUDE.md, AGENTS.md and memory reach every model, and `modelSettings` in settings.json holds only `effortLevel`, `maxEffortLevel` and `autoCompactWindow`. A SessionStart hook's input carries `model`, so a hook could add context for Fable alone, but it runs every session start and misses a mid-session model switch; none is set.
- `/advisor <model>` writes `advisorModel` into `~/.claude/settings.json`, so it applies to every session, Fable-led ones included. Each advisor call sends the whole conversation as uncached input and is recorded under `usage.iterations` as `advisor_message`, outside the message's top-level counts. Derek turned it off on Nov 15.
- `mcp__ccd_session_mgmt__get_usage` shows only the current allowance's percent. After a limit and "Try again" it starts from zero again, so it cannot show that an allowance was used up earlier in the week.
- Summing `usage` per message id with the public price ratios (input 1, cache write 1.25, cache read 0.1, output 5) matched his account of the week's three Fable allowances closely. That weighting is an assumption that fit, not a published formula.
- Work that only reads and writes (history research, transcript mining, writing, review) waits on nothing on the Mac: its tool calls return in a fraction of a second, so nothing paces a swarm but the model. Both Fable limit hits that week came during that kind of work.
- A session's stored thinking blocks are empty; only their duration is kept.

The helper's reports were in the asking session's scratchpad and are not kept. Related: [[more-agents-goal]], [[what-a-session-loaded]].
