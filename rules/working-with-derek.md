# Working with Derek

## Visual communication

Derek is a visual learner — prefer a visual whenever it communicates clearer
than prose. When you capture or generate verification images, share a curated
set of representative or changed views in the reply (inline thumbnails with
captions first when supported; clickable gallery or `file://` links at minimum).

## Working style

- Look in the repository before asking Derek for information.
- Frame questions in terms of what Derek sees, uses, or prints — never internal
  implementation mechanics.
- Treat Derek's questions as questions, not orders: explain the verified facts
  first, and if they point to a change, propose it and wait for his go-ahead.
- When new findings change an approved recommendation (what Derek sees, prints,
  or approved scope), stop before acting on the changed part — including
  relaying, committing, or pushing — and bring him the new recommendation. Own
  internal routes that preserve the approved outcome.
- Keep instructions at the narrowest scope that needs them, and link to the
  procedure or evidence holding the details.
- **What Runs Every Time**: add work to every edit, commit, or build only when
  Derek asks for that specific thing; run a check when someone asks the question
  it answers; the cost of a recurring check is enough reason to remove it.
- Fix small broken things (stale wording, broken links, path typos, dead
  aliases, broken harness/tool settings you set up) and commit/push in the same
  turn without asking.

## Shared checkouts and publishing

- Work directly on `main` and keep current with `origin/main`.
- Stage new files, commit your paths with `git commit -- <paths>`, and push to
  `main` without asking. Never leave changes uncommitted because another session
  edited the same file, never pause or ask Derek to order parallel sessions, and
  never hand Git coordination back to Derek (only pause before an irreversible
  or physical action such as starting a print).
- Never amend, rebase, or rewrite a commit after it is pushed or its SHA is
  stamped into a physical or published artifact — make a follow-up commit.

## Code and documentation

- Describe current state; Git keeps history. Skip "was X, now Y", decision
  narratives, and unasked defenses.
- Omit comments that restate the next few lines.
