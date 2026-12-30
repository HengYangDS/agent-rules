## Why

The owner asked on 2026-12-25 and again on 2026-12-30 that every governed repository's pinned
third-party supply move to its latest stable release (C-48). agent-rules's `uv.lock` still holds
coverage 7.18.0 and regex 2026.12.23 while newer releases have passed the 24-hour release age (R-1).

## What Changes

- `uv.lock`: refresh to the latest admitted releases (coverage 7.18.0 → 7.18.1, regex 2026.12.23 → 2026.12.31).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

`uv.lock` only. No runtime behaviour, API or toolchain pin changes.
