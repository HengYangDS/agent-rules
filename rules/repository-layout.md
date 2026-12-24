# Local Repository Families

Apply the shared HOME rules and each repository's current native governance.
Directory placement expresses ownership; it does not replace Git, OpenSpec,
ETHOS, application state or acceptance evidence.

## Source And Workspaces

Resolve `HOME` on the destination. For each user-owned repository:

- `$HOME/projects/<repo>/`: one canonical source checkout.
- `$HOME/projects/<repo>-worktrees/<yyyymmdd>-<task-slug>/`: user-managed
  linked workspaces, created or relocated through native Git operations.

Use lowercase kebab-case for new semantic names. Preserve native long-lived
release, accepted or candidate sibling roles when repository governance
explicitly declares them. Shared responsibilities have consistent homes;
business source trees follow their own product semantics.

## Agent Entry Points

Every agent enters a user-owned repository through its root `AGENTS.md`. Do
not add a `CLAUDE.md` or another agent-specific entry file at a repository
root, including a pointer that only imports `AGENTS.md`; remove an existing one
through the repository's own change workflow. Place a rule with the native
owner of the artifact it governs, such as OpenSpec artifact rules in
`openspec/config.yaml`, rather than in a global entry file. Repositories owned
by others, including your forks of them, keep their published files.

## Generated Output And Retention

Use each product's existing artifact contract. Local generated output belongs
under its repository's ignored `build/`, organized by semantic ownership:

- `build/runtime/tool-cache/<tool>/` and `build/runtime/work/<purpose>/`:
  disposable tool supply and bounded execution work.
- `build/artifacts/`: reproducible packages and release output.
- `build/evidence/`: local quality evidence with an exact subject and consumer.
- `build/ethos/`: output produced by native ETHOS commands.

Native environments, application stores and Git-common ETHOS state retain
their own owners. Do not create these directories unless a real producer uses
them. Do not create a sibling `<repo>-records`, catch-all archive, duplicate
repository, topology registry or compatibility symlink.

Git retains source history; ETHOS retains its native decisions and proof;
Forges retain their CI and release records. Do not copy those facts into a
second authority. Unique evidence or a recovery preimage needs a named current
consumer, exact binding and exit condition. Recovery material is retained for
a specific unfinished transition, not for hypothetical future use. Promote
required unique evidence through its existing durable owner before retiring
its workspace; a local `build/` tree is not a permanent archive.

## Ownership And Lifecycle

- Git common directories and `git worktree list --porcelain` own workspace
  identity. Use `git worktree add`, `move`, `repair` or `remove` as applicable;
  never copy or edit `.git` internals or force a refused retirement.
- Reuse an existing owned work lane. Normal edits in ETHOS-governed families
  require the current `status` and exact passing `lane prewrite` decision.
- Before relocation or cleanup, inventory the exact target parent, source
  files, dirty state, active readers/writers, path references and preserved
  siblings. Preview the bounded operation before changing anything.
- Complete consumer migration, content-hash and permission checks, native
  acceptance and exact cleanup in the same batch. Once the successor is
  accepted, retire its superseded implementation, workspaces, downloads and
  active bindings. Do not postpone cleanup indefinitely.
- A deferred action names its owner, next executable action and review date.
  An external blocker holds only its dependent work; advance other admitted
  work. A date is not deletion authority, and required failed receipts or
  recovery material survive until their declared consumer releases them.
- Native App-managed worktrees, installed source owners and runtime roots
  are not user-managed lanes. Use the application's supported lifecycle;
  do not manually relocate its sessions, credentials, models or stores.
- Rebind or recreate derived environments after a source move without
  changing lockfiles or production services. Do not infer disposable state
  from age, a clean tree, a name or the absence of a process alone. Preserve
  foreign and unknown work.
- The `alphasim` and `di-effect` families are migrated and repaired through
  their own lanes like every other family; the owner lifted their deferral
  on 2026-11-14.

Keep each project's existing task ledger authoritative. A directory audit or
rules file is not a second progress ledger or proof of runtime adoption.
