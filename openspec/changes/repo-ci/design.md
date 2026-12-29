## Context

`ethos status --json` reports `repository_paradigm_pipeline_proof:.config/ci/` because the
tracked tree holds no Forge pipeline file. The ETHOS paradigm reads GitHub `run` steps in
`.github/workflows/*.yml` and closes the gap when one step runs `ethos prove` with `--execute`
and `--full` and no other argument than `--host` or `--json`. The peer in
`.ethos/release.toml` declares capabilities `repository` and `publication`; the publication
topology accepts `ci_cd` only together with a tracked `ci_surface` path.

## Goals / Non-Goals

**Goals:**

- Run ETHOS's full proof on GitHub Actions for pushes to `dev`, `main` and `v*` tags, pull
  requests to `dev` and `main`, and manual dispatch.
- Declare the `ci_cd` capability and its `ci_surface` so ETHOS observes hosted runs for the
  peer.
- Close the `pipeline-proof` paradigm gap.

**Non-Goals:**

- A `.config/ci/` CUE model: the paradigm requires one only when a repository runs CI on more
  than one Forge, and this repository has one Forge.
- A separate `mise run check` step: the full proof already runs the repository's declared
  gates.
- Required-status-check branch protection rules: repository settings, not tracked files.

## Decisions

### 1. Workflow shape copied from a proven mise-and-ETHOS pipeline

The workflow mirrors the shape of `data-department-work-guidelines`' GitHub workflow: pinned
action SHAs, `mise install --locked --jobs=1`, a single-command proof step that redirects JSON
output into `build/evidence/ci/verification.json`, and an artifact upload. Every `run` step is
one native command, as the paradigm's inline-shell rule requires. `mise-action` pins mise
`2026.12.21`, the version this host currently installs.

### 2. `macos-latest` only

`.config/mise/config.toml` sets `lockfile_platforms = ["macos-arm64"]`, so the locked install
resolves only on a macOS arm64 runner. GitHub's `macos-latest` is that platform.

### 3. Peer `ci_cd` and `ci_surface`

The peer declares `ci_cd` and `ci_surface = ".github/workflows/ci.yml"`. ETHOS then reads
hosted runs of the head through `gh` in `ethos land` previews and `ethos publish
--observe-hosted`. The repository declares no `[release.rehearsal]`, so the observation is
reported as data and refuses nothing; an unavailable or unauthenticated `gh` reports
`hosted_run_unknown` as data.

## Risks / Trade-offs

- The workflow's first run on GitHub has not been observed; the local proof proves the tracked
  files, not the hosted runner. The owner checks the first run's conclusion on GitHub.
- The workflow step passes `--host`, so it runs the selected gates on the runner without proof
  authority (`proof_attestation_issued: false`); the local `ethos prove --execute --full` issues
  the Attestation. A green CI run is gate evidence, not a repository proof.
- A hosted runner runs at GitHub's speed and quota, and a gate that takes over 20 minutes ends
  the job.
