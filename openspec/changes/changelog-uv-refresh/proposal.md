## Why

Change `supply-upgrade` refreshed `uv.lock` to the latest admitted releases (coverage 7.18.0 →
7.18.1, regex 2026.12.23 → 2026.12.31) on 2026-12-30, but its `Unreleased` CHANGELOG entry is
missing. Earlier lock and pin moves (for example pygments 2.21.1, the ETHOS pin moves) are
recorded in `CHANGELOG.md`, so the next release would otherwise omit this supply change.

## What Changes

- Add a `Changed` entry under `Unreleased` in `CHANGELOG.md` naming the `uv.lock` refresh and
  the two moved versions.

**BREAKING**: none. No rule text, script, lockfile, profile section or toolchain pin changes.

Out of scope: changing `uv.lock` again or any other `CHANGELOG.md` section.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CHANGELOG.md` only.
