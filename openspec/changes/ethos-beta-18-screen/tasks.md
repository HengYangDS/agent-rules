# Tasks

## 1. Toolchain pin

- [x] 1.1 Raise `"github:HengYangDS/ethos"` to `0.2.0-beta.18` in `.config/mise/config.toml` and refresh
      `.config/mise/mise.lock` with `mise lock`; `mise install --locked` succeeds and `mise exec -- ethos --version`
      reports `0.2.0-beta.18`.
- [x] 1.2 Run `mise run check` on the new runtime; the format check reports pass and the 5 unit tests pass.

## 2. Screen Surface conformance

- [x] 2.1 Declare `[screen] modules = ["rules/hermes-shared-guidance.py"]` in `.ethos/profile.toml`.
- [x] 2.2 Print the Hermes context and Codex `--plain` JSON documents with `indent=2` in
      `rules/hermes-shared-guidance.py`; `python3.14 -I -m unittest discover -s rules -p 'test_*.py'` passes and
      `ethos status --json` reports no `screen-output` or `structured-logging` gap.

## 3. Acceptance

- [ ] 3.1 Run the full proof in the Work Lane under a host admission ticket; the proof Attestation passes on the
      lane head and reports both declared gates passing.
