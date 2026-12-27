# Proposal

## Why

`uv-suite-check` moved the `mise` `check` and `test` tasks to `uv run --quiet --frozen python`,
but the README still says only that the delivery suite measures the token limit "when
`tiktoken` is installed" and names the bare `python3.14 -I` command as "the suite itself",
without saying the mise tasks always have `tiktoken`.

## What Changes

- State in the README that `mise run check` and `mise run test` run the suite in the locked
  uv environment, so the token test runs there, while the bare `python3.14 -I` command skips
  it when `tiktoken` is not installed.
- Record the wording fix under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`README.md`, `CHANGELOG.md`.
