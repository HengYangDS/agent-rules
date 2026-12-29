## 1. GitHub Actions pipeline

- [ ] 1.1 Add `.github/workflows/ci.yml` with one job on `macos-latest` that installs the locked
      supply and runs `ethos prove --host --execute --full --json`; done when
      `ethos lane format --check --json` passes.
- [ ] 1.2 Declare `ci_cd` and `ci_surface = ".github/workflows/ci.yml"` on the `github` peer in
      `.ethos/release.toml`, update the README CI sentence, and record the change under
      `Unreleased` in `CHANGELOG.md`; done when `ethos lane format --check --json` passes.

## 2. Verification

- [ ] 2.1 Check the repository and the paradigm report; done when `mise run check` passes and
      `ethos status --json` reports pass with no `repository_paradigm_pipeline_proof` gap.

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout, publication of `main` and `dev` to `github`, checking the first GitHub Actions run,
and the Lane's retirement.
