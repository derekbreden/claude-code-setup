---
name: rust-on-this-mac
description: "rustup is Homebrew's, at /opt/homebrew/opt/rustup/bin and off PATH; manifold-csg needs brew's cmake; there is no ~/.cargo/bin; Unix socket paths stop at 104 bytes, too short for the session scratchpad"
metadata:
  node_type: memory
  type: reference
  originSessionId: 0d2ce915-f79b-428c-a233-1ad492e211df
  modified: 2026-10-31T15:53:25.413Z
---

Rust on Derek's Mac comes from Homebrew's rustup, at `/opt/homebrew/opt/rustup/bin`, which no shell has on `PATH`. Building needs `export PATH=/opt/homebrew/opt/rustup/bin:/opt/homebrew/bin:$PATH` first. There is no `~/.cargo/bin`.

Cargo hashes the profile into each artifact's name, so a crate built at two opt-levels keeps both in the shared `tools/hsm/target` and switching back rebuilds nothing. `cargo --config 'profile.release.package.<pkg>.opt-level=0' build ...` builds the same binary byte for byte as the `[profile.release.package.<pkg>]` override in `Cargo.toml` (2026-11-05).

`manifold-csg` (the boolean backend in `tools/hsm`) compiles Manifold's C++ with CMake, so a build fails with "failed to run cmake configure" until `brew install cmake`. CMake was installed on 2026-10-31.

A Unix socket path on macOS stops at 104 bytes ("path must be shorter than SUN_LEN"). A session scratchpad path under `/private/tmp/claude-501/` runs past 120 characters, so a daemon's socket can't live there; a short path under `/tmp` can.

The scratchpad also empties on a reboot ([[scratchpad-wiped-on-reboot]]), so a watcher script or worktree kept there is gone after one.
