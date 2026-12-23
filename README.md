# agent-rules

The shared workstation rules that every agent on this host loads, and the script that delivers them to Codex and
Hermes. Claude Code imports them directly through its entry file.

## Reading order

- [rules/AGENTS.md](rules/AGENTS.md): the rules themselves — 信、达、雅 and its definition, the shared execution rules,
  the host-admission rules, the Semble scope and the compact instructions. It imports the owner's reply form from
  `~/projects/agentic-workstation-notes/intent-and-communication/reply-form.md` by one `@` line.
- [rules/hermes-shared-guidance.py](rules/hermes-shared-guidance.py): reads `rules/AGENTS.md` under the caller's home
  directory, expands its `@` imports one level deep, and delivers the result to the agent hosts that cannot expand
  imports. Codex runs it with `--plain` on SessionStart and SubagentStart; Hermes runs it with no argument from its
  `pre_llm_call` hook and receives the text once per conversation. It is linked into
  `~/.local/libexec/agent/hermes-shared-guidance.py`.
- [rules/test_hermes_shared_guidance.py](rules/test_hermes_shared_guidance.py): the script's unit suite against a
  throwaway home directory.

The reply form, the owner's words and the host scripts stay in the sibling repository
`~/projects/agentic-workstation-notes`. This repository owns the rules under `rules/` and its own
ETHOS pin, profile and change records.

## Checks

`mise run check` runs ETHOS's format check and the unit suite; `mise run test` runs the suite alone; `mise run fix`
applies the formatting in a Work Lane. `python3.14 -I -m unittest discover -s rules -p 'test_*.py'` from the
repository root is the suite itself.
