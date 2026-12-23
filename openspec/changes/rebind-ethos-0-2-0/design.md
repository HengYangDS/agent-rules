# Design

## Context

`.config/mise/config.toml` pins `"github:HengYangDS/ethos" = "0.2.0-beta.18"` with
`locked = true` and `locked_verify_provenance = true`. `.config/mise/mise.lock` records the
version, checksum, download URL, asset API URL and GitHub attestation provenance for
`macos-arm64`. ETHOS `0.2.0` is installed on this host and is the next stable release after
`0.2.0-beta.18`.

## Goals / Non-Goals

**Goals:**

- Move the pin and lock to `0.2.0` through mise's native commands.
- Keep the repository's checks, rules and profile unchanged.

**Non-Goals:**

- Changing `rules/`, `.ethos/profile.toml` or the host link to `hermes-shared-guidance.py`.
- Editing the lock file by hand or adding a new dependency.

## Decisions

- **Refresh the lock with `mise lock` instead of editing it by hand.** The lock is derived from
  the registry and must keep verified provenance for the pinned release.
- **Use the installed `0.2.0` runtime for hook convergence.** `ethos hook install` points the
  hook runtime at the installed release; read it back with `ethos status --json`.
- **Run the existing check and full proof unchanged.** The move changes the product that checks
  this repository, not the repository's obligations.

## Risks / Trade-offs

- [The pin bump changes the ETHOS that checks and proves this repository] → `mise run check`
  and the full proof both run on `0.2.0`; `ethos status --json` must stay `pass` and `ready`.

## Migration Plan

1. Change the pin, run `mise lock` and `mise install --locked`, and confirm `mise exec --
   ethos --version` reports `0.2.0`.
2. Run `ethos hook install` and read back the hook runtime in `ethos status --json`.
3. Run `mise run check` and the full proof in the Work Lane, then land through the normal
   lifecycle. Rollback: revert the commit; the previous pin and lock entry return.

## Open Questions

None.
