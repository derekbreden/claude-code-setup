---
name: probe-one-step-in-place
description: "Run one build step's normal path in the main checkout without touching shared files, to see whether it loads real CadQuery/OCP at run time; the enclosure step took 25 s and 105 MB (2026-11-03); a genrule work directory rebuilt at a revision times a step against another revision or worker binary (2026-11-04)"
metadata:
  node_type: memory
  type: reference
  originSessionId: e9318de2-f377-4fed-a54d-e109e9620db7
  modified: 2026-11-03T15:49:59.631Z
---

To check a step dynamically, import its Rust driver with the build's interpreter (`tools/cad-venv/bin/python -I`, with sys.path set by hand) and call its `main(directory=...)`. On 2026-11-03 the enclosure step did this through `_enclosure_rust_driver.main`.

- Outputs must sit under the checkout, because `_rust_part._relative()` raises for any path outside ROOT. `.cache/` is gitignored. The enclosure step wrote 202 MB there in 42 files; delete them afterwards.
- Set `sys.argv[0] = '-'` before anything starts. Otherwise `_rust_part._entry()` names a build-time reading after your script, and at exit `_file_elapsed` files it into `hardware/ledger/.build-time.samples.json`.
- A `sys.addaudithook` on `open` (write modes), `os.rename` and `os.remove` can refuse writes into the tree outside `.cache/`. The `__pycache__` writes it refuses are harmless. The Rust work goes to the `hsm` engine daemon over its socket, so the hook never sees the engine's writes and RUSAGE_CHILDREN doesn't count its memory.
- A run with no CAD load ends with `type(sys.modules['cadquery']).__name__ == '_Deferred'` and no `OCP.*` in sys.modules. `_enclosure_datums.install()` calls `_rust_part.start()` and registers numeric stand-ins, then `enclosure.py` is imported as a library. `_materials.py` keeps a top-level `import cadquery`, which gets the stand-in.
- On 49148228f the run finished ok in 25 s from cold bytecode. CadQuery stayed deferred, no OCP module loaded, and Python peaked at 105 MB.

To time a step at another revision, or on another build of a Rust worker, rebuild its genrule's work directory instead. On 2026-11-04 `.cache/runs/compile-cost-202611041525/` held the scripts that did this: `step_cpu.py`, `swap_run.py`, `swap_cpu.py` and `swap_same.py`.

- **The work directory:** the genrule's `srcs` in `BUILD.bazel`, read at that revision through `git show`.
  - A `:out/<pkg>/<path>` label holds `<path>`.
  - Generated inputs such as `facts.json` aren't committed, so they come from the working tree.
  - Symlink `.cache` and the two `node_modules` directories into it.
  - Set `HSM_REPO_ROOT=<work>`, `HSM_INPUT_DIGEST=probe` and `HSM_WORKSPACE=<repo>`.
  - Run the genrule's `cmd` scripts from the work directory with `tools/cad-venv/bin/python`.
- **Another worker binary:** setting `_rust_data._WORKERS[(crate, crate)] = _rust_data._Worker(crate, crate, program=<binary>)` before `runpy` sends that crate's requests to the given binary.
- **CPU accounting:** `_rust_data` workers are waited children, so RUSAGE_CHILDREN counts their CPU. That differs from the `hsm` engine daemon above.
- **One worker's own CPU:** don't wrap the worker in `/usr/bin/time`. `_rust_data` aborts some workers with SIGTERM (guides at the end of install-guide-build), which kills the wrapper and orphans the worker, so its CPU drops out of RUSAGE_CHILDREN too. Read `proc_pid_rusage` on the worker's pid just before `_Worker.close`/`abort` instead; its times are mach ticks, 125/3 ns each here. The harness that did this, with its results, is in the Performance session's notes folder under `optlevel-tools/` (2026-11-05).
- **Recompiles inside a run:** each process's first request to a Rust program runs `cargo build --release --locked --quiet` against the shared target. A run that follows another session's crate edit therefore spends most of its CPU recompiling. For `enclosure-data` that was 240 to 390 CPU s at release and 77 at opt-level 0.

Related: [[profiling-a-generator]], [[cad-venv-runs-hide-from-pgrep]].

Index line before its 2026-11-13 trim: run a step's normal path into .cache/ with argv[0] blanked and an audit hook refusing tree writes; comparing revisions or worker binaries (2026-11-05)
