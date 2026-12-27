# Tasks

## 1. README and changelog

- [x] 1.1 State in the README that the mise tasks run the suite in the locked uv environment and the bare command skips the token test without `tiktoken`; add an `Unreleased` changelog line; done when `ethos lane format --check --json` passes. (2026-12-27: README and CHANGELOG edited.)

## 2. Acceptance

- [x] 2.1 Run `mise run check`; the format check and the unit suite pass. (2026-12-27: format check passed; 20 tests OK.)
- [x] 2.2 Run the full proof in the Work Lane under a host admission ticket. (2026-12-27: ticket 81405, released 12:09:21 exit 0; `pass proven`, attestation `7871946a…` on head `f4db0c9`.)
