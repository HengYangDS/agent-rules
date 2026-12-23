# Tasks

## 1. Toolchain pin

- [ ] 1.1 Set `"github:HengYangDS/ethos"` to `0.2.0` in `.config/mise/config.toml` and refresh
      `.config/mise/mise.lock` with `mise lock`; `mise install --locked` succeeds and
      `mise exec --locked -- ethos --version` reports `0.2.0`.
- [ ] 1.2 Run `mise run check` on the new runtime; the format check reports pass and the unit
      suite passes.
- [ ] 1.3 Converge the hook runtime to `0.2.0` with `ethos hook install` and read it back with
      `ethos status --json`; the status reports `0.2.0` with no required gap.

## 2. Acceptance

- [ ] 2.1 Run the full proof in the Work Lane under a host admission ticket; the proof
      Attestation passes on the lane head.
