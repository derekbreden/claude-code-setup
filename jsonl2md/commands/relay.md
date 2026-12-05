---
description: Pull other agents' clean transcripts INTO this one — Claude Code, Codex, OpenCode, and Antigravity alike, rendered with jsonl2md and read in. Local only; no cross-session messaging.
argument-hint: <source session title(s) or hint>
disable-model-invocation: true
allowed-tools: Bash(python3 ~/Developer/harness/jsonl2md/jsonl2md.py:*), Bash(jsonl2md:*), Read
---

Relay the contents of the user's other agents INTO this one. Four runtimes work this machine — **Claude Code**, **Codex**, **OpenCode**, and **Antigravity** — and all four are readable the same way: render the clean transcript with our shared exporter and read it into context. There is NO cross-session messaging here — you never write to or notify those sessions, you just read their transcripts off disk.

Request: **$ARGUMENTS**

Steps:

1. **Find them.** Run:
   `jsonl2md board`
   That is one roster across all four runtimes, with `RUNTIME` and `STATUS` columns saying which
   runtime each title belongs to and whether it is working or idle. **A title absent from one
   runtime is not a missing session — it may live in another runtime**, so read the whole board
   before reporting anything unfindable.
   Separate the session names from everything else in the request above — the arguments usually carry a job as well as the names ("read X and Y, then finish what they leave undone"). **Every session named anywhere in the request above is one to pull**, whether it's the leading argument or named only inside the job. Match each one to exactly one title. If one is ambiguous or not listed, show its candidates and ask which — never guess — and pull the ones that did resolve while you wait. They're the sources, so none may be this current session. (Add `--cwd <path>` if a session lives in a different project, or `--all-projects` on OpenCode/Antigravity list commands.)

2. **Render each clean transcript.** The verb follows the runtime the board named.

   A **Claude Code** session:
   `jsonl2md export-session "<matched title>" --out /tmp`
   It prints the path of the `.md` it wrote. For a very long one, instead grab the tail:
   `jsonl2md delta "<matched title>" --tail 40`

   A **Codex** task:
   `jsonl2md export-codex-session "<matched title>" --out /tmp`
   Tail shortcut: `jsonl2md export-codex-session "<matched title>" --tail 40`

   An **OpenCode** session:
   `jsonl2md export-opencode-session "<matched title>" --out /tmp`
   Tail shortcut: `jsonl2md export-opencode-session "<matched title>" --tail 40`

   An **Antigravity** conversation:
   `jsonl2md export-antigravity-session "<matched title>" --out /tmp`
   Tail shortcut: `jsonl2md export-antigravity-session "<matched title>" --tail 40`

   All `--tail` flags print to stdout — no file. To carry a long transcript whole rather than
   only its end, add `--compact` to any export or `delta` command: the user's turns come through
   intact and each run of consecutive agent turns is cut in the middle, marked with what it
   removed.

3. **Read them in.** Read each `.md` it wrote (or use the tail stdout). Then give the user a 2–4 line orientation **per session** — what it was doing and where it left off — plus a line on how they relate when they share a tree. Then ask what they want to bring over or do here, unless the request above already told you.

**Pull every session the arguments name, all of them, in this one invocation.** Don't go pulling sessions the user didn't name — that is the limit, and it is the only one. If taking them all in full would crowd this context, reach for `--tail` on the longer ones rather than deferring any of them: splitting one request across several `/relay` calls buys nothing, since the transcripts land in the same context either way, and it makes the user ask twice for what they asked once.

Read-only: this never writes to, messages, or disturbs the source sessions, and pulling a session in is not a request to message it. The user relays a session so you can work from what it did; anything you would tell it goes to the user. When the user does ask you to send it something, `/relay-send` has the routes.

This command is not model-invocable: landing whole transcripts in your context is the user's call to make. That's about who starts a relay, not how many sessions one relay may carry.
