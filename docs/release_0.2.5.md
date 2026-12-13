# Kogwistar Obsidian Sink 0.2.5

Release tag: `v0.2.5`

## Release scope

- Update the CPython 3.12+ runtime dependency to released `kogwistar==0.8.4`.
- Update the PyPy 3.11 CI source profile to Kogwistar `v0.8.4`.
- Retain the Rust projection implementation and existing vault behavior; no
  vault format or public sink API change is intended by this dependency update.
- Add a release metadata contract test covering the package version, Core
  dependency, lock file, PyPy source checkout, and release note.

`kogwistar-obsidian-sink==0.2.5` resolves the same published Core release as
the current LLM-Wiki and KG Doc Parser packages. Sink 0.2.4 pins Core 0.8.1
and therefore cannot share an environment with those downstream releases.

## Verification required before tagging

- Python tests pass on CPython 3.12-3.14 and PyPy 3.11.
- Rust formatting, Clippy, unit tests, and Python/Rust parity tests pass.
- Poetry lock and package build checks pass.
- The release workflow confirms `0.2.5` is not already published and matches
  tag `v0.2.5`.

This release does not claim full Rust parity for every Python integration path.
