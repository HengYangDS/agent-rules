## 1. Publication binding

- [x] 1.1 Declare the `github` publication peer and the protected refs in `.ethos/release.toml`
      and record the change under `Unreleased` in `CHANGELOG.md`; done when
      `ethos lane format --check --json` passes.
- [x] 1.2 Add the MIT `LICENSE`, declare `license = "MIT"` in `pyproject.toml`, link it from
      `README.md`, and update the README remote sentence; done when
      `ethos lane format --check --json` passes.
- [x] 1.3 Check the repository; done when `mise run check` passes and the proof readiness check
      reports pass with no required gap.

## 2. Verification

- [x] 2.1 Check proof readiness on the lane head; done when the readiness check reports pass
      with no required gap.

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout, publication of `main` and `dev` to `github`, GitHub default branch and protection
settings, and the Lane's retirement.
