# Kogwistar Obsidian Sink 0.2.9

Release tag: `v0.2.9`

## Release scope

- Update the CPython 3.12+ runtime dependency to released `kogwistar==0.8.14`,
  the core release completing the Chroma where-grammar fix chain: 0.8.13
  (core PR #109) normalized `$and` wrappers around multi-key caller filters at
  the Chroma backend boundary — chromadb 1.5.9 rejects those shapes and every
  Python-backend Chroma read failed; 0.8.14 (core PR #110, ADR-022) promotes
  the fix into a formal `WhereFilterBackend` protocol with a portable
  single-key where-DSL grammar and per-backend `normalize_scoped_where` hooks
  (no Rust change needed; the Rust stores already emit the mandated grammar).
  The previous sink release pinned `kogwistar==0.8.12`, which conflicts with
  the `kogwistar>=0.8.14` floor that LLM-Wiki 0.7.28+ declares, making the
  published dependency set unresolvable together.
- Update the PyPy 3.11 CI source profile to Kogwistar `v0.8.14`.
- Retain the Rust projection implementation and existing vault behavior; no
  vault format or public sink API change is intended by this dependency update.
- Keep the release metadata contract test aligned with the package version,
  Core dependency, lock file, PyPy source checkout, and release note.

`kogwistar-obsidian-sink==0.2.9` resolves the same published Core release as
the current parser (`0.2.33`) and LLM-Wiki (`0.7.28`) packages, avoiding
conflicting exact Core pins in downstream dependency resolution.

## Verification

- The release metadata contract test passes against the updated metadata with
  the `0.8.14` lock entry.
- Poetry lock re-resolves only the `kogwistar` entry to `0.8.14`.
- The release workflow confirms `0.2.9` is not already published and matches
  tag `v0.2.9`.
