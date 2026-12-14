# Kogwistar Obsidian Sink 0.2.6

Release tag: `v0.2.6`

## Release scope

- Update the CPython 3.12+ runtime dependency to released `kogwistar==0.8.5`.
- Update the PyPy 3.11 CI source profile to Kogwistar `v0.8.5`.
- Retain the Rust projection implementation and existing vault behavior; no
  vault format or public sink API change is intended by this dependency update.
- Add a release metadata contract test covering the package version, Core
  dependency, lock file, PyPy source checkout, and release note.

`kogwistar-obsidian-sink==0.2.6` resolves the same published Core release as
the current parser and LLM-Wiki packages, avoiding conflicting exact Core
pins in downstream dependency resolution.

## Verification required before tagging

- Python tests pass on CPython 3.12-3.14 and PyPy 3.11.
- Rust formatting, Clippy, unit tests, and Python/Rust parity tests pass.
- Poetry lock and package build checks pass.
- The release workflow confirms `0.2.6` is not already published and matches
  tag `v0.2.6`.

This release does not claim full Rust parity for every Python integration path.
