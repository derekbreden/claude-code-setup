---
name: queued-messages-wait-for-turn
description: "A message to a linked session that is mid-turn waits until that turn ends, which can be hours; stop the turn when the message changes the work"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3c1b4b6b-0dc3-4d92-ba05-b37de0e33971
  modified: 2026-11-06T07:50:21.589Z
---

On 2026-11-05 the enclosure session ("Enclosure build step in Rust, no Python") ran one turn for hours. Every message I sent it came back "queued" and none reached it until it landed. Then all six arrived at once, and it planned new work from the oldest one, a brief the later ones had replaced. Derek caught it: "So has everything that agent been working on been wasted because it received none of your messages?" and "And you still can't stop it?"

**Why:** send_message and SendMessage deliver into a running turn only when that turn ends. `stop_session` ends the turn, like pressing Stop there, and the queued messages run next. Stopping a session you started needs no prompt, and nothing forbids it.

**How to apply:** when a message changes what a busy session should be doing, stop its turn right after sending, then check with `list_events` that the message reached it. When several queued messages go out, send one current brief rather than a chain of corrections the session will read oldest first. Related: [[relay-send-to-codex]].

**But not a session Derek is driving himself.** On 2026-11-06 I stopped "Enclosure display LED pins", Derek's own session, to deliver a relay he had approved. The stop landed on a tool call the session had in flight, and the session read it as "The user doesn't want to proceed with this tool use". It then told Derek he had rejected its `git status`, and it read my brief as answering his "implement it", which it didn't. Stop only sessions you started. For one Derek is driving, let the message queue and tell him it's waiting there.

Index line before its 2026-11-13 trim: a message to a mid-turn session waits until the turn ends; stop_session ends it so the message runs next; send one current brief (2026-11-05)
