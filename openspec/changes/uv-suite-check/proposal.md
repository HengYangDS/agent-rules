# Proposal

## Why

A fresh audit of agent-rules on 2026-12-27 found that `mise run check` and `mise run test`
run the suite with bare `python3.14`, where `tiktoken` is not installed, so the new token
limit test is silently skipped locally and the guard only fires in the ETHOS behavior gate.
It also found the two tests that copy the three repository rule files into a throwaway home
repeat the same loop.

## What Changes

- Run the `mise` `check` and `test` tasks through `uv run --quiet --frozen python` so the
  locked dev environment, including `tiktoken`, is present and the token test runs.
- Extract a `copy_repository_rules` helper on the test case and call it from both tests.
- Record the change under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `rules/test_shared_guidance.py`, `CHANGELOG.md`.
