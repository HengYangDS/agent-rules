# Proposal

## Why

`agent-rules` pins ETHOS `0.2.0-beta.18` in `.config/mise/config.toml`. ETHOS `0.2.0` is the
stable release published on 2026-12-23 (tag `v0.2.0`, commit `4521849e0`); this repository moves
to each new ETHOS release when it is published.

## What Changes

- Move `"github:HengYangDS/ethos"` from `0.2.0-beta.18` to `0.2.0` in `.config/mise/config.toml`
  and refresh `.config/mise/mise.lock` with `mise lock`.
- Install the locked `0.2.0` runtime and converge the hook runtime to it with `ethos hook install`.
- Run `mise run check` and the full proof under the new runtime.

## Capabilities

None: the rules, their delivery and the repository profile do not change. `.openspec.yaml` sets
`skip_specs: true`.

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

- `.config/mise/config.toml`, `.config/mise/mise.lock`, `CHANGELOG.md`.
- The installed ETHOS runtime and hook runtime on this host; no rule or wire contract changes.
