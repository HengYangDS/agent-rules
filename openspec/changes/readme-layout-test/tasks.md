# Tasks

## 1. README and changelog

- [x] 1.1 Name the convention check in the README's description of the layout test and add a
      `Unreleased` changelog line; done when `ethos lane format --check --json` passes.
      (2026-12-26: README and CHANGELOG edited.)

## 2. Acceptance

- [x] 2.1 Run `mise run check`; the format check and the unit suite pass. (2026-12-26: lane
      format passed; 19 tests OK.)
- [x] 2.2 Run the full proof in the Work Lane under a host admission ticket. (2026-12-26:
      ticket 9708, admitted 16:32:09, released 16:32:33 exit 0; `pass proven`, attestation
      `5b45857a…` on head `5c41622`.)
