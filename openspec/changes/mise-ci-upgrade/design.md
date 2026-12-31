## Context

`.github/workflows/ci.yml` uses `jdx/mise-action` with `version: 2026.12.21` and
`install: false`, then runs `mise install --locked --jobs=1` and the proof step. GitHub's
`jdx/mise` latest release is `v2026.12.22` (2026-12-30). The workflow's `version` is the mise
CLI itself, not a tool from `mise.lock`.

## Goals / Non-Goals

**Goals:**

- Move the workflow's mise CLI to `2026.12.22`.
- Note in the workflow that this version is the CI's own mise CLI.

**Non-Goals:**

- Changing host mise or `mise.lock` entries (toolchain session owns the host supply).
- Re-pinning the action SHAs.

## Decisions

### 1. Bump only the mise CLI version and add a comment

`version: 2026.12.22` replaces `2026.12.21`; a YAML comment above the `with:` block marks the
version as the CI's mise CLI so a later toolchain bump knows to update it. The proof runs the
repository gates and the first hosted run exercises the new CLI.

## Risks / Trade-offs

- The first hosted run on mise `2026.12.22` is unobserved; a failure would surface in the
  GitHub Actions run of the landed commit.
