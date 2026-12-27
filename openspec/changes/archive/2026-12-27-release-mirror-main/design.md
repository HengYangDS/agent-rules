## Context

The repository has no remote and no `main` ref. Its `.ethos/release.toml` does not exist, so the
branch role policy defaults `release_mirror` to `independent`, and only an official
`ethos land --release` could move `main`; that path requires an existing `main`. The ETHOS
governance specification, "Accepted closeout creates an absent release mirror", states that when
`.ethos/release.toml` declares `[release] mirror = "accepted_ff"` and the release branch does not
exist, accepted closeout creates it at the candidate head in its one ref transaction.

## Goals / Non-Goals

**Goals:**

- Declare the accepted-fast-forward release mirror in the repository's native binding.
- Let the next official closeout create `main` at the accepted head without a raw ref move.

**Non-Goals:**

- Adding a remote, publication peers, GitHub protection or changing a default branch.
- Moving any existing branch or changing rule text.

## Decisions

### 1. Declare the mirror rather than moving the ref by hand

A raw `git branch main dev` is refused by the armed reference hook. The product's declared path
is the release binding: with `mirror = "accepted_ff"`, closeout advances `dev` and `main`
atomically under one exact ref intent and creates `main` when absent.

### 2. Keep the binding minimal

Only `[release] mirror = "accepted_ff"` is declared. Publication peers and protected-ref
declarations name remote behaviour this repository does not have; they are not added.

## Risks / Trade-offs

- With the mirror declared, `main` follows `dev` on every closeout and cannot diverge -> this
  matches the owner's branch roles (release mirrors accepted) and needs no per-release step.
- If a later remote is added, its protection and default branch remain a separate change.
