---
name: what-an-edit-reruns
description: "hsm-build-plan affected --path lists the producers a source edit reruns (scene.rs: nearly all; the publication crate: none); which hsm-publish the commit hook and the print build run, and how a rebuilt tool is installed"
metadata:
  node_type: memory
  type: reference
  originSessionId: 61afa808-2681-4833-b3f7-a025bf5baa02
  modified: 2026-11-12T04:17:38.621Z
---

`tools/hsm/target/release/hsm-build-plan --root . affected --path <file>` lists the producers the next print build reruns for an edit to that file. It reads `tools/hsm/build-plan/graph.json`, where each producer has `program.sources` (its compile closure) and `reads`. Counted on 2026-11-11: `tools/hsm/geometry/src/scene.rs` reruns 59 of 61 producers, `tools/hsm/geometry/src/lib.rs` 30, and anything under `tools/hsm/publication/` none.

When it answers "1 changed paths cannot be scoped; the selected build widens" and lists `//:everything`, no producer reads that file. That is not the same as nothing compiling it: `pump_tray.rs` and `valve_tray.rs` got that answer while `tools/hsm/enclosure-components/Cargo.toml` built each as a `[[bin]]` by `path =`. I told Derek nothing compiled them and had to correct it (2026-11-11). `git grep -n -F '<file name>' -- '*.toml'` settles it. A crate's `Cargo.toml` is in the closure of every producer built from that crate, so removing a `[[bin]]` reruns the crate's other producers; four small ones took two seconds and matched the published files.

A third cause of the widened answer (2026-11-21): the file is compiled into a producer through `#[path = ...] mod`, and the graph was never traced after that line went in. `hardware/printed-parts/cold-core/nameplate_clearance.rs` was in the lid's and the shell's programs and in neither one's `program.sources`. `tools/run -- hsm-build-plan trace-inputs <producer.rs> ...` reran both producers in six seconds and rewrote their entries in `graph.json` with everything they compile and read; `affected` then named the two producers and what shows them. Commit `graph.json` with the edit, or the commit's publish selects everything.

The post-commit hook and `hsm-print-build` both run `tools/hsm/target/release/hsm-publish` when it exists, and fall back to the `~/.local/bin/hsm-publish` launcher. `hsm-print-build` looks beside its own executable first, but each installed tool sits alone in `~/.local/lib/hsm/tools/<sha256>/`. So a publisher change is live once `tools/run -- cargo build --release --locked -j 2 --manifest-path tools/hsm/Cargo.toml -p hsm-publication --bins` finishes. `~/.local/bin/hsm-run --install-tools "$PWD" tools/hsm/target/release/<name>` installs a built tool and repoints its launcher; the earlier artifact stays in its own folder.

Related: [[byte-identity-comparisons]], [[publish-lock-can-be-held]].

Index line before its 2026-11-13 trim: `hsm-build-plan affected --path` lists the producers an edit reruns; which hsm-publish the hook runs; `hsm-run --install-tools` repoints a launcher (2026-11-11)
