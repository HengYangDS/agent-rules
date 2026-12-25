# shared-guidance Specification

## ADDED Requirements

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
