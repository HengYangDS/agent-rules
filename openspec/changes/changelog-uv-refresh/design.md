## Context

`CHANGELOG.md` is kept in the Keep a Changelog form. Its `Unreleased` section currently holds
`Added` and `Fixed` entries from the CI changes (`repo-ci`, `ci-uv-cache`). The `uv.lock`
refresh of Change `supply-upgrade` (landed 2026-12-30 as `998a183`) is not recorded there,
although comparable lock and pin moves are.

## Goals / Non-Goals

**Goals:**

- Record the `uv.lock` refresh and its exact two version moves under `Unreleased`.

**Non-Goals:**

- Any other changelog edit or a new release.

## Decisions

### 1. One `Changed` entry between `Added` and `Fixed`

Keep a Changelog orders sections Added, Changed, Fixed; the new entry goes in `Changed` and
states the versions read from `uv.lock` at `998a183`.

## Risks / Trade-offs

- None beyond a wording mistake; the proof runs the repository gates on the change.
