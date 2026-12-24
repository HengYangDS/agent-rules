# Design

## Context

The owner asked the `memory-ops` session to land two clauses it had found in Hermes `USER.md`.
That session sent the exact texts, placement and a trim set; the expanded guidance must stay at or
below 65,536 bytes, the limit enforced by `rules/hermes-shared-guidance.py`.

## Goals / Non-Goals

**Goals:** both clauses present in `rules/AGENTS.md` where they extend the adjoining rule, the
expanded guidance within the limit, every trim meaning-preserving.

**Non-Goals:** rewriting other rules; moving the rules to another file.

## Decisions

- Clause placement follows `memory-ops`: the host-configuration bullet before the version policy,
  the computer-use sentence at the end of the design-principles paragraph.
- Trims come from `memory-ops`'s verified set; each old string matched once.

## Risks / Trade-offs

- The headroom after the change is 41 bytes; a further addition will need another trim.
