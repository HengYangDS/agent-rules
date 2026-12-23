# shared-guidance Specification

## MODIFIED Requirements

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
