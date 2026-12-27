## 1. Pin and runtime

- [x] 1.1 Move `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.3.0-beta.1 to
      0.3.0-beta.2 and regenerate `.config/mise/mise.lock` with native `mise lock`; done when the
      lock holds 0.3.0-beta.2 for macos-arm64 with the checksum equal to the release's
      `SHA256SUMS` and `mise lock --check --json` reports no problem. (2026-12-27: `mise lock`
      wrote `lockfile_version = 5`; the checksum is `a0915db4…`, equal to the release's
      `SHA256SUMS`; `mise lock --check --json` reported no problem on 3 targets.)
- [x] 1.2 Rebind the repository runtime to 0.3.0-beta.2 with `ethos hook install` and record the
      rollback digest; done when `ethos status --json` reports 0.3.0-beta.2 with no required gap.
      (2026-12-27: `ethos hook install --runtime <0.3.0-beta.2 runtime path> --reason …` selected
      digest `674f379f…` (source commit `86314cde`) and wrote the successor receipt
      `.git/ethos/receipts/runtime-selection/0.3.0-beta.1.json`; `ethos status --json` reports
      pass.)
- [x] 1.3 Record the move under `Unreleased` in `CHANGELOG.md`; done when
      `ethos lane format --check --json` passes. (2026-12-27: the `Unreleased` `Changed` entry
      names the pin and the runtime rebind; format passed.)

## 2. Verification

- [x] 2.1 Check the repository on 0.3.0-beta.2; done when `mise run check` passes and
      `ethos prove --readiness --execute` passes. (2026-12-27 on commit `295fc94`:
      `mise run check` passed: lane format passed and 20 rules tests OK; readiness passed with no
      gap.)

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
and the Lane's retirement.
