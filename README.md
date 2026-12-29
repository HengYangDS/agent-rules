# agent-rules

The shared workstation rules that every agent on this host loads, and the script that delivers them to Codex and
Hermes. Claude Code imports them directly through its entry file.

## Reading order

- [rules/AGENTS.md](rules/AGENTS.md): the rules themselves — 信、达、雅 and its definition, the shared execution rules,
  the host-admission rules, the Semble scope and the compact instructions. It imports the owner's reply form from
  `rules/reply-form.md` and the repository-family layout rules from `rules/repository-layout.md` by two `@` lines.
- [rules/reply-form.md](rules/reply-form.md): how every agent writes to the owner. `rules/AGENTS.md` imports it, so it
  reaches Claude Code, Codex and Hermes alike.
- [rules/repository-layout.md](rules/repository-layout.md): the Local Repository Families rules for source,
  workspaces, output and ownership. `rules/AGENTS.md` imports it; `~/projects/AGENTS.md` is a pointer to it.
- [rules/convention.md](rules/convention.md): the output of `symphron convention`, imported by the Claude Code entry.
  Do not edit it by hand; write the command's output here again when the convention changes. `symphron install` writes
  the same text into the Codex and Hermes entries itself.
- [rules/claude-harness.md](rules/claude-harness.md): the rules for Claude Code alone, imported by its entry.
- [rules/shared-guidance.py](rules/shared-guidance.py): reads `rules/AGENTS.md` under the caller's home
  directory, expands its `@` imports one level deep, and delivers the result to the agent hosts that cannot expand
  imports. Codex runs it with `--plain` on SessionStart and SubagentStart; Hermes runs it with no argument from its
  `pre_llm_call` hook and receives the text once per conversation. It is linked into
  `~/.local/libexec/agent/shared-guidance.py`.
- [rules/test_shared_guidance.py](rules/test_shared_guidance.py): the script's unit suite against a
  throwaway home directory. It also refuses rules that have outgrown the delivery limit (`MAX_BYTES`) and
  measures the `--plain` body against Codex's token limit.
- [rules/test_global_rules_layout.py](rules/test_global_rules_layout.py): checks that the rules directory holds
  exactly the five rule documents, that `rules/AGENTS.md` imports the reply form and the repository layout from
  this repository, and that `rules/convention.md` equals `symphron convention` output.

The host entries `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.hermes/SOUL.md`, `~/.config/symphron/reply-form.md`
and `~/projects/AGENTS.md` point to these files. The only rule text they hold is the block that `symphron install` generates.

This repository owns every workstation global rule document and its ETHOS pin, profile and
change records. Record data, the owner's words and host scripts stay in the sibling repository
`~/projects/agentic-workstation-notes`.

## Checks

`mise run check` runs ETHOS's format check and the unit suite in the locked uv environment; `mise run test` runs
the suite alone there; `mise run fix` applies the formatting in a Work Lane.
`python3.14 -I -m unittest discover -s rules -p 'test_*.py'` from the repository root is the suite itself without
the dev group. The delivery suite measures the `--plain` body against Codex's `additionalContextLimit` of 16,411
`o200k_base` tokens; the mise tasks always run that check, and the bare command skips it when `tiktoken` is not
installed.

This repository is public on GitHub at `HengYangDS/agent-rules`. GitHub Actions runs ETHOS's
full proof on `macos-latest` from `.github/workflows/ci.yml` for pushes to `dev`, `main` and `v*`
tags, pull requests to `dev` and `main`, and manual dispatch.

## License

MIT, as [LICENSE](LICENSE) grants it.
