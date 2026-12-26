# Proposal

## Why

A repository audit on 2026-12-26 found one specification obligation that no test enforces and two
small duplications:

- The `shared-guidance` specification says `rules/convention.md` MUST equal the output of
  `symphron convention`, but no test or check compares them. Today they match; a later Symphron
  release could change the output and the file would go stale while the suite stays green.
- The oversized-guidance test writes a literal `98305` instead of `MAX_BYTES + 1`, and the README
  repeats `98,304`, so the delivery limit has two more copies beside the program constant and the
  specification number that the suite already ties to it.
- `read_guidance` returns an `imports` list that production code discards; only one test assertion
  reads it.

## What Changes

- Add a layout test that compares `rules/convention.md` with the output of `symphron convention`,
  skipping when the command is not installed.
- Derive the oversized test input from `MAX_BYTES`, and make the README name the delivery limit
  without repeating the number.
- Have `read_guidance` return only the expanded text; drop the `imports` list and its assertion.

**BREAKING**: none. No rule text or delivered behaviour changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The specification already states the convention obligation; this Change adds the test that
enforces it. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`rules/test_global_rules_layout.py`, `rules/test_shared_guidance.py`, `rules/shared-guidance.py`,
`README.md`, `CHANGELOG.md`.
