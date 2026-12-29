## Why

The repository's first version `0.1.0-alpha.1` was tagged locally before the GitHub peer and its
publication policy existed. ETHOS refuses to publish that prior tag
(`publication_ref_unavailable`, `commit_range_trusted_baseline_required`) and refuses to
re-release the same version (`release_tag_already_exists`). The public GitHub repository therefore
has no release tag. A new version published through the ETHOS release path gives the repository
its first published tag.

## What Changes

- Move `VERSION` and `pyproject.toml` version from `0.1.0-alpha.1` to `0.1.0-alpha.2`, and refresh
  `uv.lock` with the new project version.
- Move the `Unreleased` entries in `CHANGELOG.md` into `## [0.1.0-alpha.2] - 2026-12-29`.

**BREAKING**: none.

Out of scope: rule text, toolchain pins, CI.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`VERSION`, `pyproject.toml`, `uv.lock`, `CHANGELOG.md`, and the signed `v0.1.0-alpha.2` tag.
