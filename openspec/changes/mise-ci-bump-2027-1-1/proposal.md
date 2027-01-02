## Why

The owner's supply policy (C-48) keeps every governed repository's pinned third-party supply
at its latest stable release. mise `v2027.1.1` was released on 2027-01-02 and is now the
latest stable mise; `.github/workflows/ci.yml` pins `jdx/mise-action`'s mise CLI at
`2027.1.0` (bumped there by Change `mise-ci-bump-2027-1` on 2027-01-02).

## What Changes

- Set the workflow's mise CLI version to `2027.1.1` in `.github/workflows/ci.yml`.
- Record the bump under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script, lockfile, profile section or toolchain pin changes.

Out of scope: the host mise installation (owned by the toolchain-management session) and the
locked ETHOS/python/uv versions in `mise.lock`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.github/workflows/ci.yml`, `CHANGELOG.md`.
