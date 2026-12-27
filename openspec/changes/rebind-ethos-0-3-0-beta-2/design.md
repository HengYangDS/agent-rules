## Context

`.config/mise/config.toml` pins `github:HengYangDS/ethos` at 0.3.0-beta.1 with python 3.14.11 and
uv 0.14.0. `.config/mise/mise.lock` locks the ETHOS archive for macos-arm64 with provenance. The
repository has no remote; it publishes nothing.

## Goals / Non-Goals

**Goals:**

- The pin names 0.3.0-beta.2 and the lock holds its macos-arm64 archive.
- The repository runtime is rebound to 0.3.0-beta.2 with its rollback digest recorded.

**Non-Goals:**

- Changing any rule text, script or profile section.
- Moving Python off 3.14.11 or uv off 0.14.0.

## Decisions

### 1. One Change for the pin and the runtime rebind

R-68 moves the pin at once. The pin is one line in the mise configuration plus the lockfile that
native `mise lock` regenerates.

### 2. The runtime rebinds through the product's activation route

`ethos hook install --runtime <0.3.0-beta.2 runtime> --reason …` selects the 0.3.0-beta.2 runtime
and records the rollback digest.

## Risks / Trade-offs

- A new release can change behaviour the suite relies on -> the Change lands only after
  `mise run check`, readiness and the full proof pass on the lane head.
