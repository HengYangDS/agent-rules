# Design

## Context

See `proposal.md` — Why. `.config/mise/config.toml` pins `"github:HengYangDS/ethos" = "0.2.0-beta.16"` with
`locked = true` and `locked_verify_provenance = true`; `.config/mise/mise.lock` records the version, checksum,
download URL, asset API URL and GitHub attestation provenance for `macos-arm64`. `.ethos/profile.toml` has no
`[screen]` table, which beta.18's profile model accepts (`ScreenPolicy.modules`).
`rules/hermes-shared-guidance.py` prints three JSON documents to standard output through `print(json.dumps(...))`
and one refusal line to standard error through `print(..., file=sys.stderr)`.

## Goals / Non-Goals

**Goals:**

- Stay within the repository's own tooling: refresh the pin and lock through mise, declare the screen module in
  the repository profile, and conform the script's JSON output to the machine document shape.
- Keep the hook wire contracts unchanged: Codex `hookSpecificOutput` and Hermes `context`.

**Non-Goals:**

- Rewriting the script into a command-line program or adopting a presentation framework.
- Adding spec requirements; `.openspec.yaml` sets `skip_specs: true` because no requirement changes.
- Adding a remote or changing the host link `~/.local/libexec/agent/hermes-shared-guidance.py`.

## Decisions

- **Refresh the lock with mise instead of editing it by hand.** The pin changes in `.config/mise/config.toml`;
  `mise lock` writes the matching version, checksum, URL and provenance into `.config/mise/mise.lock`. Alternative:
  hand-editing the lock entry — rejected, the lock is derived from the registry and must keep verified provenance.
- **Declare the script itself as the one screen module.** It is the only tracked module in this repository that
  writes standard output or standard error (its test file is excluded by the language's test convention).
  `[screen] modules = ["rules/hermes-shared-guidance.py"]`. Alternative: a separate presentation module — rejected,
  the host link reads this single file and a second module would name the same boundary twice.
- **Indent the two JSON prints with `indent=2`.** The Screen Surface machine document is one JSON object with two
  spaces of indent and one trailing newline; `print(json.dumps(..., indent=2))` produces it. Compact `json.dumps`
  is reported as `screen-output` even inside a declared module. Alternative: a shared pretty-print helper —
  rejected, two call sites and no second consumer.
- **Keep the refusal line on standard error in the declared module.** The declaration covers both streams of the
  module, so the `structured-logging` gap is resolved by the declaration. Alternative: route the refusal through
  `logging` — rejected, the hook contract asks for one plain line and the script carries no logging configuration.

## Risks / Trade-offs

- [A hook consumer could require single-line JSON on standard output] → both hooks parse JSON as JSON and the unit
  tests read it with `json.loads`; the suite exercises `--plain`, `--imports-only` and the default mode.
- [The pin bump changes the ETHOS that checks and proves this repository] → `mise run check` and the full proof
  both run on `0.2.0-beta.18`; `ethos status --json` must stay `pass` and `ready`.

## Migration Plan

1. Change the pin, run `mise lock` and `mise install --locked`, and confirm `mise exec -- ethos --version` reports
   `0.2.0-beta.18`.
2. Add `[screen] modules` to `.ethos/profile.toml` and indent the two JSON prints in `rules/hermes-shared-guidance.py`.
3. Run the checks and the full proof in the Work Lane, then land through the normal lifecycle. Rollback: revert the
   commit; the previous pin, lock entry and compact JSON return.

## Open Questions

None.
