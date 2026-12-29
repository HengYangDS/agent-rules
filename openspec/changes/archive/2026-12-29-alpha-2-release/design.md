## Context

`VERSION` and `pyproject.toml` declare `0.1.0-alpha.1`; `uv.lock` records the project at
`0.1.0a1`. A local signed tag `v0.1.0-alpha.1` exists on `a26c24e` but was never published, and
ETHOS refuses publishing it because it predates the repository's publication peer. The release
guide's path is a version bump committed on the release lane, then `ethos land --release` creating
the tag from the accepted head.

## Goals / Non-Goals

**Goals:**

- One new pre-release version, `0.1.0-alpha.2`, with all version carriers agreeing.
- A changelog entry carrying every `Unreleased` item.

**Non-Goals:**

- Changing any rule, script, profile or pin.
- Deleting the prior local tag.

## Decisions

### 1. Patch-style pre-release increment

The changes since `0.1.0-alpha.1` are documentation, licensing, publication declaration and
toolchain rebinds; an alpha increment is enough and matches the existing SemVer pre-release line.

### 2. Keep the prior tag untouched

`v0.1.0-alpha.1` stays a local historical tag; the published release is `v0.1.0-alpha.2`.

## Risks / Trade-offs

- `ethos land --release` requires a clean accepted head whose main mirrors it -> after closeout,
  `main` equals the accepted head and the tag is created through the official path.
