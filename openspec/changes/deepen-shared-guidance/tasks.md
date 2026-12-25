# Tasks

## 1. Delivery program

- [x] 1.1 Replace the four copies of the canonical path in `rules/shared-guidance.py` with one
      `SOURCE` constant, derive both delivery prefixes from it, and accept `home` as a parameter
      with `Path.home()` as default.
- [x] 1.2 Normalize hook event and conversation-history field spellings in one payload adapter;
      keep the refusal message and exit code unchanged.
- [x] 1.3 Remove the `--imports-only` and `--hook-event` modes and their code paths.

## 2. Tests and spec

- [x] 2.1 Cover every accepted hook event and history field spelling, the non-regular-file
      refusal, and in-process calls through the interface with an injected home.
- [x] 2.2 Make `rules/test_global_rules_layout.py` read the `rules/` directory and assert exact
      equality with the declared five documents.
- [x] 2.3 Assert in the suite that the limit stated in `openspec/specs/shared-guidance/spec.md`
      equals `MAX_BYTES`; update the spec delta (limit 98,304, payload fields, no `--imports-only`).

## 3. Housekeeping

- [x] 3.1 Keep `VERSION` as the ETHOS version source and assert it equals `pyproject.toml`'s
      version in the layout test; record the removals and fixes in `CHANGELOG.md` and align
      `README.md` where it names the removed flags or the document list.

## 4. Acceptance

- [x] 4.1 Run `mise run check`; the format check and the unit suite pass.
- [x] 4.2 Run the full proof in the Work Lane under a host admission ticket.
