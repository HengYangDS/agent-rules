# Tasks

## 1. Repository content

- [ ] 1.1 Add `rules/AGENTS.md` copied verbatim from the notes working tree; verify `cmp` against the source
      succeeds and the file still states host admission rules 1–10.
- [ ] 1.2 Add `rules/hermes-shared-guidance.py` with every `rules/AGENTS.md` source path at
      `~/projects/agent-rules/rules/AGENTS.md`; verify no `agentic-workstation-notes/rules` remains in the file.
- [ ] 1.3 Add `rules/test_hermes_shared_guidance.py` whose throwaway home is `projects/agent-rules/rules`; verify
      `python3.14 -I -m unittest discover -s rules -p 'test_*.py'` passes.
- [ ] 1.4 Write `README.md` (scope, source, checks) and the formatting and test tasks; verify `mise run check`
      passes in the lane.

## 2. Readers in the home directory

- [ ] 2.1 Repoint `~/.local/libexec/agent/hermes-shared-guidance.py` to `rules/hermes-shared-guidance.py` here; verify
      `readlink` shows the new target and `hermes-shared-guidance.py --plain` with the real HOME delivers the expanded
      rules.
- [ ] 2.2 Update `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.config/symphron/reply-form.md` and
      `~/.claude/claude-harness.md` to the new path; verify each read-back names
      `~/projects/agent-rules/rules/AGENTS.md` and the Claude import line resolves to this file.

## 3. Notes readers and removal

- [ ] 3.1 Point `libexec/queue-ticket.py` and `libexec/ethos-step.py` at `~/projects/agent-rules/rules/AGENTS.md`;
      verify `python3.14 -I libexec/queue-ticket.py --memory-check` reads rule 9's bounds and both unit suites pass.
- [ ] 3.2 Remove `rules/` from `agentic-workstation-notes`, drop `rules` from `justfile` and update `README.md` and
      comments that cite `rules/AGENTS.md`; verify `just check` passes and no reference to `agentic-workstation-notes/rules`
      remains in either repository outside history.

## 4. Acceptance

- [ ] 4.1 In `agentic-workstation-notes`, run `just check`; in `agent-rules`, run `mise run check`; both exit 0.
- [ ] 4.2 Compare `hermes-shared-guidance.py --plain` output with the expanded source (body up to its final
      section); they match.
