# Proposal

## Why

An audit of `agent-rules` found that an import such as `@<home>/../outside.md` or a symlinked
directory inside home passes the lexical containment check and causes the guidance hook to read a
file outside the caller's home directory. The rules file also imports an absolute path under the
current user's home, so the hook refuses to load any guidance for another HOME. The size and
empty-file refusals have no tests, and the README says the repository owns only `rules/` while it
also tracks its own ETHOS pin and governance files.

## What Changes

- Resolve the home directory and every import target, and require the resolved target to stay
  inside the resolved home directory; reject traversal through `..` and symlinked directories.
- Accept `@~/path` imports and write the canonical rules import as `@~/projects/...` so it works
  under any HOME.
- Add regression tests for traversal, symlink escape, `@~/` expansion, empty sources, oversized
  sources and oversized expanded guidance.
- Correct the README ownership sentence to include the repository's ETHOS governance files.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `shared-guidance`: import targets are resolved and confined to the caller's home directory, and
  `@~/path` imports are accepted.

## Impact

- `rules/hermes-shared-guidance.py`, `rules/test_hermes_shared_guidance.py`, `rules/AGENTS.md`,
  `README.md`, `CHANGELOG.md` and the `shared-guidance` specification.
