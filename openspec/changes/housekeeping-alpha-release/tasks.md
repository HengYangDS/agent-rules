# Tasks

## 1. Dependency and age policy

- [x] 1.1 Add `exclude-newer = "24 hours"` to `[tool.uv]` and `tiktoken` to the dev dependency
      group, and regenerate `uv.lock` with `uv lock`; done when `uv lock --check` passes.
      (2026-12-27: `uv lock` resolved tiktoken 0.14.0 and its three new dependencies; `uv lock
--check` passes.)
- [x] 1.2 Add a delivery-suite test that measures the `--plain` body with `tiktoken`
      (`o200k_base`) and fails above the Codex limit 16,411; done when the suite passes and
      skips when `tiktoken` is absent. (2026-12-27: bare `python3.14` run: 20 tests OK, 1
      skipped; `uv run` run: the token test passes.)

## 2. Documentation and version

- [x] 2.1 Name the token check and the accepted no-CI deviation in `README.md`; done when
      `ethos lane format --check --json` passes. (2026-12-27: README edited.)
- [x] 2.2 Cut `Unreleased` into `0.1.0-alpha.1` dated 2026-12-27, bump `VERSION` and
      `pyproject.toml` to `0.1.0-alpha.1`, and record this Change in the changelog.
      (2026-12-27: both files read `0.1.0-alpha.1`; CHANGELOG has a new empty `Unreleased`
      above `[0.1.0-alpha.1] - 2026-12-27`.)

## 3. Acceptance

- [x] 3.1 Run `mise run check` and `uv lock --check`; both pass. (2026-12-27: `mise run
check` passed with 20 tests OK (1 skipped without tiktoken); `uv lock --check` passes.)
- [x] 3.2 Run the full proof in the Work Lane under a host admission ticket. (2026-12-27:
      ticket 79369, admitted 06:52:03, released 06:53:16 exit 0; `pass proven`, attestation
      `e2c9bdc8…` on head `79e0a63`.)

Workflow follow-up, not tasks: tag `v0.1.0-alpha.1` at the landed head after landing.
