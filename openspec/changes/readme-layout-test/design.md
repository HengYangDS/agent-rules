# Design

## Context

`audit-fixes` added `test_the_record_convention_matches_its_generator` to
`rules/test_global_rules_layout.py`. The README's one-line description of that test module still
names only the document-set and import checks.

## Goals / Non-Goals

**Goals:**

- The README names every check the layout test makes.

**Non-Goals:**

- Changing any test, script or rule document.

## Decisions

### 1. One sentence in the README

Append the convention comparison to the existing sentence that describes
`rules/test_global_rules_layout.py`, in the same style as the neighbouring entry.

## Risks / Trade-offs

None. Documentation only.
