## Context

The GitHub repository `HengYangDS/agent-rules` is now public (`main` default, `main` and `dev`
protected against deletion and force pushes). `.ethos/release.toml` declares the `github` peer as
`private_distribution`, and `README.md` says the repository is private. The ETHOS branch-role
policy and publication topology are otherwise unchanged.

## Goals / Non-Goals

**Goals:**

- The declared peer role matches the public repository.
- The README names the public repository.

**Non-Goals:**

- Adding CI or changing the license.
- Changing branch roles, the release mirror or the protected refs.

## Decisions

### 1. Role names the visibility it observes

The peer role is descriptive; with a public repository the accurate value is
`public_distribution`.

## Risks / Trade-offs

- Publishing makes the rule text public -> the owner chose public and the MIT license already
  covers the repository.
