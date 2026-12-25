# shared-guidance Specification

## Purpose

Deliver the workstation's canonical shared rules, with the reply form they import expanded in place, to the agent
hosts that cannot expand `@` imports (Codex and Hermes), so every agent reads one source of truth.

## Requirements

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

### Requirement: One-level import expansion

Each line of the guidance file of the form `@/absolute/path` or `@~/path` MUST be replaced in place
by the imported file's contents, one level deep. The caller's home directory and the import target
MUST be resolved, links included, and a target that resolves outside the home directory MUST be
refused.

#### Scenario: the reply form is expanded in place

- **WHEN** `rules/AGENTS.md` contains an `@` line naming a path inside the caller's home directory
- **THEN** the delivered guidance contains the imported file's text and not the `@` line

#### Scenario: a home-relative import is expanded under the caller's home

- **WHEN** `rules/AGENTS.md` imports `@~/projects/example/file.md`
- **THEN** the imported file is read from the caller's home directory and its text replaces the `@` line

#### Scenario: a link inside home is followed

- **WHEN** the home directory is itself a symbolic link, or an import names a link to a file inside home
- **THEN** the imported file's text is delivered

#### Scenario: an import outside home is refused

- **WHEN** the guidance file imports a path outside the caller's home directory, directly, through
  `..`, or through a symlinked directory
- **THEN** the command exits 1 with the refusal message and delivers no guidance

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

### Requirement: One shared delivery program

The guidance delivery program MUST live at `~/projects/agent-rules/rules/shared-guidance.py` and be
linked as `~/.local/libexec/agent/shared-guidance.py`. Every host hook that cannot expand `@`
imports MUST call that one link, and the link MUST resolve to the repository file.

#### Scenario: both hosts call the shared link

- **WHEN** Codex runs its SessionStart or SubagentStart hook, or Hermes runs its `pre_llm_call`
  hook
- **THEN** the command names `~/.local/libexec/agent/shared-guidance.py`, which resolves to
  `~/projects/agent-rules/rules/shared-guidance.py`

### Requirement: Codex hook delivery output

`--plain` MUST print the JSON object `{"hookSpecificOutput": {"hookEventName": <event>, "additionalContext": <body>}}`,
naming the event from stdin, or `SessionStart` when stdin carries none.

#### Scenario: --plain names the hook event

- **WHEN** the script runs with `--plain` and stdin carries a `SubagentStart` event
- **THEN** the output is a JSON object whose `hookSpecificOutput.hookEventName` is `SubagentStart` and whose
  `additionalContext` contains the expanded guidance

### Requirement: Delivery tests exercise the host stdin path and named guards

The delivery suite MUST drive the real script with a hook payload on stdin for both delivery modes,
and MUST fail when any named refusal guard is removed: the non-regular-file guard, the home-boundary
guard, the limit stated by the spec and the closed rule-document set.

#### Scenario: the stdin payload path is tested in both modes

- **WHEN** the suite runs the script as a subprocess with a payload on stdin
- **THEN** default mode suppresses the repeated context when the history holds it, and `--plain`
  echoes the `SubagentStart` event

#### Scenario: the non-regular-file guard is tested

- **WHEN** the guidance file reports a FIFO mode from `os.fstat`
- **THEN** the command exits 1 with the refusal message

#### Scenario: the spec limit is read from the main spec

- **WHEN** the suite reads the limit from the main spec
- **THEN** the main spec states the limit, and any active delta that states a limit equals
  `MAX_BYTES`

#### Scenario: the rule-document set is closed recursively

- **WHEN** a Markdown file exists anywhere under `rules/` outside the five declared documents
- **THEN** the layout test fails
