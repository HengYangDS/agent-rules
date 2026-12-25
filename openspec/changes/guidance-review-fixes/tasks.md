# Tasks

## 1. Delivery tests

- [x] 1.1 Add subprocess stdin cases for default mode and `--plain` that feed JSON through the real
      script; the suite fails when `read_payload()` returns `{}`.
- [x] 1.2 Replace the FIFO non-regular-file case with an `os.fstat` mock returning a FIFO mode on
      the real guidance file; the suite fails when the `S_ISREG` guard is removed.
- [x] 1.3 Create the outside-home file in the refusal test so the failure is the home guard.

## 2. Limit and layout tests

- [x] 2.1 Always parse `openspec/specs/shared-guidance/spec.md` for the limit and check any active
      delta that states one; fail when the main spec states none.
- [x] 2.2 Walk `rules/` recursively for Markdown and require the five declared names to be regular
      files.

## 3. Housekeeping

- [x] 3.1 Record the test fixes in `CHANGELOG.md` and add the spec delta (limits and guard
      coverage stated as requirements).

## 4. Acceptance

- [x] 4.1 Run `mise run check`; the format check and the unit suite pass.
- [ ] 4.2 Run the full proof in the Work Lane under a host admission ticket.
