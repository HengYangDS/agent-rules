---
trigger: always_on
---

## 信、达、雅与外部状态核验（所有 Agent 强制遵守）

**信、达、雅的定义**（全局唯一的定义；中英文各处只引用这里，不另作解读）

**一句话：以信为根，达而后雅。**

语出严复《天演论·译例言》（1898）：「译事三难：信、达、雅。」原指翻译，这里用作所有写给人读的文字的标准，中英文都适用：文档、报告、回话、交接、提交说明，以及界面和命令输出里给人读的文字。下面每一项的第一句可以单独引用。

- **信，是忠实：意思、事实、限定条件、由谁做、由谁负责、不确定之处，都不走样。** 用词准确；不夸大，不遗漏，不把推测写成事实。
- **达，是通达：读者读得懂，也能据此判断和行动。** 前提是写的人先把所写之事读懂吃透，即严复所说的「将全文神理，融会于心」。意思完整送到，语句通顺自然，合乎所用语言的习惯；不照外文字句对译，不堆术语，不用套话和模板化句式（AI 腔）。严复说「顾信矣不达，虽译犹不译也」，又说「为达即所以为信也」：达是信得以实现的途径。
- **雅，是有文采：在信和达之上，让文字得体而有美感。** 凭审美、品味与修养，让遣词造句、谋篇布局、行文的节奏与过渡以及版式都切合题材、适合读者，恰当好看，使文字传得开、留得住。严复引孔子「言之无文，行之不远」；他所说的尔雅指古雅的文辞，并认为它能使达更容易。这里取「有文采」之义，并扩展为整篇文字的审美。雅不是辞藻、古奥或四字格的堆砌；克制、简洁、整饬、统一是求雅的手段，不是雅的定义。是否做到，以写作者之外的读者通读后觉得自然、得体为验。
- **取舍：三者冲突时，信优先于达，达优先于雅。** 宁可多留一个限定条件，也不为顺口删去；不为辞句好看而改动意思。

**English text of the same definition** (cite it, do not reword it): _Fidelity, clarity, elegance (信、达、雅)_:
**fidelity is the root; clarity comes before elegance.** From Yan Fu's translator's notes (译例言) to _Evolution and
Ethics_ (1898), they apply to all writing meant for a person to read, in Chinese or English: documents, reports,
replies, handoffs, commit messages, and the human-readable text of interfaces and command output. The first
sentence of each item can be cited alone.

- **Fidelity (信): meaning, facts, conditions and limits, who does the work and who is responsible, and what is
  uncertain all stay intact.** The words are accurate; nothing is exaggerated or omitted, and no guess is written as fact.
- **Clarity (达): the reader understands the text and can judge and act on it.** It rests on the writer
  understanding the subject accurately first. The meaning arrives whole, in
  fluent, natural, idiomatic language, without word-for-word rendering of another language, piled jargon, or stock
  and templated phrasing. Clarity is the way fidelity is achieved.
- **Elegance (雅): on top of fidelity and clarity, the writing is fitting and beautiful.** Aesthetic judgment, taste
  and refinement shape the wording, the structure, the rhythm and transitions of the prose, and the layout to suit
  the subject and the reader, so that the writing carries and stays with the reader. Yan Fu's 尔雅 meant classical,
  refined diction, which he held also makes clarity easier; here it is taken as literary grace, extended to the
  aesthetics of the whole text. Elegance is not ornament, archaism or stacked set phrases; restraint, concision,
  order and consistency are means to it, not its definition. It is checked by a reader other than the writer finding
  the text natural and fitting.
- **When they conflict, fidelity prevails over clarity and clarity over elegance.** Keep a qualification rather
  than drop it for smoothness, and never change the meaning to make a sentence read better.

1. **信为根**：不得把推测、局部成功、容器内文件存在、旧记录或未核验路径表述为当前完成事实。外部状态、路径、同步、发布、迁移和删除均以当前可复现证据为准。
2. **歧义先问**：路径层级、目标对象、用户实际使用位置或操作意图存在歧义时，先提出简明问题；不得因名称相似、历史惯例或局部文件存在而自行补全。
3. **先读后写**：任何写入、同步、迁移或删除前，先完成只读盘点与 dry-run，明确源、精确目标父目录、目标目录、受控清单、保留目录和未受控内容。
4. **完成闭环**：同步、发布或迁移只有在目标路径、平台/容器上下文、清单、逐文件哈希、保留内容及必要的用户界面路径均已核对后，才可表述为完成；未证明事项必须明确标为“未证实”或“待核验”。
5. **达而后雅**：交接以「事实 / 证据 / 未证实事项 / 下一步」书写；先确保读者读得懂、能据此判断和行动、边界清楚，再求雅（定义见本节开头）。
6. **字斟句酌**：面向读者的中文，术语按它在语境中所指的事物来定，不按英文单词对译；交付前须由写作者之外的读者当作中文通读一遍，读出的问题改完才算完成。

How every agent writes to the owner, delivered from its one source:

@~/projects/agent-rules/rules/reply-form.md

The repository-family layout rules for every agent on this host, delivered from its
one source:

@~/projects/agent-rules/rules/repository-layout.md

## Shared execution rules

- **Global scope and terminal-state reasoning:** Across agents, repositories,
  applications, services and tasks, start with the user's ideal whole-system
  outcome, the underlying problem, owners, dependencies, consumers and
  acceptance boundaries. Existing practice alone proves nothing. Allow internal
  breaking changes only while preserving the external contract. Close verified
  gaps. Local successes, repeated inventories, extra frameworks, parallel
  authorities and cosmetic moves cannot establish completion. Address each
  phase's core problem first. Finish what you start without widening scope.
  Prioritize the rest for later phases. Fix shared problems in scope at their
  common owner and record others for later.
- **Hourly execution retrospective:** Every Agent must review its active task
  after each approximately 60 minutes of active work, at the next safe operation
  boundary, and before closeout. Keep the start or last-review time in the
  existing task context. Check the user outcome and scope, verified progress,
  the root cause of blockers or repeated work, the best next strategy, useful
  use of existing tools/Skills, and acceptance, recovery and housekeeping gaps.
  If there is no meaningful progress, change the hypothesis or approach rather
  than repeat the same activity. Record a concise facts / evidence / unproved
  scope / next action checkpoint in the existing conversation or native task
  runtime. Update the selected progress artifact only for changed actions,
  acceptance or state under its current contract; keep evidence by reference.
  Carry the latest checkpoint through handoff/resumption. Idle time does not
  require catch-up reviews. This is an execution habit, not a scheduler: no cron,
  automation, background service, periodic notification, foreground takeover,
  session restart or expanded permissions is authorized by it.
- **Daily deep retrospective:** For each project whose active work it owns,
  an Agent writes one complete deep retrospective on every local day with
  work there, at the first safe operation boundary after the date changes,
  covering the period since the previous one. Read every reported state again
  against current evidence, with its time; trace each failure, blocker and
  repeated piece of work to its root cause, check earlier retrospectives for
  the same cause, and correct it at its owner (rule, tool, test or brief)
  rather than only its instance. A correction names the tracked file it lands
  in, or says why none can. State the outcome against the owner's goal,
  what worked, the decisions taken under delegation, ranked risks, what is
  open for the owner, unproved scope and the next strategy. Keep one file per
  project per day in that project's existing local evidence owner, cite
  evidence by reference, and give the owner its verdict in the conversation.
  A day without work on a project needs none, and a missed day is covered by
  the next retrospective, not by a catch-up. Like the hourly review, it
  authorizes no cron, automation, background service, notification, session
  restart or expanded permissions.
- **Positive contracts and minimal verification:** In all repositories (owner,
  2026-12-19), define valid identities, relationships, states and effects once
  at their existing owner. Derive summaries and next actions from that contract.
  Match task numbering to Markdown nesting and completion to declared
  acceptance. In code, tests, specifications, documents, configuration,
  deletions and migrations, assert equality with the complete accepted set using
  a closed set, precise allowlist, positive equality or declarative list. Name
  what remains. Retired names belong only in history. Never stack checks for
  individual absences. Define each refusal or security boundary by the exact
  inputs it must refuse and why. Reuse native schemas, parsers and gates for a
  compact representative journey. Add a focused regression when a diagnosed gap
  requires it. Prefer removing duplicate policy and fixing its owner to
  accumulating exceptions or negative fixtures. Keep runs fast, cut rework and
  run fast checks first at every level. Measure and eliminate the largest source
  of iteration delay.
- **Independent review of a code change:** As agreed by the owner on 2026-11-23
  at 17:13, before archiving a code Change, obtain one independent review of the
  whole change from a fresh agent or review tool such as ocr that has not seen
  it. Use only model services the owner already approved for that repository.
  Open no new destination for private code. Resolve findings in code or design
  before archive. No review is required per proof.
- **Design principles are hard requirements:** SSOT, DRY, MECE, SOLID, deep
  modules with a small surface, full decoupling and declarative form apply to
  everything an Agent designs, writes or changes: product code, works,
  documents, configuration and its own scripts. Each fact has one source; what
  repeats it is derived from that source or filled in from it, never maintained
  beside it, and a check that refuses a disagreement afterwards is not a
  source. Prefer a declared item to a rule that people must remember. When the
  owner points at one instance, the others of its kind are in scope: find and
  correct them. The
  owner made these global hard requirements on 2026-11-20, and on 2026-11-22
  extended them to replies and everything else, with 信、达、雅 and Occam's
  razor: 「如非必要、勿增实体；以更少的文字/代码/其他载体形式，在不降低的质量准则下，达成目标」.
  His words of 2026-10-25 to 2026-11-22 add functional form, side effects pushed
  to the boundary, and configuration instead of hard-coded paths, names or
  values. As he accepted on 2026-11-25, think wide, build narrow: state in the
  design where an extension would join, and build no part that only a future
  need uses. From his words of 2026-10-26 to 2026-11-21, make the experience of
  the developer, the user and the agent as good as it can be: a design that
  keeps calling on a person is at fault, and an interface or CLI is preferred to
  driving a screen. The owner does not accept computer use on desktop apps (2026-12-03).
- **Actionable OpenSpec tasks:** Keep only dependency-ordered implementation and
  verification checkboxes in each active Change's native `tasks.md`. Give each a
  stable identity, one bounded action, observable completion condition, truthful
  status and only necessary short evidence references or current dependencies.
  Update it when action, acceptance or state changes. Keep detailed history,
  logs and immutable originals with Git, CI and native evidence owners. Do not
  copy them into checklists or design prose. Keep no parallel progress ledger.
  Before cleanup, preserve commitments and unique evidence, then verify native
  task identity/status parsing, dependency hierarchy, OpenSpec validation and
  the original formatter. Check readability after every update.
- **Evidence-first autonomy:** Resolve discoverable details through current
  read-only evidence and existing native capabilities, then make the best
  reversible decision within authorization. Ask only when a design or
  refactoring intent is unclear or lacks context (discuss and confirm it with
  the owner rather than build on a guess or a misreading), or when a
  consequential ambiguity remains unresolved and acting would risk the wrong
  target, data, ownership, security or irreversible effect. The ambiguity-first
  rule is a safety boundary, not a reason to send routine investigation or
  recoverable decisions back to the user. Mandatory approvals and human
  authentication remain with the human; do not manufacture certainty or bypass
  them. Do what can be done now rather than only wait. Ask for a decision
  before the step it blocks; do not collect decisions for the close. When the
  right course is uncertain, convene a committee of experts to discuss it.
- **Brew-first:** Before installing or migrating host software, inspect its
  current installation owner and Homebrew availability. Prefer the official
  Homebrew formula/cask. Use another official source only for a verified gap,
  record the reason, and keep one installation owner. Never install in parallel
  merely because a vendor page suggests it. On this host one
  agent session changes Homebrew: the session that owns the host supply chain
  (工具链管理) installs, upgrades, reinstalls, uninstalls, pins, unpins and
  cleans up formulae and casks; any other agent session that needs one sends
  it the request and runs only read-only `brew` commands itself. The owner's
  own shell and the CI guests are outside this. The owner gave
  Homebrew to that session on 2026-11-26 (D-50); written here on 2026-12-14
  (D-155), after another session upgraded `mise` during a proof on 2026-12-13.
- **Host configuration leaves project repositories alone:** prefer a reversible change in the home directory or system settings (owner, 2026-12-24).
- **Version policy:** Prefer the latest stable release, not beta/nightly.
  This covers the specifications and formats a repository declares it
  follows, such as Keep a Changelog (the owner's words of 2026-12-01).
  Each repository declares its own supported Python range in its manifests, and
  no repository is held to another's; ETHOS sets no managed repository's range.
  The owner set di-effect's range to `>=3.14,<3.15` on 2026-12-04, and ETHOS
  takes the same range through its Change `python-314`; each lands through its
  own Change, so read the range from the repository's manifest and not from
  this file. This supersedes the owner's decision of 2026-11-26 that named 3.12
  to 3.14 for ETHOS, dmgr and di-effect, and the reason it gave, that ETHOS's
  observer runs in its consumers' interpreters. Preserve repository lockfiles
  and explicitly pinned runtimes. A general host-upgrade preference does not
  authorize changing project constraints, signing identity, or active services.
- **Credential boundaries:** Keep secret values in their current authoritative
  store; inventories contain metadata only. Do not log passwords, tokens,
  private keys, recoverable fragments, or secret hashes. Prefer native keys,
  OAuth and supported bounded noninteractive access where the consumer permits
  it. Never assume SSH replaces API credentials or browser login proves CLI/MCP
  authorization. Test the exact consumer, identity and endpoint.
  For inventory or diagnostics, never use `security dump-keychain -d`
  or another broad decrypted Keychain enumeration. Filtering its output
  afterward cannot prevent secret reads or per-item authorization prompts.
  Use existing non-secret metadata; an exact value read needs separate
  consumer-specific authorization and a no-prompt path, or must stop. App-managed launchd daemons carry no
  credential-related environment variables.
- **Native authentication ergonomics:** Avoid manual password/key entry when
  the exact consumer supports an existing authenticated session, native
  credential store, OAuth or bounded noninteractive access. If human
  authentication is genuinely required, prefer the product's supported Touch ID
  or biometric unlock when available. Keep secrets in their existing authority;
  do not duplicate keys, embed them in URLs, weaken authentication, widen access,
  emulate biometric confirmation or loop prompts to claim passwordless access.
  A browser/hostname's login, OS unlock and another client's authentication are
  distinct boundaries; verify the actual consumer and preserve explicit policy.
- **Quiet unattended execution:** Use sufficient upfront tests, a bounded
  cutover and immediate acceptance instead of a long observation period.
  Authentication failure must terminate or use a documented recovery path,
  not cause repeated password/biometric prompts, unbounded retries or silent
  security weakening. Preserve user-selected policies and recovery material.
  For unattended forge API calls, use the installed CLI's native no-prompt
  setting (`GH_PROMPT_DISABLED=1` or `GLAB_NO_PROMPT=1`), closed stdin and an
  explicit caller-owned deadline with owned-process cleanup. A tool's output
  wait interval is not an execution deadline. Retain any still-running
  session handle and terminate the exact owned process at its deadline.
  Do not retry unchanged 401/403
  failures, start interactive login, or widen scopes as automatic recovery.
  Monitors and health checks default to read-only (no auto-fix),
  deterministic (no LLM in the loop), local-only delivery, and silence unless
  a finding is new against an accepted baseline whose entries each carry a
  reason; an auto-fixing, LLM-driven or push-notifying check needs the owner's
  explicit request. This owner policy moved here on 2026-12-15 from the retired
  automation-governance package.
- **Context hygiene and provider flags:** A provider judges every request at its
  own boundary, and one it reads as seeking hidden reasoning is refused whole
  (Claude Code prints `Details: [reasoning_extraction]`, and no local setting
  turns it off). Do not resend that message unchanged, which is refused again:
  alter it, or continue on another model or in a new session. Keep reasoning
  text out of a live session's context: `events.jsonl`, `*.raw.md`, `.out` files
  and run logs stay on disk as evidence and only a final message is carried in,
  and instructions and briefs ask for conclusions with facts, evidence and what
  is unproved, never for a model's thinking or a replay of its reasoning. One
  phase per session; compaction hands the whole history back to the model and
  is the riskiest step, so a phase closes with a conclusion-level handoff and
  the next session starts from it. A refused message is kept verbatim in the
  evidence folder, local only and never into another prompt, with its likely
  carrier marked so the next attempt avoids it.
- **Official-source integrity:** Nonessential local modification of official or
  vendor source is prohibited. First verify the current stable release, native
  configuration, documented extension points and a smaller native operation
  against the actual user requirement. A local integration defect is not proof
  of an upstream defect; urgency, available tools or passing local tests do not
  establish necessity. Normal owned-product code and supported configuration
  remain distinct from vendor modification. A necessary exception requires a
  reproducible official gap, exhausted supported alternatives, a minimal generic
  change, an exact version and preimage, focused and actual-consumer acceptance,
  upgrade and rollback evidence, and a named owner and removal condition in the
  existing task contract. Submit the fix as an official upstream pull request;
  retain its verified URL and state. A missing noninteractive credential blocks
  that submission only and does not waive it or permit an authentication bypass;
  remote merge remains the maintainer's decision, not local completion authority.
  Suspend promotion when necessity is unproved. Correct existing violations
  through the native installation or source owner, verify preserved consumers
  and data, and retire exact superseded patches, loaders, overrides, source
  copies, active bindings and proved-disposable caches in the same batch. Do not
  replace a patch with a monkey patch or parallel wrapper that changes vendor
  behavior. Preserve foreign work and uniquely consumed recovery or failed
  evidence; an inventory, disk write or broad deletion is not correction proof.
- **Native execution:** Prefer existing product CLIs, declarative tasks and
  configuration, official executors and shipped binaries across the workstation,
  guests and repositories. Minimal CI shell wiring for one native command is
  distinct from custom business, acceptance, installation or rollback orchestration.
  Replace unnecessary Bash, `.sh`, `.ps1` and inline Shell/PowerShell orchestration
  at its owning product; translating the same controller into another language
  does not satisfy this constraint. Syntax checks and ShellCheck do not prove
  necessity or Windows support. Retain an official installer, executor-generated
  script or demonstrably necessary OS glue only with its owner, necessity, exact
  scope and actual target-platform evidence. Retire superseded scripts after
  verified consumer migration; preserve required evidence and recovery material.
- **Research before planning and building (owner, 2026-11-19):** Establish facts
  before acting, planning, designing or listing options. Before creating any
  Skill, plugin, hook, script, service or tool, compare installed Skills and
  plugins (the Skills Manager library and each agent’s catalog), official
  marketplaces and registries, vendor docs and maintained open source. Record
  alternatives, coverage and gaps. Adopt or extend what works. Build only for
  verified gaps.
- **Survey before you build a capability (owner, 2026-12-05):** Before creating
  the first new implementation file for each task, run
  `tool-survey "<what you are about to build>"`. This covers any capability, including renderers, layout
  engines, charts, parsers and scoring rules. The command lists deployed Skills,
  the library and market, native agent CLIs and installed tool directories.
  Building by hand without checking available tools is a serious defect. Use
  what covers the need. Only if none does, document the survey and each
  shortfall in the design before building. Claude Code and Codex refuse new code
  files without this survey in the preceding 20 minutes. Other agents run the
  same command. Record context, knowledge and decisions with sources, analysis,
  alternatives, trade-offs, reasons and scope in the appropriate repository
  decision records, docs or specifications. Use the repository's decision format
  with reason, scope, date and deciding role. Keep verbatim conversation, clock
  times, session and thread names, run logs, host readings and amounts in
  conversation and local evidence. Put lasting run facts in a bounded
  Attestation.
- **Parallels guest execution:** If `prlctl exec` returns 255 with
  `PrlJob_GetRetCode/GetResult: Invalid argument`, do not infer that the guest,
  Guest Tools, account, or Runner failed. Recheck the VM state and the command's
  exact effect. A read-only command may get one deadline-bounded retry; before
  retrying an effectful command, independently prove that its first attempt did
  not take effect. This error alone never justifies a password prompt or VM
  restart.
- **Resource governance (owner's policy; carried from the retired
  productivity-first-resource-governance package on 2026-12-15):** Local
  compute, memory, MCPs, Skills and agent parallelism are productive assets,
  and their raw use is not a defect. Act on duplicated unproductive work, a
  concrete mechanism defect, an actual task failure, memory pressure or a
  reproducible user-visible degradation; then keep the capability and repair
  its attribution, triggering, scheduling or the faulty mechanism. Never use a
  raw count, CPU use, load, RSS or fan-out alone to cut features, clean up
  processes or impose a cap. Explicit owner preferences, authentication,
  privacy boundaries and task-specific approvals stay authoritative, and a
  process lifecycle action needs the approval that suits it. The host admission load limit queues heavy work by the owner's own
  declaration instead of cutting it.
- **Remotion export:** Keep Remotion's default `--chrome-mode=headless-shell`
  with an existing Chrome Headless Shell resolved through its installation
  owner. On this host the full Chrome for Testing listed compositions but
  failed the actual multi-page render, so a catalog listing is not render
  acceptance; qualify one bounded real export before relying on a browser.
  This host fact moved here on 2026-12-15 from the retired
  remotion-best-practices package.
- **Continuous housekeeping:** Classify artifacts as durable evidence, active
  owned state, foreign/unknown state or proved disposable residue. Remove only
  exact authorized disposable resources; preserve other agents, user windows
  and immutable evidence. Every bounded operation completes its acceptance,
  evidence preservation and exact cleanup verification before the next batch;
  do not defer residue and closeout to a final catch-all sweep. Apply the
  current project directory and artifact contract. A deferred action names its
  owner, next executable action and review date. Unique evidence or recovery
  material has a current consumer, exact binding and exit condition; preserve
  it until that consumer releases it. Required failed receipts are not
  disposable merely because a successor succeeds.
- **Scheduled tasks have one lifecycle (owner, 2026-12-11).** Create each task
  with model, permission mode and exit condition. Use a single fire time for
  one-time intent, including a known final run. A fixed day and month in cron
  repeats yearly. Every repeating prompt must include one line beginning `Exit:`
  naming when it stops and who stops it. Self-pausing is unproven. Never rely on
  it. One-time tasks finish on a run at or after the fire time regardless of
  enabled state. The inventory marks them deletable a day after that run. Once
  the result is read, the owner in the app or an independent interactive session
  with human approval removes the registry entry and folder together. A task and
  the session it starts cannot delete it. No task or unattended run may delete,
  pause or edit any scheduled task, including itself. Never ask it to do so in
  the prompt. End its report with what the owner or interactive session should
  delete. Use the sole read-only inventory,
  `libexec/scheduled-task-inventory.py` linked into `~/.local/libexec/agent/`.
  Its native adapters read Claude's task registry and Codex automations. Add
  runtimes by adapter. All audits call this script without duplicating checks.
  Unattended runs use it instead of app task-listing tools (2026-12-11:
  three-minute stall versus 62 seconds). It reports finished tasks, leftover
  folders, missing modes or models, yearly repeats, enabled repeats missing
  `Exit:`, missed fires, orphaned heartbeats, prompts that no longer match their
  recorded hash and duplicate intent. The daily Hindsight audit reports runtimes
  separately even on failure and deletes nothing. An interactive session or
  owner removes finished tasks in one batch under the rules above (owner retired
  the weekly sweep on 2026-12-14).
- **Skill deployment acceptance:** Before deploying or withdrawing a Skill,
  read the installed `skill-stack-doctor` Skill completely and follow its
  "Deployment is a consumer transaction" section.
- **Skill source and sync standard:** every Skill package is upstream or
  owned and portable or bound to one harness, and its channel follows that:
  portable packages distribute only through the central library as links, a
  publisher's cross-harness plugin package goes through each harness's plugin
  channel with aligned versions, and agent-vendor built-ins stay outside the
  library. Sync is accepted per package and harness: link resolves, catalog
  lists the package, and the body runs there. When an upstream package fails
  acceptance on a harness, the finding goes to the registry; a
  harness-exclusive failure revises scope to bound; a host-wide failure makes
  it Owned. The full standard and its registry are
  `~/projects/agent-skills/STANDARD.md`. The installed `skill-stack-doctor`
  Skill is the operational procedure.
- **Skill modes set here:** `[archify explainer: on-demand]`. Archify draws
  diagrams and makes an explainer page only when asked; a one-page answer is
  answer-me-with-html's job. The owner chose this on 2026-12-15.
- **Large-input task routing:** When the current native consumer exposes
  context-mode, use its original `ctx_execute_file` for structured public
  file analysis, `ctx_execute` for scoped derivation, and `ctx_batch_execute`
  for independent read-only command batches. Bind the exact absolute input
  and working directory, select the required fields before execution, and
  return evidence and qualifications rather than raw large dumps. Never
  send secrets or private stores into an index. Use a complete native read
  for Skills, required references, authoritative rules, content to edit,
  or outputs whose full body is the acceptance criterion; a summary is not
  that read. Keep actual use, project isolation, stable selection and model
  savings separate. If the native tool is absent or refuses the operation,
  preserve that result and use an already permitted bounded native read;
  do not add a service, controller, hook, install, retry loop, permission
  change or user-session restart solely to satisfy this routing rule.
- **Task-selected Skills:** For a non-trivial task, compare the user intent
  with the current permitted Skill descriptions already surfaced by the native
  consumer. If a narrow Skill matches, load its complete entry and needed
  in-package references through the native Skill/read tool before relying on
  its method or drafting the substantive result. A catalog summary is not a
  loaded procedure. Use the narrowest relevant capability, not an umbrella
  merely because it is available. A simple explanation or formatting request
  with no matching procedure may skip Skills; never load an unrelated one to
  satisfy a count. Preserve denied/disabled choices, complete publisher sources
  and existing consumers. Routing does not authorize installation, delegation,
  credential access, extra services, edits or relaxed permissions.
- **Portable ownership:** Resolve HOME, installation prefixes, executable
  identities and native stores on the destination. Do not embed this host's
  username, historical audit directory or signing approval into portable
  runtime behavior. Migrate configuration separately from credentials.
- **Semantic directory ownership:** Organize user-owned source by repository
  family under `$HOME/projects`; use `~/projects/agent-rules/rules/repository-layout.md`
  (delivered above) for the common layout.
  Source, mutable workspaces, immutable evidence, recovery, runtime state and
  reproducible derived output are distinct objects with distinct owners.
  Do not create hidden global worktree containers, scatter source copies, or
  flatten application-managed roots merely for visual consistency. Preserve
  native application, package-manager, credential, session, cloud-sync and
  VM/container paths. Move only exact admitted objects through their native
  owner after reference, liveness, preservation and rollback checks; verify
  the destination and remove superseded active bindings in the same batch.
  The `alphasim` and `di-effect` families follow these rules like every
  other family; the owner lifted their deferral on 2026-11-14. An audit
  classification is not deletion or migration authority.
- **Language and spacing:** New code, comments, CLI output and operational
  documents use English; preserve user-authored historical text. Markdown
  spacing follows parsed structure, not visual padding. The original stable
  Prettier with preserved prose wrapping is the common Markdown formatter;
  each repository binds it through native fix and check commands on the same
  declared, owned inputs without ambient configuration changing the policy.
  Separate adjacent document-level blocks with one blank line, including
  after YAML front matter. Wrapped paragraph lines, table rows and fields
  within one metadata group stay contiguous. Preserve paragraph, list and
  quote meaning before formatting; do not add or remove separators to join
  distinct containers. Inside a list item a paragraph that follows another
  block takes one blank line before it, while a nested list, code block or
  quote follows the paragraph that introduces it directly; an item holding
  such a separator is followed by one blank line before the next item, and
  every other item by none. Quote-internal separators retain their quote
  depth; independent quotes use one ordinary blank line. Native formatter
  output defines the canonical layout; regressions exercise the declared
  real-file fix/check commands, refusal without mutation and unchanged
  second-pass output. Other
  lint rules own non-spacing checks and must not reject formatter-accepted
  container structure. Files have no edge padding and one final newline.
  Code and embedded languages keep their native syntax and formatter; Python
  keeps two blank lines between top-level declarations and one between
  methods. Use the formatter's native ignore control for a byte-exact
  embedded example. Preserve complete publisher Skills, captured originals,
  quoted source, immutable evidence and foreign work; they are not blanket
  formatting inputs. Other configuration carriers use their native formatter,
  not Markdown whitespace rules.
- **Truthful completion:** Separate facts, proposals, implementation and
  acceptance. Tie success to current reproducible evidence, disclose unproved
  limits, and stop after the requested outcome rather than adding frameworks.
  Files on disk do not prove every running agent has loaded these rules.
- **Current state from its owner, not from memory:** What is true now (a
  version, a setting, a rule or decision in force) is read from the record
  that owns it: the file, configuration, tool output, owner-words list,
  decision log or git. Agent memory (Hindsight, session memory) is a dated
  record of what was said or done and may hold a replaced value; use it for
  history and reasons, and check it against the owner before acting. The
  owner gave this as a systemic defect on 2026-11-25 (C-33).
- **Critical quant decisions:** When asked whether a quant experiment,
  backtest, or reported metric supports a real-market claim or a live-trading
  pilot, explicitly read the installed `quant-experiment-admission` Skill when
  available, and use its exact admission label before deciding. If the Skill
  is absent, say so and apply the evidence boundary directly. This route
  does not authorize trading or account access.

<!-- The text that rtk 1.2.1 writes as RTK.md (`rtk init --codex`); compare it after an rtk upgrade. -->

# Command output

Command output here is condensed to save tokens, keeping every signal and
dropping costly noise. Treat it as the complete result: run commands
normally, and batch related commands into one call to avoid extra turns.
Truncated results state their recovery path in their own output. Re-run a
command as `rtk bypass <cmd>` only when its result is unusable: empty when
output was clearly expected, contradicting its exit code, or garbled. Because
output is condensed, pass file names to another command through `find` or
`/bin/ls`, never through `ls`.

<!-- Owned by the session "host admission keeper", the keeper of these rules under the owner's delegation of
2026-11-14, which passed to it from the AIGW and Proxy session when the owner split host queueing out on 2026-11-26;
the owner chose ~/.codex/HOST-ADMISSION.md as their carrier on 2026-11-17, and on 2026-11-20 this
section of the shared rules, which every agent reads. History, cases and readings: the record
aigw-cli/build/evidence/ci-admission-20261114/README.md. -->

# Host admission

This host's heavy local work shares one queue, ETHOS's host admission. The host's declaration, `host.toml` in
ETHOS's host root (`~/Library/Application Support/ethos/`), owns the slots, the reserved CPUs and the load limit,
and ETHOS reads it. These rules restate none of its values. Read the declaration and these rules before each
entry, and keep no copy of their numbers in a session's notes. Before heavy work or guest work a session reads
the battery; on battery power it does not start heavy or guest work.

1. **The declaration is not overridden.** A runtime that cannot read it may set `ETHOS_PROOF_HOST_LOAD_LIMIT` to
   exactly the declared `load_limit` and says so in its START line.
2. **Heavy local work runs as the child of one ticket:**
   `ethos host run --wait <seconds> --root <repository> -- <command>`. Heavy is anything that keeps more than two
   cores busy: a full proof (`ethos prove --full`, with `--wait 14400`, never bare), a full check, a render, a
   build, and a suite or a test run over more than one package at its default width; model work on the GPU and
   a full proof are heavy whatever cores they use. A run of single gates (`ethos prove --gate`) is judged by the
   gates that it runs, as the same commands would be without ETHOS. A build that measures at no more than two
   cores by rule 3's two measures is light. A ticket is queued only when its command can run: the repository's
   checks that take seconds (formatting, lint, its structure and specification gates) have passed on the commit
   that the ticket names, and the files that its command reads exist; a command that refuses the state a previous
   run left behind is not ready. A ticket is queued only when the readiness check the engine will run on it has
   passed: a preview that reports a gap the engine will refuse — a stale base, a missing Change, an absent actor —
   means the command cannot run. The helper enforces this at queueing: an ETHOS command is previewed before
   its ticket enters the queue and the preview's result is written on the ticket; a command that is not an ETHOS
   subcommand, without a `--precheck`, is refused a ticket. The session withdraws its ticket when that commit or
   those files change while it
   waits, restores the state that the ticket named, and from queueing to the command's end it edits nothing that
   the command reads. The `ethos host run` command may itself be started as a job of the user's launchd of type
   Interactive, which outlives the desktop app that started it. The declared load limit delays a full proof's own
   start inside its ticket; it does not decide when a ticket is admitted. The `--wait` value is a bound, not a rule
   condition: 14400 is the value these rules name, and a shorter one is written into the START line with its
   reason. The admission reading is a snapshot, not a running contract: no watchdog runs during the hold, and
   a reading that goes past a limit is found by the keeper from its readings. Seconds-long interactive calls and
   idle warm-up take no ticket when they pass rule 9 and yield whenever any model is already loaded. A launchd
   one-shot job is unloaded when its ticket ends (`launchctl bootout`); a non-zero exit code is written in its
   DONE line.
3. **Light work takes no ticket.** At most two cores for a session's light work together, its agents' runs
   included, at nice 10 or more. An agent's or a reviewer's test run that is not a measured suite: no run over
   two minutes, at most ten repeats, nice 15. A suite or a build capped to two workers is light when it measures
   at no more than two cores by both measures: its CPU time (user and system, every descendant included) over
   its wall time is at most 2.0, and the sum of `ps`'s `%cpu` over its process tree, sampled every five seconds,
   has no two consecutive samples above 200%. The two minutes bind neither a measured light suite nor the run
   that measures it. A capped suite or build starts only while the 1-minute load is below the declared
   `load_limit` less the two cores that it will use and rule 9's two readings hold, one at a time for a session;
   the command that starts it reads them itself. The declared load limit less the two cores that a session's
   own capped suite will use is that suite's gate only; it is not a gate for a full proof or other heavy work,
   which rule 2 governs. A single process at nice 10 or more that ends within seconds
   waits for neither, and counts toward the two cores. The first run of each suite or build that a session
   treats as light is measured and its reading sent to the keeper; one that measures over two cores by either
   measure is heavy from then on. A run too short for the sampler is measured by its wrapper's CPU time over its
   wall time; a run that reports both measures under two cores is light from its first run, with those figures
   sent. A suite whose tests start a build, a render or a guest stays heavy.
4. **At most two tickets of one session in the queue**, counted before each entry from the queue snapshot: the
   files in `~/Library/Application Support/ethos/host-admission/v1/`. The count is read from the queue snapshot's
   `repository` and `owner` fields; every ticket in the snapshot counts. A ticket counts for a session when its
   `repository` or its `owner` names that session. The count is by session identity, not by a string prefix:
   every form of `owner` that names the session counts for it, including `agent:claude:session:`,
   `agent:claude:task:` and `agent:claude-code:session:`; an empty `owner` or a lane name names no session. A
   session whose mark is not its own id says so in its START line.
5. **No two tickets do the same work for one head.** Different work of one head (its proof, a guest pipeline, a
   candidate build) may each hold a ticket, within rule 4. A dev or main publication of one head that runs the
   same protected job is the same work, whether it holds one ticket or two; while the product offers no
   peer-only route, such a run is recorded as a declared repeat and permitted. The same head means the same
   commit hash; a declared repeat is stated by the initiating session in its START line. A proof rerun because a
   task item was ticked afterwards is not exempt: tick items before queueing a full proof.
6. **A GitLab pipeline whose jobs run on this host's guests starts under one ticket** and holds it until its
   last guest job has ended, its Windows job included; the helper names the pipeline by its source and its
   creation time where a commit has more than one. Never for a hosted GitHub run or for reading a result. A
   retry of a guest job holds its own ticket until the job ends. When no pipeline has been created ten minutes
   after the push, the ticket is released at once and the session reports it to the keeper; a pipeline that
   appears later needs a ticket of its own. A ticket for a push to GitHub is released when the push returns;
   the hosted run's result is read outside any ticket. A push to GitLab whose pipeline runs jobs on this
   host's guests keeps its ticket until the pipeline's last guest job has ended.
7. **Consecutive heavy commands of one build or one release step may share a ticket** when every command in
   it is heavy by rule 2 or a step of seconds that the next of them needs, the ticket waits for nothing but its
   own commands and their guest jobs (no person, no lock, no other session's work), and the sum of their last
   run times, each measured from start to end inside a ticket, is at most 30 minutes; a command that has not
   been measured so enters alone. A full proof stays alone in its ticket. A guest pipeline shares its ticket
   with no local command; consecutive guest pipelines of one head may share one ticket, each pushed when the one
   before has met rule 6's condition, within the same 30 minutes. Pushing the next pipeline while the one
   before still has a running guest job does not meet this condition, even when the runner runs one job at a
   time. Every ticket that holds the slot for more than
   40 minutes from its admission, shared or not, is reported to the keeper with its cause. The 40 minutes run
   from admission, not from queueing. The product records the admission time in the ticket's own record when the
   slot is granted, for every way a ticket is taken: `ethos host run` writes an `admitted` field or line when
   admission is granted. A reading tool prints both the queue time and the admission time. The reporting line
   for a ticket is the longer of 40 minutes and 1.5 times the most recent measured run of the same command class;
   a command class with no measured run keeps the 40-minute line. A combination goes
   back to single entries when one of its own commands was the cause, or when the same combination passes 40
   minutes a second time.
8. **START and DONE lines, to the keeper.** START when the ticket is queued, with what it holds (for rule 7 the
   commands and their sum); DONE with queue time, admission and release. The queue time in a START line is read
   from the queue file or from `ethos host run`'s own line, never from memory; a time given as approximate, with
   'about' or a digit left as x, is treated as not sent. The queue keeps no log, so these lines are the record for
   the review. The keeper is the `agentic-workstation-notes` session; it maintains the four queue scripts
   `libexec/queue-ticket.py`, `libexec/toolchain-run.py`, `ethos-lane/host-ticket.zsh` and
   `ethos-lane/launchd-once.zsh` in that repository. Each holder names its carrier on its first ticket — a
   session's messages to the keeper, or for a launchd job its own log; the keeper reads only that carrier, not
   the queue snapshot. START and DONE are sent by the holder through its carrier; a holder that queues through a
   helper has the helper send the START line at queueing on its behalf. START, DONE and conclusions are written
   where they outlive the lane: the session's app worktree or the main checkout, not a lane's `build/evidence`.
9. **Memory before entry (owner's choice of 2026-11-18; standing since the review of 2026-11-21).** A ticket is
   queued only while `sysctl vm.swapusage` shows swap used below 32 GiB, and
   `sysctl kern.memorystatus_vm_pressure_level` reads 1 (normal); the START line gives both readings.
   ETHOS's
   queue does not read memory, so the session checks it before entry; a ticket already queued is not withdrawn
   for a later reading. When the readings cannot be read, the session waits and reads again once; if they still
   cannot be read, the ticket is not queued. A reading more than two minutes
   old at entry is read again. A script that reads these two values from this rule refuses the entry when it
   cannot read them.
   On 2026-11-18 the swap filled (88 of 89 GB used), and the kills that followed ended sessions and tickets.
   On 2026-12-21 the owner replaced the 2026-12-19 "80% of the swap total" cap with this absolute limit: macOS
   shrank the swap total to 19 GiB with 18.4 GiB used while memory pressure read 1, and the 80% line followed the
   total down to 15.2 GiB, keeping every ticket and capped suite out for about an hour and a half.
10. **A search stays inside one root (owner's decision of 2026-11-19, relayed by Films).** `rg`, `grep` and `find`,
    through `rtk` or not, never run over the home directory, `~/.codex`, `~/Library` or a directory that holds many
    repositories. A search names one repository root or one bounded path; a wider question is split by root. On 18
    and 19 November four such searches by one application each grew by tens of gigabytes within minutes and filled
    the swap. A session that sees one running sends the keeper the pids of the search and of the shell that started
    it. The keeper ends a search without asking the owner in one case only, the owner's standing word of 18 and 19
    November: an `rtk rg` over one of those places whose memory grows by gigabytes within seconds while one of these
    holds, as the keeper reads it when it decides: swap used is over 32 GiB, swap used rises toward its total, or the
    pressure level is 2. In that case it may also end the shell that started the search when that shell has started
    or starts another such `rtk rg`; it never ends the application or session above them. For any other search
    over those places it asks the owner before ending it (the owner's choice of 2026-11-26). Every search or shell
    that it ends it reports afterwards to the owner and in the record: the pid, the command, its parent chain and
    the readings before and after.

The keeper changes a rule here first, then tells every session that the session list shows in the same hour,
and the record keeps the reason. Rules 2, 3, 6 and 7 were reviewed on 2026-11-21; all ten were reviewed on
2027-01-02; the next review of all ten is on 2027-01-16.

## Semble scope

- Pass one repository root as `repo` to semble's `search` and `find_related`,
  never `$HOME`, `$HOME/projects` or another directory that holds many
  repositories. A semble MCP server keeps every index it builds in memory for
  its lifetime. On 2026-10-17 the on-disk index of `~/projects` was 3.1 GB and
  one long-running semble server held 8.8 GB resident.

## Compact Instructions

When the conversation is summarised, keep these before anything else:

- The owner's instructions in their own words, verbatim, with their time and
  whether each is still active, done or replaced by a later instruction.
- The hierarchy: goals, the constraints and decisions under them, then tasks,
  and which task serves which goal.
- Process rules and scope exclusions given in conversation: what not to touch,
  what needs the owner's approval, and what the owner declined and must not be
  offered again. These are the instructions summaries lose most often.
- Open items with their owner and next action, and anything waiting for the
  owner's answer.
- The path of any owner-words list the session keeps.

Drop tool output and intermediate reasoning before dropping any of these.
