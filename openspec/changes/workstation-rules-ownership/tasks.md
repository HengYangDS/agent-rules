# Tasks

## 1. Ownership and delivery

- [x] 1.1 Add `rules/repository-layout.md` from `~/projects/AGENTS.md`, import it from
      `rules/AGENTS.md` and replace the sentence that points at `~/projects/AGENTS.md`; the old
      path becomes a one-line pointer.
- [x] 1.2 Rename `rules/hermes-shared-guidance.py` and its test to `rules/shared-guidance.py` and
      `rules/test_shared_guidance.py`; update the module docstring, `.ethos/profile.toml` screen
      module and README references.
- [x] 1.3 Raise `MAX_BYTES` to 98,304 and update the delivery-limit tests, the shared-guidance
      spec and the README.
- [x] 1.4 Update `rules/test_global_rules_layout.py` for the five rule documents and the two
      imports.
- [x] 1.5 Run `mise run check`; format check and unit suite pass.

## 2. Acceptance

- [ ] 2.1 Run the full proof in the Work Lane under a host admission ticket.

## Workflow follow-up

- After landing and closeout: link `~/.local/libexec/agent/shared-guidance.py` to
  `~/projects/agent-rules/rules/shared-guidance.py`, remove the old
  `~/.local/libexec/agent/hermes-shared-guidance.py` link, update `~/.codex/hooks.json` (SessionStart
  and SubagentStart), `~/.hermes/config.yaml` (`pre_llm_call` and `hooks.output_spill.max_chars`),
  `~/.codex/AGENTS.md` and `~/projects/AGENTS.md`; run both hosts' hook commands and read the
  delivered body.
- Archive the Change, pass the full proof at the archived head, then land, closeout and bootstrap
  the accepted root.
