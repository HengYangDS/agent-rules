# Design

## Context

The repository holds five global rule documents and one 186-line delivery script,
`rules/shared-guidance.py`, with two test modules. A `/ponytail-audit` pass on 2026-12-26 found no
must-fix defect, one should-fix finding (the untested convention obligation) and two lean nits.
This Change closes all three.

## Goals / Non-Goals

**Goals:**

- The specification scenario "the record convention matches its generator" has a test that fails
  when the file and the generator disagree.
- The delivery limit has one numeric owner in code and specification; tests derive from it and the
  README does not repeat it.
- `read_guidance` returns only what its callers use.

**Non-Goals:**

- Changing delivered behaviour, rule text or host configuration.
- Testing host entry files under `~`: they lie outside this repository.

## Decisions

### 1. Convention test skips when `symphron` is absent

`test_global_rules_layout.py` runs `symphron convention` through `subprocess.run` with a timeout
and compares the stdout with `rules/convention.md`. When `shutil.which("symphron")` finds nothing
the test calls `skipTest`. Alternative: compare through a shell pipeline; rejected because a shell
would hide the exit status and is not portable.

### 2. One numeric owner for the limit

The program constant `MAX_BYTES` and the number in `openspec/specs/shared-guidance/spec.md` stay
the two stated values, tied by `test_the_spec_states_the_program_limit`. The oversized test becomes
`"x" * (MAX_BYTES + 1)`. The README sentence drops the number and names `MAX_BYTES` instead.

### 3. Drop the unused return value

`read_guidance` returns the expanded text alone. The test that asserted the returned import list
keeps its `import_target` and expansion assertions.

## Risks / Trade-offs

- The convention test needs the `symphron` command on `PATH`; where it is missing the test skips
  and does not fail. The check command runs on this host, where it is installed.
- `symphron convention` reads local state and takes a fraction of a second; the suite stays fast.

## Verification

- `mise run check`: the format check and the unit suite.
- Mutation check by hand: editing `rules/convention.md` by one character makes the new test fail.
- The full proof runs in the Work Lane under a host admission ticket.
