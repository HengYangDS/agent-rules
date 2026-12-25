# Proposal

## Why

An independent review of the landed Change `deepen-shared-guidance` (d7abd15..28c78fc) found no
must-fix defect in `rules/shared-guidance.py`, but found that several tests no longer exercise the
guards they name:

- No test feeds a hook payload through stdin any more; every payload test injects the `payload=`
  argument, so replacing `read_payload()` with `{}` leaves the suite green while Codex would report
  `SessionStart` for every event and Hermes would resend the guidance every turn.
- The non-regular-file test uses an unopened FIFO, which reads as empty and is refused by the
  empty-policy guard, so removing the `S_ISREG` check leaves the suite green.
- The outside-home test names `/tmp/elsewhere.md`, which does not exist, so the refusal can come
  from `ENOENT` rather than the home guard.
- The spec-limit test reads the newest active delta when one exists and skips the main spec; an
  active Change that adds a requirement without a limit sentence would make it fail spuriously.
- The layout test globs only top-level `*.md` and no longer checks `is_file()`, so a subdirectory
  file, an `.markdown` file or a symlink would pass.

## What Changes

- Test the stdin payload path end-to-end with the real script for both delivery modes.
- Make the non-regular-file refusal test mock `os.fstat` with a FIFO mode on the real body; make
  the outside-home refusal test create its outside file.
- Assert the spec limit against the main spec and against any active delta that states a limit.
- Make the layout test walk `rules/` recursively and require the five declared names to be regular
  files.
- Record the review's out-of-scope measurement: `~/.codex/hooks.json` sets
  `additionalContextLimit: 16411`; the delivered body measures 15,996 tokens in `o200k_base`
  (tiktoken), so it fits with about 415 tokens of headroom and no host change is made now.

## Breaking Changes

None.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `shared-guidance`: the delivery suite exercises the real stdin payload path, the non-regular-file
  refusal and the home-boundary refusal through the guards they name; the spec limit check reads
  the main spec; the rule-document set check walks the directory recursively.

## Impact

- `rules/test_shared_guidance.py`, `rules/test_global_rules_layout.py`, `CHANGELOG.md` and the
  shared-guidance specification.
