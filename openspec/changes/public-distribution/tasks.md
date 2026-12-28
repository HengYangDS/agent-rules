## 1. Public distribution

- [x] 1.1 Change the `github` peer role in `.ethos/release.toml` to `public_distribution`, update
      the README sentence, and record it under `Unreleased` in `CHANGELOG.md`; done when
      `ethos lane format --check --json` passes.
- [x] 1.2 Check the repository; done when `mise run check` passes and the proof readiness check
      reports pass with no required gap.

## 2. Verification

- [x] 2.1 Check proof readiness on the lane head; done when the readiness check reports pass
      with no required gap.

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout, publication of `main` and `dev` to `github`, and the Lane's retirement.
