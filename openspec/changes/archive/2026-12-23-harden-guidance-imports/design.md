# Design

## Context

`hermes-shared-guidance.py` reads `~/projects/agent-rules/rules/AGENTS.md`, replaces each line
matching `^@(/\S+)\s*$` with the imported file's text, and delivers the result to Codex and
Hermes. `import_target` checks `home not in target.parents` on the raw path text, and
`read_policy_file` opens that raw path with `O_NOFOLLOW` only on the final component. A `..`
segment or a symlinked directory inside home therefore reads outside home.

## Goals / Non-Goals

**Goals:**

- Confine every import to the caller's home directory after resolution.
- Make the canonical rules file portable across HOME values with `@~/`.
- Cover the boundary and size refusals with tests.

**Non-Goals:**

- Adding a shared module or new dependency.
- Changing the delivery wire formats, the once-per-conversation rule or the lock file.

## Decisions

- **Resolve once in `import_target` and return the resolved path.** `Path.home().resolve()` and
  `target.resolve()` make `..` and symlinked directories visible in the same comparison;
  `target.is_relative_to(home)` replaces the parent-list check. `read_policy_file` still checks
  ownership, regular-file type, permissions and size through the opened descriptor.
- **Accept `@~/` by expanding the prefix with `Path.home()`.** The canonical rules file then names
  the sibling repository relative to HOME instead of embedding one host's username.
- **Keep the refusal unchanged.** Any rejected import raises `ValueError`, which `main` reports as
  the existing one-line error with exit 1 and no standard output.

## Risks / Trade-offs

- [A symlink inside home now resolves to its target and is refused when the target is outside]
  → intended; the specification requires home confinement.
- [Claude Code must expand `@~/` imports in `rules/AGENTS.md`] → verify the rules file's import
  shape remains a single `@~/...` line and keep the absolute form accepted by the script.

## Migration Plan

1. Update the script and its tests.
2. Change `rules/AGENTS.md` to `@~/...` and correct the README sentence.
3. Run `mise run check` and the full proof. Rollback: revert the commit.

## Open Questions

None.
