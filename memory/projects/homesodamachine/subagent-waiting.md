---
name: subagent-waiting
description: "How a background subagent can wait in Claude Code 2.1.330, tested 2026-11-22: its commands survive its reply, it is parked and woken when they end; the 3-minute cut-off goes away on a 1-hour subagent cache (subagentPromptCacheTtl); the first-turn condition on waking"
metadata:
  node_type: memory
  type: reference
  originSessionId: 2157dd14-5ee3-40bd-994a-be391e64d1ec
  modified: 2026-11-22T19:54:47.826Z
---

Tested on 2026-11-22 in session `2157dd14` (Claude Code 2.1.330, desktop app), after Derek asked
why the pump-bench subagent of [[pgrep-wait-matches-itself]] could not wait. His words: "subagents
can't do work? Because they can't be trusted to do work? The end result is they try to do the
work anyways and it just creates headaches for all of us. Use a pen Sideshow Bob." and "No I
don't want to "just not use subagents for this work" - that's rather missing the point."

What the tests showed:
- Default settings: a background subagent's foreground command was moved to the background at
  180 s. The subagent then replied. The command was not killed: it finished 15 s later. The lead
  was told the agent "is waiting on its own background work" and "may resume on its own when
  that work completes". An earlier note and the session "Sub agent pump inactivity" said such
  commands are killed at the reply; the code says that only of a synchronous (foreground)
  subagent.
- With `"subagentPromptCacheTtl": "1h"` in `.claude/settings.local.json`, picked up with no
  restart, the next subagent's requests wrote a 1-hour cache and its 240 s foreground command
  returned normally. The file was put back afterwards. Derek turned the setting on for the
  whole Mac later that day: [[subagent-one-hour-cache-on]].
- Waking works on 2.1.330. A subagent told to start a command with `run_in_background`, reply
  and stop was resumed 4 s after the command ended, with the completion notice as its prompt,
  while the lead was mid-turn. The lead's queue rows show `delivered_to_agent`. The same is in
  session `deb23c60` on 2026-11-15 (2.1.325).
- One condition: while the lead was still in the first turn of its session, two parked
  subagents were not woken for up to 17 minutes after their commands ended. Both were woken the
  second that first turn ended. The code's wake router returns early when no main-loop context
  is saved yet.
- Each time a subagent parks, its lead gets a notice with the subagent's text so far as an
  interim result. On 2026-11-15 a lead took that for the final report and stopped the helper.
- No subagent did this unasked: the pump subagent kept calling tools for two hours. The test
  subagents were told to stop.

What the code says (strings and logic read from the 2.1.330 binary):
- The 180 s cut-off applies to a background subagent only while its requests use the 5-minute
  cache; on "1h" or "off" it is zero. Cache lifetime for everything outside the main
  conversation comes from, in order: `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`, the
  `subagentPromptCacheTtl` setting, an agent definition's `experimental.cacheTtl`
  (its "1h" is ignored in overage), `ENABLE_PROMPT_CACHING_1H`. The main conversation gets 1 h
  on a subscription by default; subagents get 5 minutes.
- A foreground command's ceiling is `BASH_MAX_TIMEOUT_MS`, ten minutes when unset. At its own
  timeout a command is moved to the background, not killed.
- `sleep N` as the first command is blocked from 25 s up; shorter ones pass.
- Separate from Claude Code's block: Derek's own hook
  `~/Developer/claude-code-setup/hooks/block-task-sleep-poll.sh` denies, once per session, the
  first Bash command that both sleeps and names a harness `/tasks/<id>.output` file. A wait on
  a run's own redirected output file does not trip it.
- An async subagent is told only "You will be notified when it completes". Nothing it is shown
  says it may stop and be woken. The harness text for an agent whose commands do end with its
  reply says: wait "with one foreground shell command that blocks until the output file shows
  what you need", and next time run such a command in the foreground.

Cost, from the pump subagent's own usage rows: six times it went more than five minutes
between requests and re-wrote its whole context (about 270k tokens each). Its same requests on
a 1-hour cache come to roughly 70% of what it used, by the public price ratios (5-minute write
1.25, 1-hour write 2, read 0.1, output 5). That weighting is an assumption, as in
[[fable-reads-derek-literally]].

Reading the binary: it is a Bun build with the JavaScript as text;
`python3` with `mmap` and `re` over
`~/Library/Application Support/Claude/claude-code/<version>/<hash>/claude.app/Contents/MacOS/claude`
finds a message's wording and the code beside it in seconds. Minified names differ per chunk.

Related: [[what-a-session-loaded]], [[turn-end-markers]], [[diagnosing-slow-agents]]

Index line before its 2026-11-27 trim: 2026-11-22 tests: a background subagent's command survives its reply and the agent is woken when it ends (not while its lead is in a first turn); `subagentPromptCacheTtl: "1h"` lifts the 3-minute cut-off; reading the app's Claude Code binary
