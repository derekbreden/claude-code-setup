# git-why

Follows a line's history past commits where `git blame` stops (rewrites, language
ports, extracted rules) using [Agent Trace](https://agent-trace.dev) JSON records
stored in `refs/notes/agent-trace`, and annotates each hop with the app, model
(`Model:` trailer or `refs/notes/model` note), `Experience:`, and `Derek:` quotes.

## Usage

```sh
git why path/to/file.rs '/^const EXAMPLE/'
git why PATH:LINE
git why PATH LINE --rev REV --json
git why link COMMIT:PATH:LINE[-END] FROM-COMMIT:FROM-PATH:LINE[-END] --note TEXT
git why origin COMMIT:PATH:LINE[-END] --note TEXT
```

## Build and install

`~/Developer/harness/install.sh` builds and installs `git-why` to
`~/.local/bin/git-why`. To build directly:

```sh
cargo build --release --manifest-path ~/Developer/harness/tools/git-why/Cargo.toml
cp ~/Developer/harness/tools/git-why/target/release/git-why ~/.local/bin/git-why
```
