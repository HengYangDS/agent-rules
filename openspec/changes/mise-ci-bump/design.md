## Context

`.github/workflows/ci.yml` uses `jdx/mise-action` with `version: 2026.12.22` and a comment
that this version is the CI's own mise CLI. GitHub's `jdx/mise` latest release is
`v2026.12.23` (2026-12-31).

## Goals / Non-Goals

**Goals:**

- Move the workflow's mise CLI to `2026.12.23`.

**Non-Goals:**

- Changing host mise or `mise.lock` entries (toolchain session owns the host supply).
- Re-pinning the action SHAs.

## Decisions

### 1. Bump only the mise CLI version

`version: 2026.12.23` replaces `2026.12.22`; the existing comment stays. The proof runs the
repository gates and the first hosted run exercises the new CLI.

## Risks / Trade-offs

- The first hosted run on mise `2026.12.23` is unobserved; a failure would surface in the
  GitHub Actions run of the landed commit.
