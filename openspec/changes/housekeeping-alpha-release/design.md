# Design

## Context

`rules/shared-guidance.py` delivers about 70 KB of rule text to Codex and Hermes. Codex caps
a SessionStart hook's `additionalContext` at `additionalContextLimit: 16411` tokens
(`~/.codex/hooks.json`). The delivered body measured 15,996 `o200k_base` tokens on
2026-12-25. The repository pins ETHOS 0.3.0-beta.1 with python 3.14.11 and uv 0.14.0 and
has no remote.

## Goals / Non-Goals

**Goals:**

- The suite fails when the delivered body outgrows the Codex token limit.
- `pyproject.toml` declares the 24-hour release age that the paradigm expects.
- The accepted no-CI gap and the new checks are stated once in the README.
- A first version milestone exists in `CHANGELOG.md`, `VERSION`, `pyproject.toml` and a tag.

**Non-Goals:**

- Changing `~/.codex/hooks.json`; its limit stays 16,411.
- Adding CI: the repository has no remote, so no pipeline has a consumer.
- Changing any rule text.

## Decisions

### 1. Token guard in the delivery suite, skipped without tiktoken

`test_shared_guidance.py` runs the real script with `--plain`, takes `additionalContext`
from the JSON output, and counts tokens with `tiktoken.get_encoding("o200k_base")`. The limit
16,411 is a module constant with the host file named in a comment. The test calls
`skipTest` when `tiktoken` is not importable, so the bare `python3.14 -I -m unittest`
check still runs on hosts without the dev group; the ETHOS behavior gate runs in the locked
pytest environment where `tiktoken` is installed. `tiktoken` joins the dev dependency group.

### 2. `exclude-newer` in `[tool.uv]`

One line beside `package = false`, matching dmgr. `uv lock` regenerates `uv.lock`; the
resolved versions obey the 24-hour age.

### 3. README names the no-CI deviation and the token check

One sentence under Checks states that the repository has no remote and therefore no CI
pipeline, so the paradigm's pipeline proof is accepted; the delivery-suite entry names the
token check.

### 4. `0.1.0-alpha.1`

Semantic Versioning keeps the alpha pre-release line. `CHANGELOG.md` gets a new empty
`## [Unreleased]` heading above `## [0.1.0-alpha.1] - 2026-12-27`, which holds the former
`Unreleased` entries plus this Change's entries. `VERSION` and `pyproject.toml` carry the
same version (the layout test asserts it). After landing, an annotated signed tag
`v0.1.0-alpha.1` marks the landed head; the repository has no remote, so nothing is pushed.

## Risks / Trade-offs

- `tiktoken` downloads its encoding on first use; the ETHOS behavior gate already has
  network access on this host and the test skips where the package is absent.
- A future change to the host's Codex limit must update the test constant by hand.
