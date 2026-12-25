# Design

## Context

`deepen-shared-guidance` was landed on 2026-12-25 (`28c78fc`). A fresh-context reviewer compared it
with the base `d7abd15` and reported no must-fix defect and two should-fix and three nit findings,
all in the tests. This Change closes them. The archived design's own minor inaccuracies stay as
written: archived records are history.

## Goals / Non-Goals

**Goals:**

- Every guard the spec names has a test that fails when the guard is removed.
- The suite drives the real script through stdin for both delivery modes.

**Non-Goals:**

- Changing `rules/shared-guidance.py`: the reviewer found its behaviour equal to the old script on
  every path compared.
- Changing `~/.codex/hooks.json`: its `additionalContextLimit: 16411` is a token threshold, and
  the delivered body measures 15,996 tokens in `o200k_base` (measured 2026-12-25 with tiktoken),
  so it fits. Editing the file would change the hook definitions Codex trusts.

## Decisions

- **Subprocess stdin tests.** Add one subprocess case per mode: default mode receives a payload
  whose `conversation_history` already holds the delivered context on stdin and prints nothing;
  `--plain` receives `{"hook_event_name": "SubagentStart"}` on stdin and echoes `SubagentStart`.
  The in-process tests stay for the field-spelling matrix. Alternative: make `run_main` fall back
  to `read_payload()`; rejected because that keeps the stdin reader untested at the process
  boundary the host actually crosses.
- **Mock the fstat for the non-regular file.** An unopened FIFO reads as empty under `O_NONBLOCK`;
  so the FIFO test cannot isolate `S_ISREG`. Return `stat.S_IFIFO | 0o600` with the caller's uid
  from `os.fstat` for the real `AGENTS.md`, which fails if the `S_ISREG` guard is removed.
- **Outside-home file exists.** Create the outside file in a temp directory beside the home, so the
  refusal is the home check rather than `ENOENT`.
- **Spec limit parsing.** Always read `openspec/specs/shared-guidance/spec.md`; additionally check
  each active delta that states `larger than N bytes` states `MAX_BYTES`. Rewordings that drop the
  phrase are caught by requiring the main spec's set to be non-empty.
- **Recursive layout check.** `RULES.rglob("*.md")` plus `is_file()` for each declared name. A file
  in a subdirectory or a symlink fails.

## Risks / Trade-offs

- The subprocess tests add two interpreter starts (~0.1 s each); acceptable.
- The layout test now fails if any `.md` appears in a subdirectory of `rules/`; the repository has
  none and the spec says none may exist.

## Verification

- `mise run check`: the format check and the unit suite.
- Mutation check by hand: with `read_payload()` returning `{}` or the `S_ISREG` guard removed the
  suite fails.
- The full proof runs in the Work Lane under a host admission ticket.
