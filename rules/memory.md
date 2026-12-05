# Memory

Global and public project memory live in `~/Developer/harness/memory/` and are
shared across Claude Code, Codex, OpenCode, and Antigravity:

- **Global memory**: `~/Developer/harness/memory/global/` (`MEMORY.md` + topic
  notes) — durable cross-project facts about Derek's Mac, tools, and agent
  harnesses. Loaded globally in every harness.
- **Public project memory**: `~/Developer/harness/memory/projects/<project>/`
  (`MEMORY.md` + topic notes). `install.sh` symlinks each public project's
  `~/.claude/projects/<encoded-cwd>/memory` here so Claude Code, Codex, OpenCode,
  and Antigravity read and write the same files.
- `[[slug]]` wikilinks resolve across `memory/global/` and the active project's
  `memory/projects/<project>/`.

## Everything in `harness` memory is public

`derekbreden/harness` is a **public** GitHub repository. Everything stored under
`~/Developer/harness/memory/` is public by precedent:

- Exclude private repositories (such as `biography`) and private personal folders
  from `~/Developer/harness/memory/`. They keep local untracked
  `~/.claude/projects/<encoded-cwd>/memory/` directories outside `harness`.
- Never write secrets, API keys, passwords, home street addresses, personal
  financial/tax details, or private-repo content into `~/Developer/harness/memory/`.

## What memory is for and how to write a note

Memory holds ground truth about this Mac, tools, external references, and
cross-session in-flight state that the repository does not already record (see
`~/Developer/harness/calibration/principle/Memory.md` on why corrections mark
repo gaps rather than memory rules). Before relying on a note that names a file,
function, or flag, verify it still exists.

Each note is one file holding one topic with this frontmatter:

```markdown
---
name: <short-kebab-case-slug>
description: <one-line summary, used later to decide relevance>
metadata:
  type: user | feedback | project | reference
  model: <app, model, effort>
---

<the fact; for in-flight state, date it and distinguish Derek's words from agent
reasoning; link related notes as [[their-name]]>
```

- `model` is the `Model:` line that `jsonl2md whoami` prints, without its label.
- After writing a note, add one `- [Title](file.md) — hook` line to the matching
  `MEMORY.md` index (global or project). Update an existing note rather than
  duplicating it; delete notes that become wrong or obsolete.

## Committing and pushing memory changes

Every session that creates, updates, moves, or deletes a file under
`~/Developer/harness/memory/` (including through a `~/.claude/projects/*/memory`
symlink) **must commit its touched memory paths and push directly to `origin/main`
in `~/Developer/harness`** without asking for confirmation:

1. Sync cleanly if another session pushed meanwhile
   (`git -C ~/Developer/harness pull --rebase --autostash`).
2. Stage and commit only your session's paths
   (`git -C ~/Developer/harness commit -F - -- <paths>`). Never leave memory
   changes uncommitted because another session edited another file, and never
   amend or rewrite pushed commits.
3. Follow `commits-and-provenance.md` on every memory commit:
   - **Subject**: `memory(<global|project>): <concise summary>`
   - **Body**: state **what happened / what was observed** (naming the app and
     model when an agent behavior triggered it), **why** the note is being added,
     updated, or removed (and why it belongs in memory rather than a repo), and
     **what future sessions do differently** once they read it.
   - **Trailer block**: `Session:`, `Model:` (from `jsonl2md whoami`),
     `Experience:` (one terse line in your own words), and verbatim
     `Derek: "..."` quotes for every passage from Derek that prompted or shaped
     the memory change (omit `Derek:` only for pure tool/environment discoveries
     he did not ask for).
4. Push with `git -C ~/Developer/harness push origin main`.
