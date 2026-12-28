## Why

The owner changed `HengYangDS/agent-rules` from private to public and asked for branch
protection on `main` and `dev`. `.ethos/release.toml` still declares the GitHub peer with role
`private_distribution`, and `README.md` states the repository is private; both now misdescribe the
public repository.

## What Changes

- Change the `github` publication peer role in `.ethos/release.toml` from
  `private_distribution` to `public_distribution`.
- Update the README sentence to name the public GitHub repository.
- Record the change under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script, profile section or toolchain pin changes.

Out of scope: adding a CI workflow; changing the MIT license; re-enabling anything else.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The shared-guidance capabilities do not cover publication or branch roles;
`.openspec.yaml` sets `skip_specs: true`.

## Impact

`.ethos/release.toml`, `README.md`, and `CHANGELOG.md`.
