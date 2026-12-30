## Context

C-48 moves every governed repository's pinned third-party supply to its latest stable release,
respecting the 24-hour release age (R-1). agent-rules's pinned tools (mise) are current; its
`uv.lock` holds coverage 7.18.0 and regex 2026.12.23, and newer releases are admitted by the
repository's `exclude-newer = "24 hours"` setting.

## Goals / Non-Goals

Goals: refresh the stale locked packages with `uv lock --upgrade`. Non-goals: changing tool
versions, the ETHOS pin, or any source code.

## Decisions

- Refresh with `uv lock --upgrade` under the repository's own uv configuration, so the declared
  release-age setting is applied by uv itself.

## Risks / Trade-offs

None material: patch bumps of a parser dependency and a test-coverage tool.
