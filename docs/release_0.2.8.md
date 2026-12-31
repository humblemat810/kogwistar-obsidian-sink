# Kogwistar Obsidian Sink 0.2.8

Release tag: `v0.2.8`

## Release scope

- Update the CPython 3.12+ runtime dependency to released `kogwistar==0.8.12`
  (the namespace-isolation core release). The previous sink release pinned
  `kogwistar==0.8.6`, which conflicts with the `kogwistar>=0.8.12` floor that
  LLM-Wiki 0.7.26+ declares, making the published dependency set
  unresolvable together.
- Update the PyPy 3.11 CI source profile to Kogwistar `v0.8.12`.
- Retain the Rust projection implementation and existing vault behavior; no
  vault format or public sink API change is intended by this dependency update.
- Keep the release metadata contract test aligned with the package version,
  Core dependency, lock file, PyPy source checkout, and release note.

`kogwistar-obsidian-sink==0.2.8` resolves the same published Core release as
the current parser (`0.2.32`) and LLM-Wiki (`0.7.27`) packages, avoiding
conflicting exact Core pins in downstream dependency resolution.

## Verification

- The release metadata contract test passes against the updated metadata with
  the `0.8.12` lock entry.
- Poetry lock re-resolves only the `kogwistar` entry to `0.8.12`.
- The release workflow confirms `0.2.8` is not already published and matches
  tag `v0.2.8`.
