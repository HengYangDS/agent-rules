## Context

The repository is private on GitHub at `HengYangDS/agent-rules`, with local remote `github`. Its
`.ethos/release.toml` declares only `[release] mirror = "accepted_ff"`. With no publication peer
declared, the ETHOS pre-push hook reports `publication_remote_target_unknown:github`, so neither
`main` nor `dev` can be pushed. Branch roles fixed by the paradigm are `main` (release) and `dev`
(accepted), and C-49 requires both protected.

## Goals / Non-Goals

**Goals:**

- Declare the `github` peer so ETHOS admits pushes of `main` and `dev` to it.
- Declare the protected refs (`main`, `dev`, `v*`) in the release binding.

**Non-Goals:**

- Changing any rule text, toolchain pin or profile gate.
- Adding CI workflows or a second forge.

## Decisions

### 1. Role `private_distribution`

The GitHub repository is private, so the peer role names private distribution; `public_distribution`
would describe a public repository. Capabilities are the required `repository` and `publication`.

### 2. Declare protected refs with the peer

`[protected_refs]` is part of the same release binding. Branch entries must equal the paradigm's
protected branches (`main`, `dev`); the existing `v0.1.0-alpha.1` tag matches the declared `v*`
tag pattern.

### 3. MIT license grant

Declaring a publication peer and holding a release tag triggers the ETHOS license grant: a
tracked `LICENSE`, an SPDX declaration and a link from the README's public entry. The owner chose
MIT; `pyproject.toml` declares `license = "MIT"` and `README.md` links `LICENSE`.

## Risks / Trade-offs

- GitHub-side branch protection is a repository setting; on a private repository under a plan
  without rulesets it may not be enforceable -> the declaration lands here, and the GitHub setting
  is checked and reported after the push.
