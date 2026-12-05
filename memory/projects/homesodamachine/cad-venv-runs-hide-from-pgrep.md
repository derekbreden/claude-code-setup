---
name: cad-venv-runs-hide-from-pgrep
description: "A script run with tools/cad-venv/bin/python shows in ps as Homebrew's Python.app, so pgrep -f 'cad-venv/bin/python' misses it; the CAD lock's holder is in $TMPDIR/hsm-cad-lock/build.json"
metadata:
  node_type: memory
  type: reference
  originSessionId: b16c9196-7afa-47fa-b5bd-92baa93365c0
  modified: 2026-11-01T05:45:45.705Z
---

`tools/cad-venv/bin/python` re-execs Homebrew's framework binary, so a running CAD script shows in
`ps` as `/opt/homebrew/Cellar/python@3.13/.../Python.app/Contents/MacOS/Python <script>`, with
no venv path in its command line. The swarm's shared heavy-job pattern,
`pgrep -lf 'rustc|cargo (build|run|test)|bazel(isk)? (build|test|run)|cad-venv/bin/python'`,
matches only what still carries the venv path in its arguments: a `/usr/bin/time` wrapper, or a
shell that waits on one. On 2026-10-31 it showed none of the ASSE chat's three runs, one of
them holding the CAD lock for about 40 minutes.

The CAD lock is `$TMPDIR/hsm-cad-lock/build.json` (`$TMPDIR` is
`/var/folders/qc/hn57tpxs7tg5842pdqg075vc0000gn/T/`, as `getconf DARWIN_USER_TEMP_DIR` prints):
`{pid, source, script, root, started}`, live while `kill -0 <pid>` succeeds, absent when free.
`_cadq_export` takes it at import when `sys.argv[0]` ends in `.py`; meshcad never imports
`_cadq_export`, so a probe script on meshcad alone doesn't take it.

macOS `pgrep` also leaves out the calling shell's own ancestors, and a wait loop whose command
line contains the pattern matches itself.

Index line before its 2026-11-13 trim: the venv's python re-execs as Python.app, so pgrep misses running CAD scripts; the lock's holder is in $TMPDIR/hsm-cad-lock/build.json (2026-10-31)
