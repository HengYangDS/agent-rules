# Tasks

## 1. Pin and runtime

- [x] 1.1 Move `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.3.0-beta.3 to
      0.3.0-beta.4 and regenerate `.config/mise/mise.lock` with native `mise lock`; done when the
      lock holds 0.3.0-beta.4 with the checksum equal to the release's declaration and
      `mise lock --check --json` reports no problem. (2027-01-02: `mise lock` wrote the
      0.3.0-beta.4 entry with checksum `47e36fd6…`, equal to the release's `ethos-0.3.0-beta.4.mise.toml`;
      `mise lock --check --json` reported no problem.)
- [x] 1.2 Rebind the repository runtime to 0.3.0-beta.4 with `ethos hook install` and record the
      rollback digest; done when `ethos status --json` reports 0.3.0-beta.4 with no required gap.
      (2027-01-02: `ethos hook install --runtime <0.3.0-beta.4 runtime path> --reason …` selected
      digest `c702b6cd…` (source commit `79956143`) and wrote the successor receipt; the runtime
      `CURRENT` reads `c702b6cd…`; `ethos --version` reports 0.3.0-beta.4; `ethos status --json`
      reported pass ready with runtime product_version 0.3.0-beta.4 and no required gap.)
- [x] 1.3 Record the move under `Unreleased` in `CHANGELOG.md`; done when the repository's format
      check passes. (2027-01-02: the `Unreleased` `Changed` entry names the pin and the runtime
      rebind; `ethos lane format --check --json` passed.)

## 2. Verification

- [x] 2.1 Check the repository on 0.3.0-beta.4; done when `mise run check` passes and
      `ethos prove --readiness --execute` passes. (2027-01-02 on commit `b5e7dbe`: `mise run check`
      passed (20 tests) and `ethos prove --readiness --execute` reported pass with no required gap.)

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout, publication of `main` and `dev` to `github`, checking the GitHub Actions run, and the
Lane's retirement.
