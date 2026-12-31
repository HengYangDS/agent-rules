## Why

The owner's supply policy (C-48) moves every governed repository's pinned third-party supply
to its latest stable release. mise `v2026.12.22` was released on 2026-12-30 and is now the
latest stable mise; `.github/workflows/ci.yml` pins `jdx/mise-action`'s mise CLI at
`2026.12.21`. The workflow also has no note that this version is a separate upgrade point
from the locked `mise.lock` toolchain.

## What Changes

- Set the workflow's mise CLI version to `2026.12.22` and add a one-line comment saying that
  it is the CI's mise CLI and moves with the host toolchain, separate from `mise.lock`.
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
