# Design

## Context

`rules/shared-guidance.py` is the single delivery program for hosts that cannot expand `@` imports
(Codex runs it with `--plain`, Hermes with no argument). The repository's own rules require one
source per fact and a deep interface. The 2026-12-25 review listed seven concrete gaps in this
program, its tests and the shared-guidance spec; this change closes them.

## Goals / Non-Goals

**Goals:**

- One owner for the delivery limit and one for the canonical source path.
- The host payload shapes the program accepts are written down and tested, not guessed.
- The program's interface carries no caller-less mode.
- The rule-document set is closed and checked against the `rules/` directory.
- Tests exercise the program in-process through its interface.
- The two version declarations cannot drift apart.

**Non-Goals:**

- Renaming `rules/shared-guidance.py`: the spec and the host link
  `~/.local/libexec/agent/shared-guidance.py` name this file, and renaming would change host wiring
  outside this repository.
- Moving the OpenSpec tasks policy out of `rules/AGENTS.md`: that bullet is global policy for every
  repository; `openspec/config.yaml` only governs this one, so they are not the same fact.
- Changing the refusal message or exit code: hosts and the spec rely on the exact one-line message.

## Decisions

- **Limit stated once.** `MAX_BYTES` stays the only constant in `rules/shared-guidance.py`. The
  spec states 98,304 bytes; a test reads both and fails when they disagree, so the prose cannot
  drift silently. Alternative: have the spec avoid the number; rejected because the spec is the
  human contract and needs the value.
- **One `SOURCE` constant.** `SOURCE = Path("projects/agent-rules/rules/AGENTS.md")` relative to the
  caller's home; `read_guidance`, `--plain` and the default prefix derive from it. `home` is a
  parameter with `Path.home()` as default, so tests inject a home instead of rewriting the process
  environment. Alternative: keep `Path.home()` calls; rejected because it makes the fake home an
  implicit seam.
- **Payload adapter.** `hook_event(payload)` and `conversation_history(payload)` accept the
  spellings hosts send (`hook_event_name`, `hookEventName`, `event`; `api_content`, `content`) in
  one place; tests cover every accepted spelling. Alternative: keep inline lookups; rejected because
  only one combination was tested.
- **Remove caller-less flags.** `--imports-only` and `--hook-event` have no caller in the repository
  or in `~/.codex/hooks.json` and `~/.hermes/config.yaml` (checked 2026-12-25). `--plain` reads the
  event from the payload and falls back to `SessionStart`. The spec's `--imports-only` scenario is
  removed with the flag.
- **Closed document set.** `test_global_rules_layout.py` reads `rules/*.md` and asserts exact
  equality with the five declared documents, so a new document fails the test until it is declared.
  Alternative: keep the tuple and iterate it; rejected because it cannot fail for a new file.
- **Keep `VERSION` and assert it matches `pyproject.toml`.** ETHOS's repository paradigm requires
  `VERSION` as the version source (`repository_paradigm_version_source:VERSION` refuses a repository
  without it), so deleting it is not available; `pyproject.toml` repeats the value for the build
  tools. The layout test reads both and asserts equality, so a bump that updates one only fails.
  Alternative: delete `VERSION`; rejected because the ETHOS proof refuses the repository without it.

## Risks / Trade-offs

- Removing `--hook-event` changes the program's command line; the only callers in the repository are
  tests and the spec, and the host hooks were checked to pass `--plain` or no argument only.
- The test that asserts the spec number reads the spec text; a rewording of the sentence that keeps
  the number passes, a number change fails.
- The test that asserts `VERSION` equals `pyproject.toml` fails on a bump that updates only one;
  the fix is to update both and re-lock.

## Verification

- `mise run check`: ETHOS format check and the unit suite.
- The suite covers every accepted hook payload spelling, the non-regular-file refusal, the
  in-process interface, the closed document set and the spec limit.
- The full proof runs in the Work Lane under a host admission ticket.
