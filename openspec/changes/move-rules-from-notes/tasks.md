# Tasks

## 1. Repository content

- [x] 1.1 Add `rules/AGENTS.md` copied verbatim from the notes working tree; `cmp` succeeds and host admission rules
      1–10 are present.
- [x] 1.2 Add `rules/hermes-shared-guidance.py` with every source path at `~/projects/agent-rules/rules/AGENTS.md`;
      no `agentic-workstation-notes/rules` remains in it.
- [x] 1.3 Add `rules/test_hermes_shared_guidance.py` with the throwaway home at `projects/agent-rules/rules` and an
      in-process test exercising the module; `python3.14 -I -m unittest discover -s rules -p 'test_*.py'` runs 5
      tests OK and the isolated Ruff floor reports no findings.
- [x] 1.4 Write `README.md`, the check and test tasks in `.config/mise/config.toml` and the prettier carrier
      `.config/checks/prettier/prettier.toml`; `mise run check` exits 0.
- [x] 1.5 Declare the static and behavior proof gates in `.ethos/profile.toml` with the locked `pyproject.toml` and
      `uv.lock`, and pin Python, uv and ETHOS in mise with `mise.lock`; `mise run check` exits 0 and
      `ethos status --json` reports `pass` and `ready`.
- [x] 1.6 Raise the document length ceiling for `rules/AGENTS.md` to 1000 nonblank lines in `.ethos/rules.toml` with
      its reason; `ethos status --json` reports no length gap.

## Workflow follow-up

The home-directory readers and `agentic-workstation-notes` follow after this Change lands on `dev`, so the
canonical path exists when they point at it.

- Repoint `~/.local/libexec/agent/hermes-shared-guidance.py` to this repository's `rules/hermes-shared-guidance.py`;
  verify `readlink` and `hermes-shared-guidance.py --plain` with the real HOME.
- Update `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.config/symphron/reply-form.md` and
  `~/.claude/claude-harness.md` to `~/projects/agent-rules/rules/AGENTS.md`; verify each read-back.
- In `agentic-workstation-notes`, point `libexec/queue-ticket.py` and `libexec/ethos-step.py` at
  `~/projects/agent-rules/rules/AGENTS.md`, remove `rules/` and its test-loop entry, and update the `justfile` and
  `README.md` entries and comments that cite `rules/AGENTS.md`; verify `just check` and
  `queue-ticket.py --memory-check`.
