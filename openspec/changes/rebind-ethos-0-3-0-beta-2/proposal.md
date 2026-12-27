## Why

ETHOS 0.3.0-beta.2 was published on 2026-12-27 at 06:30:48 UTC as a pre-release, tagged
`v0.3.0-beta.2` (annotated tag `98945d50`, peeling to `86314cde33b8`), with the release declaration
`ethos-0.3.0-beta.2.mise.toml`. The owner's rule R-68 asks every governed repository to move its
pin to each new ETHOS release at once. This repository pins ETHOS 0.3.0-beta.1 with python
3.14.11 and uv 0.14.0.

## What Changes

- Move `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.3.0-beta.1 to
  0.3.0-beta.2 and regenerate `.config/mise/mise.lock` with native `mise lock` for the declared
  platform macos-arm64.
- Rebind the repository runtime to 0.3.0-beta.2 through `ethos hook install`.
- Record the move under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No rule text, script or profile section changes.

Out of scope: the release of a new rules version; any rule document under `rules/`; the
publication, as this repository has no remote; the Lane's retirement, which follows landing.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The toolchain specification names the product and how its version is declared, not the
release; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `CHANGELOG.md`, and the host's runtime
binding.
