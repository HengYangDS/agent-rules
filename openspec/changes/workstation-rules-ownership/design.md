# Design

## Context

This repository is the workstation's rule authority; every agent host on this machine loads its
rules from `rules/`. The 2026-12-23 centralization put four documents here and made the host
entries thin navigators. Two gaps remain.

- The repository-family layout rules live in `~/projects/AGENTS.md`, outside Git and this
  repository; `rules/AGENTS.md` calls it "the common layout" without owning it.
- The delivery program is `rules/hermes-shared-guidance.py` but both Codex and Hermes run it, and
  the expanded body (65,492 bytes) sits 44 bytes under the 65,536-byte limit.

## Goals / Non-Goals

**Goals:**

- Every workstation-wide rule document, including the repository-family layout rules, lives under
  `rules/` in this repository; every host receives the same shared set through one path.
- The delivery limit has real headroom and one declared value shared by the program, the spec and
  the Hermes hook configuration.
- The delivery program is named for what it serves.

**Non-Goals:**

- Rewriting rule text beyond the reference to the layout file and the delivery wording.
- Moving record data, owner words, skills, per-host role definitions or scripts into this
  repository.
- Adding a manifest format, an installer or a new runtime dependency. The shared set stays
  `rules/AGENTS.md` and the files its `@` lines import.

## Decisions

- **Repository personnel owns the family layout.** `~/projects/AGENTS.md` moves to
  `rules/repository-layout.md` and is imported by `rules/AGENTS.md` with one `@` line, so Claude
  Code (native imports) and Codex and Hermes (expanded delivery) all receive it once. The old path
  becomes a one-line pointer, matching the host entries: readers that open `~/projects/AGENTS.md`
  are sent to the repository path. Alternative: keep a directory `AGENTS.md` as a copy or symlink;
  rejected because a copy is a second authority and a symlink plus the imported body would deliver
  the text twice to Codex. A symlink without the import would leave Claude Code and Hermes without
  the rules.
- **One delivered body, one expansion path.** `rules/AGENTS.md` remains the single shared document
  delivered to every host; its `@` imports (`reply-form.md`, `repository-layout.md`) are expanded
  one level deep by `shared-guidance.py` and natively by Claude Code. The shared set is therefore
  the fixed list of imports; no second manifest is added.
- **Raise the limit with its consumer.** The expanded body becomes about 70,170 bytes after the
  layout import. `MAX_BYTES` rises to 98,304 bytes (96 KiB), and Hermes
  `hooks.output_spill.max_chars`, the only consumer that cuts hook context at a fixed size, is set
  to the same value. Alternative: trim the rules to fit 65,536 bytes; rejected because it removes
  the owner's rule text to satisfy an arbitrary number. Alternative: split the body into pieces;
  deferred until the budget is actually crossed because every host consumes one contiguous text.
- **Name the program for its service.** `rules/hermes-shared-guidance.py` becomes
  `rules/shared-guidance.py`; the test becomes `rules/test_shared_guidance.py`; the link
  `~/.local/libexec/agent/shared-guidance.py` points to the repository file; the Codex hooks
  (`~/.codex/hooks.json`) and the Hermes hook (`~/.hermes/config.yaml`) name the new link; the
  Codex entry (`~/.codex/AGENTS.md`) and `.ethos/profile.toml` screen module name the new file.
  The old link is removed so one path names the program.
- **Tests state the contract.** `test_global_rules_layout.py` lists the five rule documents and
  asserts that `rules/AGENTS.md` imports exactly the reply form and the repository layout in
  order. `test_shared_guidance.py` keeps the delivery-limit tests and uses the new script path.

## Risks / Trade-offs

- If a host config still names the old link, guidance delivery fails loudly (the hook prints the
  refusal line); the change updates Codex hooks, Hermes hook, the link and the Codex entry text in
  the same batch and verifies each mode by running the commands.
- The larger delivered body raises the per-conversation context by about 4.7 KB; the limit is a
  ceiling, not a target, and the Hermes spill setting matches it so no truncation happens.
- `~/projects/AGENTS.md` as a pointer means a reader without the pointer's target sees the target
  path only; the path is inside the same home and the delivery body also carries the rules.

## Verification

- `mise run check`: ETHOS format check and the unit suite.
- The script run with `--plain` and with no argument from a throwaway home delivers the layout
  rules and the reply form.
- The real host hooks (`~/.codex/hooks.json` SessionStart command and the Hermes `pre_llm_call`
  command) resolve and print the body.
