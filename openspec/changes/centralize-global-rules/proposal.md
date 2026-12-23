# Proposal

## Why

The workstation's global rules are split between this repository (`rules/AGENTS.md` and the
guidance hook), the notes repository (`reply-form.md` and `convention.md`) and the Claude home
directory (`claude-harness.md`). The owner asked that every global rule on this machine be owned
by `agent-rules`, with one source of truth and thin host entries.

## What Changes

- Move `reply-form.md`, `convention.md` and `claude-harness.md` into `rules/`.
- Point the shared rules import and the host entry files at the repository copies.
- Replace the old notes and Claude-home copies with symbolic links so existing paths keep
  resolving to the one owning file.
- Remove the duplicated shared execution rules from Hermes `SOUL.md`; the Hermes hook already
  delivers them from the repository.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `shared-guidance`: the canonical global rule documents live in `agent-rules/rules/`, while host
  entries only navigate to them.

## Impact

- `rules/AGENTS.md`, `rules/reply-form.md`, `rules/convention.md`, `rules/claude-harness.md`,
  `README.md`, `CHANGELOG.md` and the shared-guidance specification.
- Host entry files under `~/.claude`, `~/.codex`, `~/.hermes` and `~/.config/symphron`, plus
  `~/projects/agentic-workstation-notes/intent-and-communication/`.
