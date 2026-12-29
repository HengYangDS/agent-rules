## Why

The repository is public on GitHub and its `github` publication peer declares no CI, so
`ethos status` reports the accepted gap `repository_paradigm_pipeline_proof:.config/ci/`: no
Forge runs ETHOS's full proof. The owner approved closing that gap with a GitHub Actions
workflow that runs the full proof, and declaring the peer's `ci_cd` capability with its
`ci_surface` path.

## What Changes

- Add `.github/workflows/ci.yml`, running the locked supply install and ETHOS's full proof
  (`ethos prove --host --execute --full --json`) on `macos-latest`, the platform `mise.lock`
  covers, and uploading the proof output as an artifact.
- Add `ci_cd` to the `github` peer's capabilities and set its `ci_surface` to
  `.github/workflows/ci.yml` in `.ethos/release.toml`.
- Replace the README sentence that says the repository has no CI and accepts the pipeline
  proof gap with one that names the workflow.
- Record the change under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script, profile section or toolchain pin changes.

Out of scope: a second Forge and the CUE pipeline model under `.config/ci/` that only several
Forges require; GitHub branch protection rules for required checks.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The shared-guidance capabilities do not cover publication or CI; `.openspec.yaml` sets
`skip_specs: true`.

## Impact

`.github/workflows/ci.yml`, `.ethos/release.toml`, `README.md`, `CHANGELOG.md`, and the
ETHOS paradigm report (`pipeline-proof` gap closes).
