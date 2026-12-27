# Tasks

## 1. Mise tasks and test helper

- [x] 1.1 Run the `check` and `test` mise tasks through `uv run --quiet --frozen python -I -m unittest …`; done when `mise run test` reports no skipped test. (2026-12-27: both tasks updated; `mise run test` runs 20 tests OK with no skip.)
- [x] 1.2 Extract `copy_repository_rules` in `rules/test_shared_guidance.py` and call it from both tests; done when the suite passes. (2026-12-27: both tests call the helper.)
- [x] 1.3 Record the change under `Unreleased` in `CHANGELOG.md`. (2026-12-27: `Changed` entry added.)

## 2. Acceptance

- [x] 2.1 Run `mise run check`; the format check and the unit suite pass with no skip. (2026-12-27: format check passed; 20 tests OK, no skip.)
- [x] 2.2 Run the full proof in the Work Lane under a host admission ticket. (2026-12-27: ticket 78745, admitted 08:08:28, released 08:08:57 exit 0; `pass proven`, attestation `0f2f352a…` on head `5608b82`.)
