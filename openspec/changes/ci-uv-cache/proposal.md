## Why

The first GitHub Actions runs of `repo-ci` (`0a22157`) failed at the `behavior` gate with
`quality_behavior_test_environment_sync_failed`: the gate runs `uv sync --locked --offline`
in its own scratch environment, and a fresh GitHub runner has an empty uv cache, so the
locked dependencies cannot be fetched offline. Locally the host cache is warm and the same
gate passes.

## What Changes

- Add a `Warm the locked uv cache` step to `.github/workflows/ci.yml` between the locked
  supply install and the proof step, running `mise exec --locked -- uv sync --locked` so the
  runner's uv cache holds the locked wheels before the proof runs.
- Record the fix under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script, profile section or toolchain pin changes.

Out of scope: changing the `behavior` gate or the host's uv cache; other gates.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.github/workflows/ci.yml`, `CHANGELOG.md`, and the GitHub Actions runs of `dev` and `main`.
