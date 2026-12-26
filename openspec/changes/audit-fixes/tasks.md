# Tasks

## 1. Convention test

- [x] 1.1 Add a layout test that compares `rules/convention.md` with `symphron convention` stdout
      and skips when `symphron` is not on `PATH`; done when editing `rules/convention.md` makes it
      fail. (2026-12-26: appending one byte to `rules/convention.md` fails
      `test_the_record_convention_matches_its_generator`; restored.)

## 2. Limit and return value

- [x] 2.1 Derive the oversized guidance input in `test_shared_guidance.py` from `MAX_BYTES + 1`,
      and make the README name the delivery limit without repeating the number; done when
      `MAX_BYTES` appears once in code and the README carries no literal limit. (2026-12-26:
      `grep` finds `98304` only at `rules/shared-guidance.py:32`.)
- [x] 2.2 Make `read_guidance` return only the expanded text and drop the `imports` assertion;
      done when `mise run check` passes. (2026-12-26: 19 tests OK.)

## 3. Housekeeping

- [x] 3.1 Record the fixes under `Unreleased` in `CHANGELOG.md`; done when
      `ethos lane format --check --json` passes. (2026-12-26: format applied, check passes.)

## 4. Acceptance

- [x] 4.1 Run `mise run check`; the format check and the unit suite pass. (2026-12-26: lane
      format passed; 19 tests OK.)
- [x] 4.2 Run the full proof in the Work Lane under a host admission ticket. (2026-12-26:
      ticket 8829, admitted 15:29:27, released 15:29:54 exit 0; `pass proven`, attestation
      `f33b5d91…` on head `0c8b97f`.)
