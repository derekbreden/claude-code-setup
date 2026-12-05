---
name: publish-lock-can-be-held
description: "hsm-publish's single-flight lock can be held indefinitely by one session's script, parking every other session's post-commit publish; how to see it; every commit publishes"
metadata:
  node_type: memory
  type: reference
  originSessionId: fa9b3a5e-5f50-4458-8df3-3c39f1dc07c7
  modified: 2026-11-12T00:19:11.036Z
---

`hsm-publish` (`tools/hsm/publication/src/publish.rs`) runs one publish at a time. The lock is `.cache/publish-now.lock`, and the file holds the holder's PID. A commit whose hook finds the lock held only touches `.cache/publish-now.again` and logs "publication is already running; the completed files are queued". It doesn't wait or fail. A lock whose PID is dead is taken over.

Any script can take that lock and keep it. On 2026-10-24 a Codex task's `tmp/above-core-implementation/publish_session.py` took it at 17:52 and then waited for its own "ready" file. Nothing from any session reached the site until it let go at 20:47.

If the site seems stale:
- `cat .cache/publish-now.lock`, then `ps -o lstart,command -p <pid>`.
- `ls -la .cache/publish-now.again` shows when the last publish was parked.
- `git log -1 -- hardware/cad-artifacts.json` shows when the pointer last moved.

Every commit publishes. `.githooks/post-commit` runs `hsm-land`, then starts `hsm-publish --root` in the background, and that publishes whatever completed outputs a print build has left in the checkout. So `hsm-print-build --no-publish` only defers: on 2026-11-11 three such builds' outputs went to the site when the next commits landed (34 members, then 6), each with a `cad-artifacts: cut here, and the pointer file moved` commit carrying the triggering commit's author time. `.cache/publish-now.log` shows each run: "N member(s) have completed bytes to publish", "nothing owed", or "a shared mesh object did not upload; manifests retain their current pointers" when an upload fails and nothing moves.

`/api/version` reports the code deploy only. The solids are adopted from the moved pointer without a deploy, so to check what the site serves, compare a hash of `https://homesodamachine.com/meshes/<path below hardware/>` with the pointer's sha256. `hardware/ledger/**` does trigger a deploy, because the /cost page reads it from the deployed clone.
