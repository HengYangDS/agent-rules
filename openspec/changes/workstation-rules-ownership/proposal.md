# Proposal

## Why

`agent-rules` is meant to own every workstation-wide rule document, yet one shared rule document
still lives outside it: `~/projects/AGENTS.md` (Local Repository Families, 4,678 bytes, modified
2026-11-14) is untracked, unowned and only read by agents that happen to load a directory
`AGENTS.md`; `rules/AGENTS.md` points at it as the common layout source. The delivery program is
named `hermes-shared-guidance.py` although Codex also runs it. Its expanded body is 65,492 bytes
against a 65,536-byte limit: 44 bytes of headroom.

## What Changes

- Move the repository-family layout rules into `rules/repository-layout.md` and import them from
  `rules/AGENTS.md`; `~/projects/AGENTS.md` becomes a one-line pointer.
- Rename the delivery program to `rules/shared-guidance.py` (test to `rules/test_shared_guidance.py`),
  link it as `~/.local/libexec/agent/shared-guidance.py`, and point the Codex and Hermes hooks at
  the new link.
- Raise the delivery limit to 98,304 bytes and align Hermes `hooks.output_spill.max_chars` with it.
- Update the layout test, README, `.ethos/profile.toml` screen module and CHANGELOG.

## Breaking Changes

- The Codex and Hermes hook commands, the `~/.local/libexec/agent/` link and the module path in
  `.ethos/profile.toml` change name from `hermes-shared-guidance.py` to `shared-guidance.py`.
- `~/projects/AGENTS.md` no longer holds rule text; readers follow it to the repository file.
- The delivery limit changes from 65,536 to 98,304 bytes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `shared-guidance`: the owned document set includes the repository-family layout rules; the
  delivery limit is 98,304 bytes; one host-neutral delivery program serves every host that cannot
  expand imports.

## Impact

- `rules/AGENTS.md`, `rules/repository-layout.md`, `rules/shared-guidance.py`,
  `rules/test_shared_guidance.py`, `rules/test_global_rules_layout.py`, `README.md`,
  `.ethos/profile.toml`, `CHANGELOG.md` and the shared-guidance specification.
- Host wiring: `~/.codex/hooks.json`, `~/.hermes/config.yaml`, `~/.codex/AGENTS.md`,
  `~/.local/libexec/agent/shared-guidance.py` and `~/projects/AGENTS.md`.
