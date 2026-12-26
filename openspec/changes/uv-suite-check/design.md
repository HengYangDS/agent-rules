# Design

## Context

`pyproject.toml` declares `tiktoken` in the dev dependency group and `uv.lock` locks it.
`mise run check` and `mise run test` call `python3.14 -I -m unittest`, which does not see
the dev group, so `test_the_plain_body_fits_the_codex_token_limit` skips (20 tests OK,
1 skipped on this host). The ETHOS behavior gate runs pytest in the locked uv environment
and does enforce it.

## Goals / Non-Goals

**Goals:**

- `mise run check` and `mise run test` run the token test, not skip it.
- The rule-file copy loop exists once.

**Non-Goals:**

- Changing the ETHOS behavior gate or the token limit.
- Changing the test's skip behaviour for hosts without `tiktoken`; the bare `python3.14 -I`
  invocation in the README still works and still skips.

## Decisions

### 1. Run the suite through `uv run --frozen`

Both mise tasks become `uv run --quiet --frozen python -I -m unittest discover -s rules -p
'test_*.py'`. `--frozen` uses `uv.lock` as written and syncs the project `.venv` without
re-resolving; `-I` keeps isolated mode. `uv` is already a pinned mise tool. Alternative:
keep bare `python3.14` and install `tiktoken` globally; rejected because it would duplicate
the locked dependency outside the lockfile.

### 2. One helper for the copied rules

Add `copy_repository_rules(self)` to the `Guidance` test case; both
`test_the_repository_rules_fit_the_delivery_limit` and
`test_the_plain_body_fits_the_codex_token_limit` call it.

## Risks / Trade-offs

- `uv run` creates an ignored `.venv` in the worktree (about 16 MB) on first run; the lane
  retirement removes it as derived content.
- The first `uv run` needs the lockfile's wheels; uv's cache has them on this host.
