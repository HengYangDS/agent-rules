# shared-guidance Specification

## ADDED Requirements

### Requirement: All global rule documents live in agent-rules

The workstation's shared rule documents — `AGENTS.md`, the reply form, the record convention and
the Claude harness rules — MUST live under `~/projects/agent-rules/rules/`. Host entry files and
historical paths MUST point at those files and MUST NOT hold a second copy, except the block that
`symphron install` generates between its `symphron:reply-form` markers. `rules/convention.md` MUST
equal the output of `symphron convention`.

#### Scenario: the shared rules import the repository reply form

- **WHEN** `rules/AGENTS.md` names its reply-form import
- **THEN** the target is `~/projects/agent-rules/rules/reply-form.md` and exists in the repository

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

The expanded guidance MUST stay within 65,536 bytes. Larger guidance MUST be refused, and the
repository's own rules MUST fit the limit.

#### Scenario: oversized guidance is refused

- **WHEN** the guidance with its imports expanded is larger than 65,536 bytes
- **THEN** the command exits 1 with the refusal message and delivers no guidance

#### Scenario: the repository's rules fit the limit

- **WHEN** the repository's `AGENTS.md` and `reply-form.md` are delivered from a home directory
- **THEN** the command exits 0 and the output contains the reply form

## MODIFIED Requirements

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
