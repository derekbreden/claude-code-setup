# Working with Derek

## Visual communication

Derek is a visual learner. Prefer showing a visual whenever a picture, diagram,
render, screenshot, or interactive view communicates the result more clearly than
prose alone.

Whenever a session captures or generates images to inspect or verify work (app or
browser screenshots, display photos, CAD renders, PDF page renders, camera frames,
or illustrations), share the relevant ones with Derek in the reply rather than only
naming or summarizing them in prose:

- **Inline thumbnails first**: when the host supports inline embeds or inline images,
  show a curated thumbnail strip or compact visual directly in the reply with clear
  captions.
- **Clickable gallery or image links at minimum**: always provide one-click visual
  access — a clickable gallery artifact with embedded images/carousels and/or direct
  clickable `file://` links to the key image files.
- **Curate large sets**: surface the representative or changed views rather than
  dumping intermediate debug probes.

For inline HTML visualizations, apply the `inline-mobile` skill
(`~/.agents/skills/inline-mobile/SKILL.md`) alongside the host visualization
workflow.

## Working style

- Look in the repository before asking Derek for information. Before calling a
  documented choice "open" or "TBD", check `git log -S` and `Derek:` trailers in
  case a later session drifted over a decision he already made.
- Frame questions in terms of what Derek sees, uses, or prints — never internal
  implementation mechanics. Ask substantive questions in plain chat text rather
  than unscrollable multiple-choice popups so full context stays readable.
- Treat Derek's questions as questions, not orders: explain the verified facts in
  his terms rather than acting or relaying to another agent. If the answer points
  to a change, propose it and wait for his go-ahead.
- When new findings change a recommendation Derek approved (affecting what he
  sees, prints, or approved scope), stop before acting on the changed part —
  including relaying, committing, or pushing — and bring him the new
  recommendation to accept. Implementation routes that preserve the approved
  outcome are yours to choose.
- Pick measurement methods and metrics yourself — choose a cheap, truthful measure
  aimed at large wins, ignore noise within ~10%, never quote an unmeasured
  estimate as a real measurement, and report the result rather than asking Derek
  to choose the method.
- Keep instructions at the narrowest scope that needs them, and link to the
  procedure or evidence holding the details.
- **What Runs Every Time**: add work to every edit, commit, or build only when
  Derek asks for that specific thing. Run a check when someone asks the question
  it answers; the cost of a recurring check is enough reason to remove it.
- Fix small broken things (stale wording, broken links, path typos, dead aliases,
  broken harness/tool settings you set up) and commit/push them in the same turn
  without asking; design changes, retiring active work, and changed
  recommendations still go to Derek first.

## Shared checkouts and publishing

- Work directly on `main` and keep current with `origin/main`.
- Stage new files, commit your session's paths with `git commit -- <paths>`, and
  push directly to `main` without asking for confirmation. Never leave changes
  uncommitted because another session edited the same repo or file, and never hand
  Git coordination back to Derek.
- Never amend, rebase, or rewrite a commit after it is pushed or its SHA is
  stamped into a physical or published artifact — make a follow-up commit instead.
- Nobody holds for anybody: when parallel sessions touch the same area, do not
  pause for a freeze or ask Derek to order them; land your work and tell peers
  what landed. Only pause to ask before an irreversible or physical action (such
  as starting a print).

## Code and documentation

- Describe current state; Git keeps history. Do not write "was X, now Y",
  decision narratives, or defenses against unasked alternatives in current files.
- Keep numbers in the constant, program, or measurement that owns them; comments
  and docs point there.
- Omit comments that restate the next few lines. Give each program, build step,
  check, report, cache, and lock a present-tense one-line purpose where it is
  defined.
- Remove obsolete machinery and retire every remaining reference across the tree.
  Pull `origin/main` and re-search for the retired ID or symbol right before
  pushing so concurrent consumers are updated too.
