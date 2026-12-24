# shared-guidance Specification

## MODIFIED Requirements

### Requirement: All global rule documents live in agent-rules

The workstation's shared rule documents — `AGENTS.md`, the reply form, the record convention, the
repository-family layout rules and the Claude harness rules — MUST live under
`~/projects/agent-rules/rules/`. Host entry files and historical paths MUST point at those files
and MUST NOT hold a second copy, except the block that `symphron install` generates between its
`symphron:reply-form` markers. `rules/convention.md` MUST equal the output of `symphron convention`.

#### Scenario: the shared rules import the repository reply form

- **WHEN** `rules/AGENTS.md` names its reply-form import
- **THEN** the target is `~/projects/agent-rules/rules/reply-form.md` and exists in the repository

#### Scenario: the shared rules import the repository layout

- **WHEN** `rules/AGENTS.md` names its repository-layout import
- **THEN** the target is `~/projects/agent-rules/rules/repository-layout.md` and exists in the
  repository

#### Scenario: the projects family entry points to the repository

- **WHEN** a reader opens `~/projects/AGENTS.md`
- **THEN** it names `~/projects/agent-rules/rules/repository-layout.md` and holds no rule text

#### Scenario: host entries navigate to the repository

- **WHEN** a host entry or the symphron reply-form pointer names a global rule document
- **THEN** it names the repository path under `~/projects/agent-rules/rules/`

#### Scenario: old paths resolve through links

- **WHEN** an existing consumer opens the notes reply-form, notes convention or Claude harness path
- **THEN** the path resolves to the same file in `~/projects/agent-rules/rules/`

#### Scenario: the record convention matches its generator

- **WHEN** `symphron convention` runs with the installed Symphron
- **THEN** its output equals `rules/convention.md`

### Requirement: Guidance fits the delivery limit

The expanded guidance MUST stay within 98,304 bytes. Larger guidance MUST be refused, and the
repository's own rules MUST fit the limit.

#### Scenario: oversized guidance is refused

- **WHEN** the guidance with its imports expanded is larger than 98,304 bytes
- **THEN** the command exits 1 with the refusal message and delivers no guidance

#### Scenario: the repository's rules fit the limit

- **WHEN** the repository's `AGENTS.md`, reply form and repository layout are delivered from a home
  directory
- **THEN** the command exits 0 and the output contains the reply form and the layout rules

## ADDED Requirements

### Requirement: One shared delivery program

The guidance delivery program MUST live at `~/projects/agent-rules/rules/shared-guidance.py` and be
linked as `~/.local/libexec/agent/shared-guidance.py`. Every host hook that cannot expand `@`
imports MUST call that one link, and the link MUST resolve to the repository file.

#### Scenario: both hosts call the shared link

- **WHEN** Codex runs its SessionStart or SubagentStart hook, or Hermes runs its `pre_llm_call`
  hook
- **THEN** the command names `~/.local/libexec/agent/shared-guidance.py`, which resolves to
  `~/projects/agent-rules/rules/shared-guidance.py`
