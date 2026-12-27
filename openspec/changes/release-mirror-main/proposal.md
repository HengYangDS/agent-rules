## Why

The owner's constraint C-49 fixes the repository branch roles: `main` is the protected release
branch and the default branch, `dev` is the protected accepted branch. This repository has `dev`
and `candidate/dev` but no `main`, and a direct `git branch main dev` is refused by the ETHOS
reference hook (`release_ref_move_not_admitted`, gap `release_ref_move_no_ref_intent`). ETHOS
creates an absent release branch only through an official accepted closeout when
`.ethos/release.toml` declares `[release] mirror = "accepted_ff"`.

## What Changes

- Add `.ethos/release.toml` declaring `[release] mirror = "accepted_ff"` so `main` mirrors the
  accepted branch and accepted closeout creates the missing `main`.
- Record the change under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script, profile section or toolchain pin changes.

Out of scope: a remote, GitHub branch protection and the default branch, which need a remote this
repository does not have; any commit after landing; the Lane's retirement, which follows landing.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The shared-guidance capabilities do not cover branch roles; `.openspec.yaml` sets
`skip_specs: true`.

## Impact

`.ethos/release.toml`, `CHANGELOG.md`, and the repository refs after closeout (`main` is created
at the accepted head).
