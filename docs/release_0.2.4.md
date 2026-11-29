# Kogwistar Obsidian Sink 0.2.4

## Release scope

- Update the CPython 3.12+ runtime dependency to released `kogwistar==0.8.1`.
- Update the PyPy 3.11 CI source profile to Kogwistar `v0.8.1`.
- Retain the Rust projection implementation merged in the prior Rust-port PR.
- No vault format or public sink behavior change is intended by this dependency update.

## Verification required before tagging

- Python tests pass on CPython 3.12-3.14 and PyPy 3.11.
- Rust formatting, Clippy, unit tests, and Python/Rust parity tests pass.
- Poetry lock and package build checks pass.
- CI verifies the package metadata and release artifacts for tag `v0.2.4`.

This release does not claim full Rust parity for every Python integration path.
