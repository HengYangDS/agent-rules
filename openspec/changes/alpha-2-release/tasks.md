## 1. Release entry

- [x] 1.1 Move `VERSION` and `pyproject.toml` to `0.1.0-alpha.2`, refresh `uv.lock`, and move the
      `Unreleased` notes in `CHANGELOG.md` into `## [0.1.0-alpha.2] - 2026-12-29`; done when
      `mise run check` and `openspec validate --all --strict` pass.
- [x] 1.2 Check proof readiness on the lane head; done when the readiness check reports pass
      with no required gap.

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
closeout, `ethos land --release` creating `v0.1.0-alpha.2`, publishing the tag to `github`, and
the Lane's retirement.
