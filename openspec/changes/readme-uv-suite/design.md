# Design

## Context

`.config/mise/config.toml` runs the suite as `uv run --quiet --frozen python -I -m unittest
discover -s rules -p 'test_*.py'`; the dev group in `pyproject.toml` holds `tiktoken`. The
README's Checks paragraph predates that change.

## Goals / Non-Goals

**Goals:**

- The README tells a reader where the token test runs and where it skips.

**Non-Goals:**

- Changing any task, test or rule document.

## Decisions

### 1. One sentence in the Checks paragraph

Name the uv environment in the existing sentence and keep the bare `python3.14 -I` command
described with its skip.

## Risks / Trade-offs

None. Documentation only.
