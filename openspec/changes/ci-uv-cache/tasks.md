## 1. CI cache fix

- [x] 1.1 Add the `Warm the locked uv cache` step to `.github/workflows/ci.yml` and record the
      fix under `Unreleased` in `CHANGELOG.md`; done when `ethos lane format --check --json`
      passes.

## 2. Verification

- [x] 2.1 Check the repository; done when `mise run check` passes and the proof readiness check
      reports pass with no required gap.

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout, publication of `main` and `dev` to `github`, checking the GitHub Actions run, and the
Lane's retirement.
