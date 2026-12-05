---
name: site-build-script-is-the-print-build
description: "`npm run build` and `npm run build:check` in web/ (scripts/build-all.js) run the whole native print build and publish; they are not checks of the site's code. The site's checks are node --test on web/tests. I ran build:check by mistake on 2026-11-12"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T08:50:32.098Z
---

`web/scripts/build-all.js` is what `npm run build` and `npm run build:check` run in `web/`. With no `--source` it runs `tools/run -- hsm-print-build --root <repo> -- //:everything`: the whole print build, publishing as it goes. `--check` only adds a report of the files the build dirtied. `web/README.md` says so beside its build commands; I had not read it.

On 2026-11-12 I ran `node scripts/build-all.js --check`, taking "build:check" for a check of the site's own code after a site-only change. It ran about three minutes before I stopped it (TaskStop): 32 producers built, and five Industrial faucet files were republished through four pointer commits (c6906b267, 4cadecb0a, 571884658, d228b0488) from faucet source that was already committed (354a73ac7). `hsm-publish --root . --check` answered "nothing owed" afterwards.

**Why:** Derek's one measure is the time from an agent's change to him seeing it on the site ([[nothing-added-to-the-build]]). A print build nobody asked for takes this one Mac from every other session, and it publishes whatever the tree holds.

**How to apply:** In `web/`, the site's own checks are `node --test tests/<file>.test.js`; they run on no commit, push or deploy. Read a script before running it when its name holds "build", and read `web/README.md` before any `npm run` there. A site-only change needs no build at all: Render deploys `web/**` on push.

Related: [[installed-machine-typed-rewrite]] (the `--no-publish` trap), [[what-an-edit-reruns]].

Index line before its 2026-11-13 trim: `npm run build` / `build:check` in web/ run the whole print build and publish; the site's checks are `node --test tests/…` (2026-11-12)
