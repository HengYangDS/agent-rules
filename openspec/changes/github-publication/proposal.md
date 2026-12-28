## Why

The repository now has a private GitHub repository `HengYangDS/agent-rules` and a `github` remote,
but the ETHOS pre-push hook blocks publishing to it with `publication_remote_target_unknown:github`
because `.ethos/release.toml` declares no publication peer. The owner's constraint C-49 also fixes
`main` as the protected default branch and `dev` as the protected accepted branch, and the
declaration of protected refs belongs to the same release binding.

## What Changes

- Declare the `github` publication peer in `.ethos/release.toml`: provider `github`, role
  `private_distribution`, `git_remote = "github"`, capabilities `repository` and `publication`.
- Declare `[protected_refs]` with branches `main` and `dev` and tags `v*`.
- Add the MIT `LICENSE`, declare `license = "MIT"` in `pyproject.toml`, link the license from
  `README.md`, and replace the README's "no remote" sentence with the private GitHub remote and
  no-CI statement.
- Record the change under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script, profile section or toolchain pin changes.

Out of scope: pushing any branch (publication follows landing); GitHub branch protection settings
and the default branch, which are repository settings rather than tracked files; CI.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The shared-guidance capabilities do not cover publication or branch roles;
`.openspec.yaml` sets `skip_specs: true`.

## Impact

`.ethos/release.toml`, `CHANGELOG.md`, and the repository's ETHOS publication topology.
