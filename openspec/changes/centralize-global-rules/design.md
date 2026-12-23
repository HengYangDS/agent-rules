# Design

## Context

`rules/AGENTS.md` is imported by Claude Code and delivered by hook to Codex and Hermes. It still
imports the reply form from `~/projects/agentic-workstation-notes`, while `convention.md` and
`claude-harness.md` are read from outside the repository and Hermes `SOUL.md` repeats a copied
section of the shared rules. That leaves three owners for documents every agent reads.

## Goals / Non-Goals

**Goals:**

- Keep every global rule document inside `rules/` under Git and ETHOS governance.
- Keep host entry files as navigation; they point into this repository, and the only rule text
  they hold is the block that `symphron install` generates between its markers.
- Keep old notes and Claude-home paths working through symbolic links, without content copies.

**Non-Goals:**

- Moving application configuration, hooks, permissions or per-repository instructions.
- Rewriting the rule texts themselves; only ownership and delivery paths change.
- Adding an installer, service or new runtime dependency.

## Decisions

- **Flat files under `rules/`.** `reply-form.md`, `convention.md` and `claude-harness.md` join
  `AGENTS.md`; readers already resolve `~` and the guidance hook expands one import level.
- **Symlinks keep old paths valid.** The notes copy of `reply-form.md` and `convention.md` and
  `~/.claude/claude-harness.md` become links to the owning files; the content has one source.
- **Host entries stay thin.** `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and the symphron
  reply-form pointer simply name the new repository paths. Codex and Hermes receive the rule
  text through their existing hooks; Claude Code imports it.
- **The record convention stays generated.** Symphron's package is its source.
  `rules/convention.md` is the output of `symphron convention` for the Claude Code import, and
  `symphron install` writes the same text into the Codex and Hermes entries. Alternative: remove
  those blocks — rejected, the next install writes them again.
- **Remove duplicated Hermes shared practice.** The Hermes `SOUL.md` keeps its persona but drops
  the copied shared execution rules, because the Hermes hook delivers the canonical body.

## Risks / Trade-offs

- [The convention changes and `rules/convention.md` is not regenerated] → README names the command;
  comparing the file with the command's output shows the difference.
- [The rules outgrow the 65,536-byte delivery limit and Codex and Hermes receive nothing] → a unit
  test delivers the repository's own documents and fails first.
- [A moved path is read by a consumer not updated here] → search the repositories and read back
  each entry file and pointer; run the native hook with the real HOME.
- [Notes repository has unrelated uncommitted work] → touch and commit only the two moved paths,
  leaving every other change untouched.

## Migration Plan

1. Copy the three rule documents into `rules/` and update `rules/AGENTS.md` and README.
2. Repoint host entries and symphron pointer; replace old copies with symlinks; remove the
   duplicated Hermes section.
3. Run `mise run check`, the real-home hook check and the full proof. Rollback: restore the
   files and entry lines, or revert the commits.

## Open Questions

None.
