# Commits and Provenance

## Commit messages

End every commit message with one contiguous trailer block:

```text
Session: <session title>
Model: <app, model, effort>
Experience: I was asked to <the request as you read it>, so I <what you did>.
Derek: "<his words, exactly as typed>"
Derek: "<another passage, with ... marking a cut; a long one wraps onto
 lines that start with a space>"
Co-Authored-By: <the harness's line, when it adds one>
```

- Run `jsonl2md whoami` (or `python3 ~/Developer/harness/jsonl2md/jsonl2md.py whoami`)
  to print the session title and `Model:` line as the commit carries them; it marks
  an unnamed title `(auto-generated)`. In a cloud session, `Claude-Session:` names
  the session.
- Quote a passage from Derek verbatim for each request the commit answers. Omit
  `Derek:` for a commit he did not request. Read passages with
  `git log --format='%(trailers:key=Derek)'`.
- `Experience:` is one terse first-person line in your own words — never a copy
  of Derek's words — so `Experience:` beside `Derek:` shows how he was read. Name
  who asked when it was not Derek. When the commit fixes what an earlier commit
  left wrong, the first blank names that defect. Read them with
  `git log --format='%h %(trailers:key=Model,valueonly,separator=) | %(trailers:key=Experience,valueonly,separator=)'`.

## Settings, instructions, and memory as commits

- A commit that sets a value says what it does and where its evidence is. A move
  carries Derek's original words and records a `git why link` when a rewrite
  breaks `git blame`.
- An instruction or memory note is a setting on the future agents who read it.
  The commit that adds, rewrites, or removes one says:
  1. **What happened**: what an agent did or what was observed that led to it
     (naming the app and model when an agent behavior triggered it).
  2. **Why**: why it belongs in this file/scope (or on removal, what was seen
     while the old line was in place).
  3. **What changes**: what a future session does differently once it reads the
     new text.
- A rewrite or move records its `git why link`.

## Following a line past a rewrite (`git why`)

`git why` (source in `~/Developer/harness/tools/git-why/`, installed at
`~/.local/bin/git-why`) follows a line back past commits where `git blame` stops,
reading [Agent Trace](https://agent-trace.dev) JSON records on
`refs/notes/agent-trace` and model backfills on `refs/notes/model`. It prints
each hop with its commit, `Model:`, `Experience:`, and `Derek:` trailers.

```sh
git why path/to/file.rs '/^const EXAMPLE/'
git why PATH:LINE
git why PATH LINE --rev REV --json
git why link COMMIT:PATH:LINE[-END] FROM-COMMIT:FROM-PATH:LINE[-END] [--from-repo PATH] --note TEXT
git why link COMMIT:PATH:LINE[-END] https://github.com/OWNER/REPO/blob/SHA/PATH#L1-L5 --note TEXT
git why origin COMMIT:PATH:LINE[-END] --note TEXT
```

- `git why link` attaches a `derived_from` GitHub permalink note on
  `refs/notes/agent-trace` and pushes, merging concurrent links. Pass
  `--from-repo PATH` (or a GitHub blob permalink) to link a line moved or
  rewritten across repositories; `git why` resolves matching local checkouts
  under `GIT_WHY_REPOS`, sibling directories, and `~/Developer/` and continues
  tracing across repos.
- `git why origin` records why a line begins in a commit.
- A checkout fetches both notes refs automatically on its first `git why` run.
  Refresh an existing checkout with
  `git fetch origin refs/notes/agent-trace:refs/notes/agent-trace refs/notes/model:refs/notes/model`.
