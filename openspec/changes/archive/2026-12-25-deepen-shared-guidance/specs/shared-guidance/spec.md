# shared-guidance Specification

## MODIFIED Requirements

### Requirement: Canonical source in agent-rules

The shared guidance MUST be read from `~/projects/agent-rules/rules/AGENTS.md` under the caller's home directory,
and a source that is missing, not a regular file, not owned by the caller, writable by group or others, empty or
larger than 98,304 bytes MUST be refused. The limit stated here MUST equal the delivery program's `MAX_BYTES`.

#### Scenario: guidance is delivered from agent-rules

- **WHEN** the caller's home holds `projects/agent-rules/rules/AGENTS.md`
- **THEN** the delivered guidance contains that file's text

#### Scenario: a missing or unsafe source is refused

- **WHEN** `projects/agent-rules/rules/AGENTS.md` is missing or is writable by group or others
- **THEN** the command exits 1, prints `Canonical workstation guidance could not be loaded.` on standard error, and
  prints nothing on standard output

#### Scenario: the spec limit matches the program

- **WHEN** the suite reads the limit stated in this specification and `MAX_BYTES` in
  `rules/shared-guidance.py`
- **THEN** the two numbers are equal

### Requirement: Hermes once-per-conversation delivery

The default mode MUST print `{"context": <text>}` only when the conversation history on stdin does not already hold
that text verbatim, and nothing otherwise.

#### Scenario: Hermes is sent the guidance once

- **WHEN** the default mode runs and the conversation history on stdin already holds the delivered context verbatim
- **THEN** the script prints nothing and exits 0

#### Scenario: every accepted payload spelling is honored

- **WHEN** stdin names the hook event with `hook_event_name`, `hookEventName` or `event`, or carries the
  conversation history in a message's `api_content` or `content` field
- **THEN** the program reads that spelling the same way as the others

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

#### Scenario: an undeclared rule document fails the layout check

- **WHEN** a Markdown file exists under `rules/` that is not one of the five declared documents
- **THEN** the layout test fails

## REMOVED Requirements

### Requirement: Codex hook delivery mode

**Reason**: The `--imports-only` mode had no caller; the remaining `--plain` output is restated as
`Codex hook delivery output`.

**Migration**: Host hooks pass `--plain` or no argument only; no hook passed `--imports-only`.

## ADDED Requirements

### Requirement: Codex hook delivery output

`--plain` MUST print the JSON object `{"hookSpecificOutput": {"hookEventName": <event>, "additionalContext": <body>}}`,
naming the event from stdin, or `SessionStart` when stdin carries none.

#### Scenario: --plain names the hook event

- **WHEN** the script runs with `--plain` and stdin carries a `SubagentStart` event
- **THEN** the output is a JSON object whose `hookSpecificOutput.hookEventName` is `SubagentStart` and whose
  `additionalContext` contains the expanded guidance
