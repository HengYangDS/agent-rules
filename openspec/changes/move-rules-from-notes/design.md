# Design

## Context

See `proposal.md` — Why. Today `agentic-workstation-notes/rules/` holds the shared rules (`AGENTS.md`), the delivery
script (`hermes-shared-guidance.py`, linked as `~/.local/libexec/agent/hermes-shared-guidance.py`) and its unit test.
The Claude Code entry imports the rules by absolute path, Codex and Hermes run the script, the symphron reply-form
template names the rules path in its generated block, and two notes host scripts read the host-admission rules'
wording out of the same file.

## Goals / Non-Goals

- Goals: give the rules one ETHOS-governed owner (`~/projects/agent-rules`) with the same `rules/` layout; keep a
  single copy of each file; move every reader in the same batch.
- Non-goals: moving `intent-and-communication/reply-form.md`, `owner-words.md` or host scripts; changing the rules
  text; adding a remote.

## Decisions

- **Keep the `rules/` subdirectory inside `agent-rules`.** The repository root `AGENTS.md` is the ETHOS agent entry
  every repository has; the shared rules stay at `rules/AGENTS.md` and the script and test keep their names, so only
  the repository prefix changes in every reader. Alternative: put the rules at the repository root — rejected, it
  would collide with the ETHOS entry.
- **Resolve the canonical path from HOME.** `hermes-shared-guidance.py` reads
  `Path.home() / "projects/agent-rules/rules/AGENTS.md"`; `libexec/queue-ticket.py` and `libexec/ethos-step.py` in
  notes resolve the same path from the home directory, keeping `HOST_RULES` for the tests. Alternative: a shared
  lookup module — rejected, three one-line constants do not justify a package.
- **Re-point the host link; keep the command in Codex and Hermes configs.** `~/.codex/hooks.json` and
  `~/.hermes/config.yaml` call `~/.local/libexec/agent/hermes-shared-guidance.py`; only the symlink target changes.
- **Update the symphron reply-form template.** `~/.config/symphron/reply-form.md` names the old rules path and is
  inserted into `~/.codex/AGENTS.md` between symphron markers; the template is updated and, if symphron offers a sync
  command, the generated block is regenerated through it.
- **Move the text in force.** The notes working tree holds an uncommitted rewrite of `rules/AGENTS.md`, which is in
  force because entries read it from disk; that content moves verbatim.
- **Delete `rules/` from notes in the same batch**, after the new copy passes its tests and both notes scripts
  resolve it. Rollback: revert the two commits and restore the link.

## Risks / Trade-offs

- [New path unreadable → `queue-ticket.py` refuses every ticket and `ethos-step.py` cannot read rule 6] → run both
  unit suites and `queue-ticket.py --memory-check` against the real new path before deleting the notes copy.
- [A reader left on the old path] → after the move, search both repositories and the home entries for the old path
  and confirm none remain outside history.

## Migration Plan

1. Add the three files under `rules/`, plus the README and check tasks.
2. Point the link, the Claude, Codex and Hermes entries, the symphron template and the notes scripts at the new path.
3. Remove the notes `rules/`, run `just check` in notes and the new suite here, and verify `--plain` and
   `--memory-check`.
4. Commit each repository; revert both and relink to roll back.

## Open Questions

None.
