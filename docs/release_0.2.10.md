# Kogwistar Obsidian Sink 0.2.10

Release tag: `v0.2.10`

## Release scope

- Update the CPython 3.12+ runtime dependency to released `kogwistar==0.8.15`,
  the core release fixing lane message claims-only visibility under durable
  namespaces (core PR #111): `LaneMessagingService._row_visible` now wraps its
  `read.get_nodes` in `scoped_namespace`, mirroring `find_messages`, so
  claims-only readers honor the durable `storage_ns` claim on both the meta
  and node sides of the visibility check instead of silently dropping rows.
  No data model, schema, wire format, or public API changes in core.
- Update the PyPy 3.11 CI source profile to Kogwistar `v0.8.15`.
- Retain the Rust projection implementation and existing vault behavior; no
  vault format or public sink API change is intended by this dependency update.
- Keep the release metadata contract test aligned with the package version,
  Core dependency, lock file, PyPy source checkout, and release note.

`kogwistar-obsidian-sink==0.2.10` resolves the same published Core release as
the parser and LLM-Wiki packages that adopt `kogwistar 0.8.15`, avoiding
conflicting exact Core pins in downstream dependency resolution.

## Verification

- The release metadata contract test passes against the updated metadata with
  the `0.8.15` lock entry.
- Poetry lock re-resolves only the `kogwistar` entry to `0.8.15`.
- The release workflow confirms `0.2.10` is not already published and matches
  tag `v0.2.10`.
