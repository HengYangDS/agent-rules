# Proposal

## Why

The independent review of `audit-fixes` (landed as `2e3e79f`) found no defect, but noted that the
README still describes `rules/test_global_rules_layout.py` without the new check that
`rules/convention.md` equals `symphron convention` output.

## What Changes

- Add the convention check to the README's description of the layout test and record it under
  `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`README.md`, `CHANGELOG.md`.
