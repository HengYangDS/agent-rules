# Proposal

## Why

`agent-rules` pins ETHOS `0.2.0-beta.16`, which predates the `Screen Surface` contract and rejects the
`[screen]` declaration in `.ethos/profile.toml`. Release `0.2.0-beta.18` is the first that accepts it. The R-65
fleet scan on 2026-12-22 reports two Screen Surface gaps in `rules/hermes-shared-guidance.py`: `screen-output`
(compact JSON on standard output) and `structured-logging` (a standard error write outside a declared module).

## What Changes

- Pin ETHOS to `0.2.0-beta.18` in `.config/mise/config.toml` and refresh `.config/mise/mise.lock`.
- Declare `rules/hermes-shared-guidance.py` under `[screen] modules` in `.ethos/profile.toml`.
- Print the two guidance JSON documents (the Hermes context and the Codex `--plain` hook payload) with two-space
  indentation instead of compact JSON, so no compact JSON document reaches standard output.

## Capabilities

None: the JSON documents carry the same keys and values, and the delivery modes do not change. `.openspec.yaml`
sets `skip_specs: true`.

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

- `.config/mise/config.toml`, `.config/mise/mise.lock`, `.ethos/profile.toml`, `rules/hermes-shared-guidance.py`.
- Hook consumers (Codex SessionStart and SubagentStart hooks, Hermes `pre_llm_call` hook) parse the same JSON
  values; only the whitespace of the documents changes.
