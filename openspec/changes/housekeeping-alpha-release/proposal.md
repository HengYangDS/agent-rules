# Proposal

## Why

Three follow-up items from the agent-rules audit plan of 2026-12-27 remain:

- The Codex hook's `additionalContextLimit` is 16,411 tokens while the delivered body
  measures 15,996 `o200k_base` tokens, about 415 tokens (2.5%) of headroom, and nothing in
  the repository measures it.
- `pyproject.toml` lacks `[tool.uv] exclude-newer = "24 hours"`, which ETHOS reports as a
  paradigm gap (`repository_paradigm_release_age`); dmgr already sets the same value.
- The repository has no remote, so the paradigm's pipeline proof gap
  (`repository_paradigm_pipeline_proof:.config/ci/`) is accepted and not yet written down.
- `VERSION` and `pyproject.toml` still declare `0.1.0-alpha.0` while `CHANGELOG.md` holds a
  long `Unreleased` section; no tag exists to mark a milestone.

## What Changes

- Add a delivery-suite test that measures the `--plain` body with `tiktoken` (`o200k_base`)
  and fails above the Codex limit; add `tiktoken` to the dev dependency group.
- Add `exclude-newer = "24 hours"` to `[tool.uv]` and regenerate `uv.lock`.
- Record the accepted no-CI deviation in `README.md` and describe the token check there.
- Cut `Unreleased` into `0.1.0-alpha.1` dated 2026-12-27, bump `VERSION` and the
  `pyproject.toml` version, and tag the landed head `v0.1.0-alpha.1`.

**BREAKING**: none.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`pyproject.toml`, `uv.lock`, `rules/test_shared_guidance.py`, `README.md`, `CHANGELOG.md`,
`VERSION`, and a local git tag.
