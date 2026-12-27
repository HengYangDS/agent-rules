## 1. Release mirror binding

- [x] 1.1 Add `.ethos/release.toml` declaring `[release] mirror = "accepted_ff"` and record the
      change under `Unreleased` in `CHANGELOG.md`; done when `ethos lane format --check --json`
      passes.
- [x] 1.2 Check the repository; done when `mise run check` passes and
      `ethos prove --readiness --execute` passes.

## 2. Verification

- [x] 2.1 Check proof readiness on the lane head; done when the readiness check reports pass
      with no required gap.

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout (which creates `main`), and the Lane's retirement.
