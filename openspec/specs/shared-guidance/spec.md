# shared-guidance Specification

## Purpose

Deliver the workstation's canonical shared rules, with the reply form they import expanded in place, to the agent
hosts that cannot expand `@` imports (Codex and Hermes), so every agent reads one source of truth.

## Requirements

### Requirement: Canonical source in agent-rules

The shared guidance MUST be read from `~/projects/agent-rules/rules/AGENTS.md` under the caller's home directory,
and a source that is missing, not a regular file, not owned by the caller, writable by group or others, empty or
larger than 65,536 bytes MUST be refused.

#### Scenario: guidance is delivered from agent-rules

- **WHEN** the caller's home holds `projects/agent-rules/rules/AGENTS.md`
- **THEN** the delivered guidance contains that file's text

#### Scenario: a missing or unsafe source is refused

- **WHEN** `projects/agent-rules/rules/AGENTS.md` is missing or is writable by group or others
- **THEN** the command exits 1, prints `Canonical workstation guidance could not be loaded.` on standard error, and
  prints nothing on standard output

### Requirement: One-level import expansion

Each line of the guidance file of the form `@/absolute/path` or `@~/path` MUST be replaced in place
by the imported file's contents, one level deep. The caller's home directory and each import target
MUST be resolved, and a target that resolves outside the caller's home directory, including one
that escapes through `..` or a symlinked directory, MUST be refused. The expanded text MUST stay
within 65,536 bytes.

#### Scenario: the reply form is expanded in place

- **WHEN** `rules/AGENTS.md` contains an `@` line naming a path inside the caller's home directory
- **THEN** the delivered guidance contains the imported file's text and not the `@` line

#### Scenario: a home-relative import is expanded under the caller's home

- **WHEN** `rules/AGENTS.md` imports `@~/projects/example/file.md`
- **THEN** the imported file is read from the caller's home directory and its text replaces the `@` line

#### Scenario: an import outside home is refused

- **WHEN** the guidance file imports a path outside the caller's home directory, directly, through
  `..`, or through a symlinked directory
- **THEN** the command exits 1 with the refusal message and delivers no guidance

### Requirement: Codex hook delivery mode

`--plain` MUST print the JSON object `{"hookSpecificOutput": {"hookEventName": <event>, "additionalContext": <body>}}`,
naming the event from stdin, or `SessionStart` when stdin carries none. `--imports-only` MUST list only the imported
files and not the guidance body.

#### Scenario: --plain names the hook event

- **WHEN** the script runs with `--plain` and stdin carries a `SubagentStart` event
- **THEN** the output is a JSON object whose `hookSpecificOutput.hookEventName` is `SubagentStart` and whose
  `additionalContext` contains the expanded guidance

#### Scenario: --imports-only lists only the imports

- **WHEN** the script runs with `--imports-only`
- **THEN** the output names each imported file with its source path and does not contain the guidance body

### Requirement: Hermes once-per-conversation delivery

The default mode MUST print `{"context": <text>}` only when the conversation history on stdin does not already hold
that text verbatim, and nothing otherwise.

#### Scenario: Hermes is sent the guidance once

- **WHEN** the default mode runs and the conversation history on stdin already holds the delivered context verbatim
- **THEN** the script prints nothing and exits 0
