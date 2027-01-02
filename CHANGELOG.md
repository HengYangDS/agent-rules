# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Run ETHOS's full proof on GitHub Actions in `.github/workflows/ci.yml` on `macos-latest`,
  declare the `github` peer's `ci_cd` capability and `ci_surface`, and state the CI in the
  README; the paradigm's pipeline proof gap closes.

### Changed

- Lock ETHOS `0.3.0-beta.4` instead of `0.3.0-beta.3` and rebind the hook runtime to it. No
  specification requirement changes (`skip_specs`).
- Refresh `uv.lock` to the latest admitted releases: coverage 7.18.0 to 7.18.1 and regex
  2026.12.23 to 2026.12.31.
- Pin the CI's mise CLI to `2027.1.0` in `.github/workflows/ci.yml` (latest stable mise).

### Fixed

- Warm the locked uv cache in `.github/workflows/ci.yml` before the proof step, so the
  `behavior` gate's offline `uv sync` finds the locked wheels on a fresh GitHub runner.

## [0.1.0-alpha.2] - 2026-12-29

### Changed

- Declare the GitHub peer as `public_distribution` and name the repository as public in the
  README, matching the repository's public visibility.
- Lock ETHOS `0.3.0-beta.3` instead of `0.3.0-beta.2` and rebind the hook runtime to it. No
  specification requirement changes (`skip_specs`).
- Add the MIT `LICENSE` and declare it in `pyproject.toml` and the README, as the ETHOS license
  grant requires once a publication peer and a release tag exist; name the GitHub remote in the
  README.
- Declare the `github` publication peer and the protected refs (`main`, `dev`, `v*`) in
  `.ethos/release.toml`, so ETHOS admits publishing to the private GitHub repository.
- Declare the `accepted_ff` release mirror in `.ethos/release.toml`, so `main` mirrors `dev`
  and accepted closeout creates the missing `main` branch.
- Lock ETHOS `0.3.0-beta.2` instead of `0.3.0-beta.1` and rebind the hook runtime to it. No requirement of a
  specification changes (`skip_specs`).
- State in the README that the `mise` tasks run the suite in the locked uv environment, so the token check always
  runs there, and the bare `python3.14 -I` command skips it without `tiktoken`.
- Run the `mise` `check` and `test` tasks through `uv run --quiet --frozen python` so the delivery
  suite measures the `--plain` body against Codex's token limit instead of skipping; extract the
  rule-file copy loop into one test helper.

## [0.1.0-alpha.1] - 2026-12-27

### Added

- Add `exclude-newer = "24 hours"` to `[tool.uv]` and `tiktoken` to the dev dependency group; a delivery-suite
  test measures the `--plain` body against Codex's 16,411-token `additionalContextLimit` and skips when
  `tiktoken` is missing.
- Record in the README that the repository has no remote, so the ETHOS paradigm's pipeline proof gap is
  accepted.

### Changed

- Name the convention check in the README's description of the layout test.
- Add a layout test that compares `rules/convention.md` with `symphron convention` output (skipped when the command is missing); derive the oversized-guidance test input from `MAX_BYTES`; drop the caller-less `imports` return of `read_guidance`; stop repeating the delivery limit in the README.
- Lock ETHOS `0.3.0-beta.1` instead of `0.2.0` and converge the hook runtime to it;
  `openspec/config.yaml` gains the paradigm's shared design rule on derived measures and protected
  outcomes, and `uv.lock` moves pygments to 2.21.1. No requirement of a specification changes
  (`skip_specs`).
- State the delivery limit once: the shared-guidance spec now says 98,304 bytes like the program, and a test fails when the two disagree.
- Remove the caller-less `--imports-only` and `--hook-event` modes; `--plain` reads the hook event from the payload only.
- Read the canonical source path from one constant in `rules/shared-guidance.py` and accept the caller's home as a parameter.
- Accept every hook payload field spelling in one adapter and test each one; cover the non-regular-file and foreign-owner refusals.
- Make the layout test compare the `rules/` directory with the five declared documents, and assert `VERSION` and `pyproject.toml` declare the same version.
- Drive the real delivery script through stdin for both modes in the tests, mock a FIFO mode for the non-regular-file refusal, create the outside-home file the refusal test names, read the spec limit from the main spec, and walk `rules/` recursively for the closed document set. The `~/.codex/hooks.json` `additionalContextLimit` of 16,411 tokens stays: the delivered body measures 15,996 `o200k_base` tokens.
- Own the repository-family layout rules in `rules/repository-layout.md`, imported by `rules/AGENTS.md`; `~/projects/AGENTS.md` points at it instead of holding a copy.
- Rename the delivery program to `rules/shared-guidance.py` (link `~/.local/libexec/agent/shared-guidance.py`) and point the Codex and Hermes hooks at it.
- Raise the delivery limit to 98,304 bytes and align Hermes `hooks.output_spill.max_chars` with it.
- Own every workstation global rule document in `rules/`: move the reply form, record convention and Claude harness rules here and point host entries at them.
- Lock ETHOS `0.2.0` instead of `0.2.0-beta.18`, and converge the hook runtime to it.

### Fixed

- Confine guidance imports to the caller's home after resolving `..` and symlinks, accept `@~/` imports, and cover the size and empty-file refusals with tests.
- Refuse a symlink loop with one line instead of a traceback on Python 3.9, print home-relative import paths when HOME is a symlink, and test that the repository's own rules fit the delivery limit.
