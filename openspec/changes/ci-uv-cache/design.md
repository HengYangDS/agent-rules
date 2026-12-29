## Context

`ethos prove --host --execute --full` runs the `behavior` gate, which creates a scratch
environment and runs `uv sync --locked --offline` before pytest. On the host the default uv
cache holds the locked wheels; on a fresh GitHub runner it does not. The verification
artifact of run `52468670947` reports `block gapped` with
`quality_behavior_test_environment_sync_failed`, and a local run with an empty
`UV_CACHE_DIR` reproduces the same offline download failure.

## Goals / Non-Goals

**Goals:**

- Warm the runner's uv cache with the locked dependencies before the proof step.

**Non-Goals:**

- Changing the gate, the lockfile or the uv settings.
- A caching action: the runner warms the cache from the network in the same job.

## Decisions

### 1. Warm the cache with the locked sync the gate expects

A step `mise exec --locked -- uv sync --locked` installs the locked environment with the
locked python and uv, filling the default uv cache the gate's offline sync reads. The step
is one native command, as the paradigm's inline-shell rule requires. `--frozen` is not used
because it conflicts with `--locked`.

## Risks / Trade-offs

- The warm sync downloads the locked wheels on each run; the job adds a few seconds.
- The first hosted run after this fix is still unobserved; the owner checks its conclusion.
