# Proposal

## Why

The shared workstation rules (`rules/AGENTS.md` and the script that delivers them to Codex and Hermes) live in
`agentic-workstation-notes`, alongside host-admission records and dated notes with different owners and a different
lifecycle. The rules are the contract every agent on this host loads, and the owner chose on 2026-12-21 to give them
their own ETHOS-governed repository, `~/projects/agent-rules`, so their edits follow governed Changes there.

## What Changes

- The new `agent-rules` repository owns `rules/AGENTS.md`, `rules/hermes-shared-guidance.py` and
  `rules/test_hermes_shared_guidance.py`, with a README and check tasks.
- **BREAKING**: the canonical guidance moves from `~/projects/agentic-workstation-notes/rules/AGENTS.md` to
  `~/projects/agent-rules/rules/AGENTS.md`. Every reader follows in the same batch: the Claude Code entry import, the
  Codex entry text and guidance hooks, the Hermes guidance hook, the host link
  `~/.local/libexec/agent/hermes-shared-guidance.py`, the symphron reply-form template, and the notes scripts that
  read the host-admission rules' wording (`libexec/queue-ticket.py`, `libexec/ethos-step.py`).
- `agentic-workstation-notes` removes `rules/` and its test-loop entry.
- Out of scope: the reply form (`intent-and-communication/reply-form.md`) and the owner's words stay in
  `agentic-workstation-notes`, as do the other notes and host scripts. The host-admission ten rules keep the keeper
  session as their content owner; that session now edits this repository's rules file.

## Capabilities

### New Capabilities

- `shared-guidance`: the canonical shared rules text and its delivery to Codex and Hermes.

### Modified Capabilities

None.

## Impact

- Every agent session on this host: the path it reads the rules from changes; the text in force moves unchanged.
- `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.codex/hooks.json`, `~/.hermes/config.yaml`,
  `~/.config/symphron/reply-form.md`, `~/.claude/claude-harness.md`.
- `agentic-workstation-notes`: `libexec/queue-ticket.py`, `libexec/ethos-step.py`, `justfile`, `README.md`,
  `ethos-lane/` comments and `tool-selection.md`.
