# Proposal

## Why

A 2026-12-25 architecture review of this repository found the delivery program and its spec drifting
apart and its interface carrying facts more than once:

- The live spec still states a 65,536-byte refusal limit while the program and its test use
  98,304 bytes.
- The canonical guidance path is written four times inside `rules/shared-guidance.py`, so editing
  one copy makes the delivered text name a file it did not read.
- The hook payload field spellings are guessed (three event keys, two history fields) and only one
  of six combinations is tested; a host using another spelling would receive the guidance every
  turn with every gate still passing.
- `--imports-only` and `--hook-event` have no caller in the repository or in the host hooks.
- The layout test iterates a hard-coded five-name tuple instead of the `rules/` directory, so a new
  rule document passes every check and is delivered to nobody.
- `VERSION` has no in-repo reader; the version is also written in `pyproject.toml`, and nothing
  fails when the two disagree.
- Tests spawn a subprocess per case because the home directory is read inside functions, and the
  hyphenated filename prevents importing the module.

## What Changes

- One delivery limit: the spec states 98,304 bytes, and a test asserts the spec, the program and the
  test agree on `MAX_BYTES`.
- One source-path constant in `rules/shared-guidance.py`; the delivered prefixes derive from it.
  `home` becomes a parameter (defaulting to `Path.home()`) so tests cross the same interface
  in-process.
- One payload adapter: hook event and conversation-history field spellings are normalized in one
  place and every accepted spelling is tested.
- Remove `--imports-only` and `--hook-event`, their spec clauses and tests.
- The layout test reads the `rules/` directory and asserts exact equality with the declared
  document set.
- Assert in the layout test that `VERSION` and `pyproject.toml` declare the same version; `VERSION`
  stays the ETHOS paradigm's version source.
- CHANGELOG records the removals.

## Breaking Changes

- `--imports-only` and `--hook-event` are removed; no host hook passes either flag.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `shared-guidance`: the refusal limit is stated once as 98,304 bytes; accepted hook payload field
  spellings are declared and tested; `--imports-only` is no longer part of the Codex delivery mode;
  the declared rule-document set is closed.

## Impact

- `rules/shared-guidance.py`, `rules/test_shared_guidance.py`, `rules/test_global_rules_layout.py`,
  `openspec/specs/shared-guidance/spec.md`, `CHANGELOG.md`, `README.md`.
