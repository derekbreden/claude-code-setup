---
name: subagent-one-hour-cache-on
description: "subagentPromptCacheTtl is \"1h\" in ~/.claude/settings.json since 2026-11-22, a trial Derek asked for; why it is on, and his note to consider removing it once Claude Code makes it irrelevant or it turns counterproductive"
metadata:
  node_type: memory
  type: project
  originSessionId: 2157dd14-5ee3-40bd-994a-be391e64d1ec
  modified: 2026-11-22T19:54:43.571Z
---

`"subagentPromptCacheTtl": "1h"` is in `~/.claude/settings.json`, top level, under `model`. It
went in on 2026-11-22 at 13:54 CST, on Claude Code 2.1.330. It covers every subagent, workflow
agent and helper request on this Mac. It took effect with no restart: a subagent started
seconds later wrote a 1-hour cache.

Derek, 2026-11-22: "Let us try turning it on. Put something memory about this being on and when
and why we did it and a note about considering removing it as it becomes irrelevant or
counterproductive - which seems likely to happen in the near future at the pace of change we
have from Anthropic here."

**Why:** That day a pump-bench subagent spent two hours inventing wait loops. On the default
5-minute subagent cache, Claude Code moves a background subagent's foreground command aside at
three minutes, and any wait past five minutes makes the subagent re-send its whole history at
write price. On the 1-hour cache neither happens: a subagent can wait with one command that
blocks for up to ten minutes. Derek did not want to stop using subagents for such work ("that's
rather missing the point") and did not want to fight the harness; this is Anthropic's own
setting, and the main conversation already gets the 1-hour cache by default. The tests are in
[[subagent-waiting]].

**How to apply:** It is a trial, and his note stands: consider removing it. The rest of this
paragraph is the saving session's reading of when, not his. It is irrelevant once a subagent
on the default cache can wait anyway: Claude Code drops the three-minute cut-off, gives
subagents the 1-hour cache by default, or tells a subagent it may stop and be woken. It is
counterproductive if subagent work that never waits uses visibly more of the allowance
(1-hour cache writes cost more per token), or if subagents sit blocked on hung commands. To
check after a Claude Code update, put `"subagentPromptCacheTtl": "5m"` in
`.claude/settings.local.json` for a few minutes, which overrides the user file, and have one
subagent run one 200-second command in the foreground. "Command was moved to the background
(ID: …) after running for 180s" means the cut-off is still there and the setting still does
its job. A normal return means it can go. Take the test line out afterwards.

Related: [[pgrep-wait-matches-itself]], [[fable-reads-derek-literally]]

Index line before its 2026-11-27 trim: in ~/.claude/settings.json since 2026-11-22 as a trial; why; Derek's note to consider removing it as Claude Code changes; how to check whether it still does anything
