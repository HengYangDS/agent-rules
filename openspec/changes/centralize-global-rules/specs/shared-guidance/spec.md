# shared-guidance Specification

## ADDED Requirements

### Requirement: All global rule documents live in agent-rules

The workstation's shared rule documents — `AGENTS.md`, the reply form, the record convention and
the Claude harness rules — MUST live under `~/projects/agent-rules/rules/`. Host entry files and
historical paths MUST point at those files; they MUST NOT hold a second copy.

#### Scenario: the shared rules import the repository reply form

- **WHEN** `rules/AGENTS.md` names its reply-form import
- **THEN** the target is `~/projects/agent-rules/rules/reply-form.md` and exists in the repository

#### Scenario: host entries navigate to the repository

- **WHEN** a host entry or the symphron reply-form pointer names a global rule document
- **THEN** it names the repository path under `~/projects/agent-rules/rules/`

#### Scenario: old paths resolve through links

- **WHEN** an existing consumer opens the notes reply-form, notes convention or Claude harness path
- **THEN** the path resolves to the same file in `~/projects/agent-rules/rules/`
