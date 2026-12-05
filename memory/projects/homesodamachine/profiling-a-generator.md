---
name: profiling-a-generator
description: "Seeing where a CAD generator's CPU goes — macOS `sample` on its pid shows OCCT's native frames, cProfile doesn't; a cloned worktree lacks the gitignored solids; C++ exceptions across OCP cost ~9 ms each"
metadata:
  node_type: memory
  type: reference
  originSessionId: 1277dd6e-0c4f-492d-876f-0438dd36ecc1
  modified: 2026-10-31T06:13:53.177Z
---

`/usr/bin/sample <pid> <secs> 1 -mayDie -file out.txt` on a running generator records every thread, OCCT's native frames included. Its "Sort by top of stack" section, totalled by library (libTK* are OCCT's toolkits), shows where the CPU went. cProfile reports OCP builtins such as `AddOptimal_s` but lost the generator's own call structure on manifold_layout.py (2026-10-30).

The capture ranks OCCT's hot functions but cannot say which API call they belong to: OCCT's frames don't chain, so a leaf such as `math_PSO::performPSOWithGivenParticles` sits directly under OCP's unsymbolicated `???` frame with no `AddOptimal` or `BRepAlgoAPI_Cut` above it. An analyzer that buckets by API name in the call graph undercounts silently (one put booleans at 0.4% of enclosure.py, 2026-10-30). Bucket leaf functions instead.

A `tools/worktree.py --detach` worktree holds only tracked files. A generator that imports another part's STEP fails there with "STEP File could not be loaded" until the gitignored solids are cloned in: `git ls-files -o -i --exclude-standard -- 'hardware/*.step' 'hardware/*.stl' 'hardware/*.json' 'hardware/*.mesh'`, each copied with `cp -c` (2,279 files, instant on APFS). `HSM_NO_REALIZED_CACHE=1` makes the run draw instead of reading back.

Such a run still takes the global CAD lock (`_run_lock`), so it can sit behind another session's build, and the first seconds of a sample can be idle.

Every C++ exception that crosses OCP costs about 9 ms of CPU in a CadQuery process here. dyld walks each loaded image's load commands (`findImageMappedAt`) on every unwind step, and pybind11 rethrows the exception once per registered translator. A Python `for` loop over an OCP collection ends by throwing one (pybind11's stop_iteration), so CadQuery's `Faces()`, `Wires()` and `Edges()` cost 5–9 ms each, while an index loop `m(i) for i in range(1, m.Extent() + 1)` over the same map costs 7 µs (2026-10-31). In a capture they show as `std::rethrow_exception` under OCP's `???` frames below `slot_tp_iternext`. They took 37% of the main thread in a warm mesh-mode reservoir.py run, and 4.9% of enclosure.py and 6.9% of manifold_layout.py on OCCT. Since e8c20d2ce, `_cadq_export.py` gives every OCP collection with a `Size()` an `__iter__` that stops there, but only when OCP is loaded before it. Seeing these frames now means the process imported `_cadq_export` first or never imported it, or the loop runs over an iterator with no `Size()`.

Instructions retired are the counter load barely moves; wall and CPU swing with load and swap. Through ctypes, `libc.proc_pid_rusage(os.getpid(), 4, buf)` (RUSAGE_INFO_V4: a 16-byte uuid, then uint64s, instructions at index 29 and cycles at 30) gives the process's count at any point, and `libc.thread_selfcounts(1, buf, 16)` the calling thread's instructions and cycles, so a run can be split into phases. In a fresh process, `import cadquery` costs 11–12 G instructions every time, about 70% of it OCP's own extension load. Its wall swung 2.5–20 s, and interpreter shutdown 0.4–9.5 s, with 11 GB of swap in use (2026-10-31).

The main thread's split is the run's wall-time split. Manifold's TBB workers sit in `semaphore_wait_trap` or `__workq_kernreturn` when idle, so count those leaves as idle, not as kernel time.

Index line before its 2026-11-13 trim: macOS `sample` on the pid shows OCCT frames (bucket leaf functions); each C++ exception across OCP costs ~9 ms; proc_pid_rusage counts instructions per phase
