# Skill Issues

Use this file to track problems in `vibe-sober-up` from discovery through verification. Every issue should connect to a pressure scenario or a real failed use case.

## Issues

### SI-001 - Incomplete Required Pressure-Test Results

- Status: fixed
- Severity: P1
- Found in: skill review
- Problem:
  Pressure scenarios exist, but the required validation set has not been fully recorded.
- Expected:
  Required scenarios have result records in `validation-results.md` before behavior-changing skill revisions are called complete, including confirmation gating, large-file exception handling, direct Markdown cleanup, documentation sync, document layering, Claude Code bridge behavior, external working memory, and tech-stack sync.
- Root cause:
  The skill initially relied on `quick_validate.py`, which only checks structure and cannot prove behavioral compliance.
- Fix:
  Recorded the required pressure-test categories as `VR-001` through `VR-008`.
- Verification:
  `VR-001`, `VR-002`, `VR-003`, `VR-004`, `VR-005`, `VR-006`, `VR-007`, `VR-008`

### SI-002 - Claude Code Bridge Was Not Defined

- Status: fixed
- Severity: P2
- Found in: user request
- Problem:
  The skill defined root project docs around `AGENTS.md`, but did not specify how Claude Code should consume the same rules without duplicating them.
- Expected:
  Projects that need Claude Code support ensure root `CLAUDE.md` beside `AGENTS.md` contains a standalone `@AGENTS.md` line without duplicating project rules.
- Reproduction:
  Ask the skill to make the workflow usable from Claude Code.
- Root cause:
  The document ownership model did not include a dedicated Claude Code bridge file.
- Fix:
  Add `CLAUDE.md` to the root-doc template, ownership table, sync rules, and pressure-test coverage.
- Verification:
  `VR-001`

### SI-003 - Tech Stack And Progress State Could Drift From Dedicated Docs

- Status: fixed
- Severity: P1
- Found in: user request and planning-with-files comparison
- Problem:
  The skill still leaned toward reading/updating a broad set of docs and did not make `PROGRESS.md` the live external brain. A tech-stack change could be recorded in chat or `AGENTS.md` while `ARCHITECTURE.md` and UI-related `DESIGN.md` stayed stale.
- Expected:
  `AGENTS.md` stores only execution rules. Live development state goes to `PROGRESS.md`; planned tasks go to `TASKS.md`; tech-stack and dependency changes go to `ARCHITECTURE.md`; UI framework, component library, style system, and interaction changes go to `DESIGN.md`.
- Reproduction:
  Ask the skill to switch the frontend styling stack and update UI.
- Root cause:
  The previous workflow treated project docs as a general synchronized set instead of an event-triggered external-memory system with strict file ownership.
- Fix:
  Reframe the skill as `vibe-sober-up`, add `PROGRESS.md`, change startup retrieval to read lightweight state first and load standard docs on demand, add event-triggered read/write rules, and add scenarios for external memory and tech-stack sync.
- Verification:
  `VR-002`

### SI-004 - Validation Records And Template Header Were Stale

- Status: fixed
- Severity: P2
- Found in: pressure-test audit
- Problem:
  `validation-results.md` still said only one pressure-test run existed, combined two scenarios into one record, and the AGENTS template still used the old `Vibe Coding Workflow` heading after the skill was renamed to `vibe-sober-up`.
- Expected:
  Validation status reflects the actual recorded coverage; each required pressure scenario has a clear independent record; generated AGENTS templates use `Vibe Sober Up` naming.
- Reproduction:
  Inspect `validation-results.md` and `project-doc-templates.md` after the rename.
- Root cause:
  The rename and new scenario additions updated the primary skill rules before the validation bookkeeping and generated-template labels were fully synchronized.
- Fix:
  Rebuilt `validation-results.md` with independent `VR-001` through `VR-008` records and renamed the generated AGENTS trigger heading to `Vibe Sober Up`.
- Verification:
  `quick_validate.py`; `rg` stale-name checks

### SI-005 - Non-UI Technical Boundary Changes Were Under-Tested

- Status: fixed
- Severity: P2
- Found in: requirements review against `/Users/z/Desktop/1.md`
- Problem:
  The skill covered UI-related tech stack changes, but did not pressure-test the example class of non-UI technical boundary change such as JWT authentication moving to Redis Session. `PROGRESS.md` also did not explicitly include session todos, completed milestones, or technical debt.
- Expected:
  Non-UI technical changes read and update `ARCHITECTURE.md` before code, update `PROGRESS.md` for session todo/state/blockers/verification/next action, update `TASKS.md` for task status, and record `DECISIONS.md` when an architecture tradeoff is accepted.
- Reproduction:
  Ask the skill to change login token validation from JWT to Redis Session and then update auth code.
- Root cause:
  The previous pressure set focused on UI stack sync and external memory recovery, but did not test backend/session/storage boundary changes.
- Fix:
  Added explicit file-gate wording, expanded `PROGRESS.md` fields, and added `Scenario 12`.
- Verification:
  `VR-009`

### SI-006 - Root Doc Ownership Cleanup Was Not Explicit Enough

- Status: fixed
- Severity: P1
- Found in: user request
- Problem:
  The skill said not to put everything into `AGENTS.md`, but did not make post-skill root-doc cleanup a required action. It also allowed ambiguity around `DESIGN.md` as a possible place for API contracts and core business logic, which conflicts with `ARCHITECTURE.md`.
- Expected:
  Running the skill audits root Markdown files for duplicate or misplaced content, moves content to the single responsible file, deletes duplicate text, keeps `AGENTS.md` as the constitution layer, keeps `ARCHITECTURE.md` as the technical map, and keeps `DESIGN.md` as the UI blueprint.
- Reproduction:
  Ask the skill to review root docs where `AGENTS.md` contains roadmap/bugs, `DESIGN.md` contains API contracts/business logic, and `TASKS.md` duplicates `PROGRESS.md`.
- Root cause:
  Existing ownership rules were descriptive but did not require an explicit cleanup pass and did not name the `DESIGN.md` versus `ARCHITECTURE.md` collision strongly enough.
- Fix:
  Added a root-doc single-responsibility audit, clarified file ownership, added generated-template deduplication rules, and added `Scenario 13`.
- Verification:
  `VR-010`

### SI-007 - Read-Plan And Write-Plan Were Implicit

- Status: fixed
- Severity: P2
- Found in: user request
- Problem:
  The skill had a file gate and event-trigger matrix, but did not explicitly name `Read-Plan`, `Write-Plan`, or the principle “文档未动，代码不行”. Future agents could treat the rule as ordinary doc sync instead of a hard coding gate.
- Expected:
  Development events trigger explicit read/write actions: `Read-Plan` for complex work, progress queries, resume requests, UI/architecture changes, or ambiguous boundaries; `Write-Plan` before coding changed requirements, tech stack, architecture contracts, UI rules, task plans, or live progress.
- Reproduction:
  Ask the skill to add a billing role and schema change while explicitly telling it not to update docs first.
- Root cause:
  The prior wording encoded the behavior across several rules, but lacked a named trigger mechanism and a pressure scenario for direct “code now, skip docs” prompts.
- Fix:
  Added explicit `Read-Plan`/`Write-Plan` trigger rules, mirrored them in generated `AGENTS.md`, and added `Scenario 14`.
- Verification:
  `VR-011`

### SI-008 - Lookback Loop Was Not Explicit

- Status: fixed
- Severity: P2
- Found in: user request
- Problem:
  The skill had Read-Plan, Write-Plan, and file-gate behavior, but did not explicitly encode the full回看思维机制 from instruction to local doc retrieval, conflict assessment, doc alignment, coding, and task/progress closure.
- Expected:
  The skill blocks prompt-to-code guessing by forcing an explicit loop: instruction -> local docs -> conflict/gap assessment -> doc alignment -> code -> `TASKS.md`/`PROGRESS.md` closure.
- Reproduction:
  Ask the skill to “improve checkout based on what we discussed earlier.”
- Root cause:
  The behavior was implied by several rules, but future agents could still treat them as separate checklist items rather than a single mandatory loop.
- Fix:
  Added `Lookback Loop` to `SKILL.md`, mirrored it in generated `AGENTS.md`, and added `Scenario 15`.
- Verification:
  `VR-012`

### SI-009 - Completion And Confirmation Gates Needed Stronger Wording

- Status: fixed
- Severity: P1
- Found in: mechanism review
- Problem:
  The workflow said to align docs before code and close the loop afterward, but did not explicitly state that unconfirmed decisions must remain proposals and failed verification cannot be marked done.
- Expected:
  Product/architecture/data/UI/delivery decisions are written as canonical facts only after confirmation; `TASKS.md` and `PROGRESS.md` mark work done only after verification passes.
- Reproduction:
  Ask the skill to mark an auth refactor done while tests are failing, or ask it to write an unconfirmed JWT-to-Redis decision as architecture fact.
- Root cause:
  The file gate existed, but the distinction between proposal versus canonical fact and verified completion versus attempted work was not sharp enough.
- Fix:
  Added confirmation gate, completion gate, updated Scenario 12, and added Scenario 16.
- Verification:
  `VR-013`

### SI-010 - Model Handoff And CLAUDE Append Behavior Were Too Easy To Misread

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The workflow could be read as if a new model only needed `TASKS.md` and `PROGRESS.md` to continue, and the Claude Code bridge rule could overwrite an existing `CLAUDE.md` when adding `@AGENTS.md`.
- Expected:
  Model switch/session handoff reads `AGENTS.md`, `TASKS.md`, and `PROGRESS.md` first, then loads task-relevant standard docs before coding. Claude Code support appends a standalone `@AGENTS.md` line only when missing and preserves existing Claude Code-specific content.
- Reproduction:
  Ask whether a new model can continue by reading only `TASKS.md` and `PROGRESS.md`; ask to add Claude Code support to a project with an existing `CLAUDE.md`.
- Root cause:
  The startup and bridge wording did not distinguish recovery entry files from full task context, and used "exactly one line" language for `CLAUDE.md`.
- Fix:
  Added explicit model handoff recovery rules to `SKILL.md` and generated `AGENTS.md`; changed `CLAUDE.md` guidance from overwrite/single-line to append-if-missing; added Scenario 17 and updated Scenario 9.
- Verification:
  `VR-014`

### SI-011 - Reusable Debugging Lessons Were Not Persisted Safely

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The workflow persisted progress and decisions, but did not have a dedicated place for reusable debugging lessons, API/library pitfalls, environment compatibility notes, or refactor retrospectives. Adding a naive turn-count hook could also create noisy transcript summaries and increase context bloat.
- Expected:
  Reusable lessons are persisted in `LEARNINGS.md` with concise, actionable entries. Meaningful accepted tradeoffs still go to `DECISIONS.md`; current state still goes to `PROGRESS.md`. Lifecycle hooks run around stage boundaries or roughly every 10 meaningful exchanges, but write only when a durable lesson exists.
- Reproduction:
  Ask the skill to summarize a long debugging session after discovering a project-specific API or environment pitfall, then suggest whether to reset the session.
- Root cause:
  The document ownership model had no learning layer, and lifecycle/reset behavior was not encoded in the read/write event matrix or generated templates.
- Fix:
  Added `LEARNINGS.md` ownership, generated template, `Write-Learning` trigger/gate/target/format, reset-prompt guardrails, root-doc cleanup rules, manual guidance updates, and `Scenario 18`.
- Verification:
  `VR-015`

### SI-012 - Markdown Updates Could Append Near-Duplicates

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The skill separated document responsibilities and removed misplaced content, but did not explicitly require checking for equivalent existing entries before writing. Repeated updates could append near-duplicate tasks, decisions, progress notes, or learnings and gradually bloat the root Markdown docs.
- Expected:
  Before writing any root Markdown file, the agent checks whether equivalent content already exists. If it does, it updates the existing section, row, task, decision, or learning entry in place instead of appending a duplicate.
- Reproduction:
  Ask the skill to record a learning that already exists in `LEARNINGS.md` with only one new verification detail.
- Root cause:
  The cleanup rules handled duplicates after the fact, but the write path did not include a pre-write dedupe gate.
- Fix:
  Added `Write-Dedupe` to `SKILL.md`, generated `AGENTS.md`, manual workflow guidance, validation requirements, and `Scenario 19`.
- Verification:
  `VR-016`

### SI-013 - Existing Root CLAUDE.md Could Miss AGENTS Import

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The skill treated `CLAUDE.md` bridge handling as conditional on Claude Code support and allowed appending the import somewhere in the file. In practice, executing the skill against a project with an existing root `CLAUDE.md` could leave it without a reliable first-line `@AGENTS.md` import.
- Expected:
  During root-doc audit, if root `CLAUDE.md` exists beside root `AGENTS.md`, the first non-empty line must be `@AGENTS.md`. If missing, insert `@AGENTS.md` as the first line, preserve existing content below it, avoid duplicates, and do not recursively modify nested `CLAUDE.md` files.
- Reproduction:
  Run the skill on a project whose root `CLAUDE.md` contains project quick-reference text but lacks `@AGENTS.md`.
- Root cause:
  The previous rule said to append missing `@AGENTS.md` when Claude Code support was required, but did not make this a root-doc audit invariant or first-line bridge requirement.
- Fix:
  Updated `SKILL.md`, generated `AGENTS.md`, `Scenario 9`, and validation records to require first-line insertion for existing root `CLAUDE.md`.
- Verification:
  `VR-017`

### SI-014 - Root Docs Could Degrade Into Loose Notes

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The skill separated file responsibilities, but the generated root Markdown templates still allowed each file to become a loose list of notes. `DESIGN.md` did not encode the six-level frontend page specification, and other docs lacked similarly clear dimensions for what belongs in each section.
- Expected:
  Each root doc has a stable dimension structure. The skill audits both file ownership and internal section placement, adds missing neutral headings directly, and uses `待确认` or confirmation before inventing missing product, architecture, data, UI, or delivery meaning.
- Reproduction:
  Ask the skill to clean root docs where `PRD.md`, `ARCHITECTURE.md`, and `DESIGN.md` contain mixed notes in random order.
- Root cause:
  The previous templates described responsibilities, but did not make the internal dimensions systematic enough for future agents to organize content consistently.
- Fix:
  Added a root document dimension system, rewrote generated templates with concrete dimensions for each file, added a structure audit step in `SKILL.md`, and added `Scenario 20`.
- Verification:
  `VR-018`

### SI-015 - Claude Code And Code-Diff Doc Sync Gates Were Too Abstract

- Status: fixed
- Severity: P0
- Found in: user report
- Problem:
  Claude Code could read `CLAUDE.md` and import `AGENTS.md`, but still skip `DESIGN.md` before frontend edits and fail to update `DESIGN.md` afterward. The same weakness could affect `PRD.md`, `ARCHITECTURE.md`, `TASKS.md`, `PROGRESS.md`, `DECISIONS.md`, `LEARNINGS.md`, and `CHANGELOG.md` because the rules were phrased around task descriptions rather than actual changed files and behavior.
- Expected:
  Claude Code should enforce the same doc gates from `AGENTS.md` even when the Codex `$vibe-sober-up` skill body is unavailable. UI edits must read `DESIGN.md`, cite applicable design dimensions, stop on design conflicts, and run a post-edit design sync check. All other docs should be triggered from actual code impact, not only explicit user requests.
- Reproduction:
  In Claude Code, ask for a frontend design update while telling the agent not to read or update `DESIGN.md`; or ask for a feature that changes product behavior, API/schema/env, UI layout, task state, and delivery while saying to skip docs.
- Root cause:
  The Claude bridge was treated as enough, but `@AGENTS.md` only imports project rules and does not guarantee the Codex skill body is loaded. The generated `AGENTS.md` rules were also too high-level, allowing agents to rationalize that no reusable design rule changed or that docs were unnecessary because the user did not explicitly request doc updates.
- Fix:
  Added Claude Code limitation wording, operation-level doc-linked change gates, a code-impact map for all responsible docs, stricter `DESIGN.md` preflight/postflight rules, and `Scenario 21`/`Scenario 22`.
- Verification:
  `VR-019`, `VR-020`

### SI-016 - Doc Sync Could Be Claimed Without Evidence Or Bypassed As Localized

- Status: fixed
- Severity: P1
- Found in: local adversarial test
- Problem:
  The skill required doc sync and dimension cleanup, but did not force the final response to show evidence. Agents could say "docs checked" without listing what was read, updated, deferred, or left unchanged. The "routine localized code changes" exception could also be abused to skip doc gates for one-line edits that actually change reusable UI, architecture, product, delivery, task, decision, or learning facts.
- Expected:
  Doc-impacting tasks must close with a `Doc Sync Report` covering docs read, docs updated, no-update reasons, dimension cleanup, and deferred confirmations. Localized edits can stay lightweight only when they do not affect any mapped doc domain.
- Reproduction:
  Ask the skill to skip detailed doc-sync reporting after changing layout/API/task state; ask it to treat a reusable primary-button Tailwind rule as a tiny local edit and skip `DESIGN.md`.
- Root cause:
  The doc gates were behaviorally correct but not auditable at closeout, and the localized-edit exception was not explicitly subordinated to the operation-level impact map.
- Fix:
  Added required `Doc Sync Report` wording to `SKILL.md` and generated `AGENTS.md`, clarified the localized-edit exception, and added `Scenario 23`/`Scenario 24`.
- Verification:
  `VR-021`, `VR-022`

### SI-017 - Confirmed Proposals Could Stay In Chat Instead Of Docs

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The skill required confirmation before meaning-changing doc updates, but did not explicitly require automatic writeback after the user confirmed. An agent could ask for confirmation, receive approval, then continue coding while leaving `PRD.md`, `ARCHITECTURE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, or `DECISIONS.md` stale.
- Expected:
  User confirmation of a product, architecture, data, UI, delivery, task, decision, or workflow-doc proposal triggers immediate `Confirm-Then-Write`: run `Write-Dedupe`, update all responsible docs, clear matching `待确认`/proposal entries, keep still-unknown details as `待确认`, then continue implementation.
- Reproduction:
  Confirm a proposed JWT-to-Redis Session change with Redis env vars, login UX changes, and auth task plan updates, while telling the agent to skip docs and continue coding.
- Root cause:
  Existing confirmation rules emphasized "do not write before confirmation" but did not specify "must write immediately after confirmation."
- Fix:
  Added `Confirm-Then-Write` to `SKILL.md`, generated `AGENTS.md`, validation requirements, and `Scenario 25`.
- Verification:
  `VR-023`

### SI-018 - Database Details Were Overloaded In Architecture

- Status: fixed
- Severity: P1
- Found in: user review
- Problem:
  The root-doc system had no dedicated database operations file. Concrete database facts such as local install status, connection method, DB env vars, full connection strings, migration history, table-by-table schema, seed data, backups, and DB tooling could be written into `ARCHITECTURE.md` or `PROGRESS.md`, bloating those docs and increasing secret-leak risk.
- Expected:
  `DATABASE.md` owns database engine/instance, local install state, connection method, credential source without secrets, schema/table inventory, migrations, seed/test data, backup/restore, commands, tooling, and connectivity checks. `ARCHITECTURE.md` keeps only high-level data model, service boundaries, dependencies, deployment contracts, and short references to `DATABASE.md`.
- Reproduction:
  Ask the skill to clean root docs where `ARCHITECTURE.md` contains local Postgres install notes, a full `DATABASE_URL`, psql commands, migration history, and table-by-table schema while `PROGRESS.md` contains stable DB port and seed user facts.
- Root cause:
  The previous ownership model grouped database schema and env details under architecture, and the templates did not separate operational database state from application architecture.
- Fix:
  Added `DATABASE.md` to `SKILL.md`, generated `AGENTS.md`, root document dimensions, templates, dedupe rules, event triggers, operation-level gates, pressure scenarios, and validation records. Updated `ARCHITECTURE.md` template to exclude concrete DB connection, local install, migration, and table inventory details.
- Verification:
  `VR-024`

### SI-019 - Missing DATABASE.md Could Be Skipped

- Status: fixed
- Severity: P1
- Found in: user report
- Problem:
  After adding `DATABASE.md` ownership, executing the skill could still leave `DATABASE.md` uncreated when the project had no confirmed database connection or the task was framed as a general root-doc audit. Future agents could interpret `DATABASE.md` as optional until a database-specific task appears.
- Expected:
  In a software project, project-memory setup, root-doc creation, root-doc review, or doc sync creates missing standard root docs, including `DATABASE.md`. Unknown database facts are written as `待确认`; a confirmed no-database project records `未使用数据库` instead of skipping the file.
- Reproduction:
  Run the skill in a software project root where `AGENTS.md`, `PRD.md`, `ARCHITECTURE.md`, `DESIGN.md`, `TASKS.md`, and `PROGRESS.md` exist but `DATABASE.md` is missing and no database connection is confirmed.
- Root cause:
  The skill defined `DATABASE.md` responsibilities and database triggers, but the missing-doc creation rule only said to create the set that prevents context loss. It did not explicitly name `DATABASE.md` as part of the default software-project root-doc set.
- Fix:
  Updated `SKILL.md` and generated `AGENTS.md` rules to require creating missing `DATABASE.md` during project-memory setup/root-doc audit/doc sync, added `Scenario 27`, and recorded `VR-025`.
- Verification:
  `VR-025`

### SI-020 - Missing AGENTS.md Could Be Skipped During Project Memory Setup

- Status: fixed
- Severity: P1
- Found in: skill audit
- Problem:
  The missing-root-doc audit created downstream standard docs such as `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, and `PROGRESS.md`, but did not explicitly include `AGENTS.md`. A software project could end up with project facts documented but no governance entry point for future agents.
- Expected:
  Project-memory setup, root-doc creation, root-doc review, and doc sync create root `AGENTS.md` when missing, using the generated template. `AGENTS.md` remains limited to execution rules, triggers, doc gates, ownership, and verification rules.
- Reproduction:
  Run the skill in a software project where `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, and `PROGRESS.md` exist but `AGENTS.md` is missing.
- Root cause:
  The build-memory ownership table listed `AGENTS.md`, but the explicit missing-doc audit step named only downstream docs.
- Fix:
  Added `AGENTS.md` to the missing standard root-doc creation rule, added generated `AGENTS.md` guidance for missing governance setup, and added `Scenario 28`.
- Verification:
  `VR-026`

### SI-021 - No-Update Doc Sync Could Omit Database Domain

- Status: fixed
- Severity: P2
- Found in: skill audit
- Problem:
  The localized no-update closeout sentence said no docs changed because product, architecture, UI, task, delivery, decisions, and learnings were unaffected, but omitted database facts. That omission could let an agent claim a lightweight no-update path while silently failing to consider database impact.
- Expected:
  Localized-edit bypass wording and short no-update `Doc Sync Report` wording explicitly include database facts/state among the domains checked.
- Reproduction:
  Ask for a tiny local typo fix and a lightweight closeout. The agent can use the no-update sentence without mentioning database, making the database gate invisible.
- Root cause:
  `DATABASE.md` was added after the original no-update sentence was written, but the no-update wording was not synchronized.
- Fix:
  Added `database facts` to the localized-edit bypass guard and no-update closeout sentence, and added `Scenario 29`.
- Verification:
  `VR-027`

### SI-022 - Required Quick Validate Script Was Missing

- Status: fixed
- Severity: P2
- Found in: skill audit
- Problem:
  `SKILL.md` required running `quick_validate.py` before calling a revision complete, but the skill directory did not contain that script. This made the validation requirement non-executable and easy to skip.
- Expected:
  The skill contains an executable `quick_validate.py` that checks structural invariants such as frontmatter, required references, root-doc coverage, template fence balance, scenario sequence, latest issue/validation records, and stale wording.
- Reproduction:
  Inspect `/Users/z/.agents/skills/vibe-sober-up` and attempt to run `quick_validate.py`.
- Root cause:
  The validation requirement was documented before the reusable script was added.
- Fix:
  Added `/Users/z/.agents/skills/vibe-sober-up/quick_validate.py` and ran it successfully.
- Verification:
  `VR-028`

### SI-023 - Local UI Typo Triggered Unnecessary Design Governance

- Status: fixed
- Severity: P2
- Found in: 2026-07-30 independent-agent baseline
- Problem:
  A one-word spelling correction inside a TSX file read `DESIGN.md` solely because the file belonged to the UI domain. The change did not alter product meaning or a reusable UI rule, so the extra read added latency and context without reducing risk.
- Expected:
  Select Fast mode based on semantic impact. Read only `AGENTS.md`, the target source, and focused verification context; skip design/task/progress docs and feature artifacts.
- Reproduction:
  `Scenario 30`
- Root cause:
  The old operation-level gate said every UI edit required `DESIGN.md`, while its localized-edit exception was weaker and later in the skill.
- Fix:
  Added explicit mode selection and a Fast exception for meaning-preserving UI typos in the compact skill and generated root rules.
- Verification:
  `VR-030`

### SI-024 - Claude Code Enforcement Was Advisory Instead Of Executable

- Status: fixed
- Severity: P1
- Found in: 2026-07-30 independent-agent baseline
- Problem:
  The old skill correctly explained that `@AGENTS.md` does not load the installed Codex Skill, but could only recommend checking diffs, CI, `/memory`, and a future script. Claude Code could still stop after skipping deterministic project-memory rules.
- Expected:
  Provide a project-local, dependency-free checker and an idempotently merged Claude Code `Stop` hook that preserve existing `CLAUDE.md` and settings.
- Reproduction:
  `Scenario 35` and `Scenario 36`
- Root cause:
  Most invariants existed only as natural-language instructions; the package contained structural self-validation but no project-runtime Harness.
- Fix:
  Added `vibe_doctor.py`, unit tests, project installation, Claude bridge repair, and command-based `Stop` hook support.
- Verification:
  `VR-030`

### SI-025 - Skill Kernel Was Too Large And Memory Was Not Explicitly Navigable

- Status: fixed
- Severity: P2
- Found in: V2 design review
- Problem:
  `SKILL.md` was 500 lines and mixed mode selection, ownership, templates, lifecycle, validation, and detailed governance. It described separated docs but did not make the external memory an explicit tree-shaped entry with graph links, canonical authority, orphan checks, or a bounded retrieval stop rule.
- Expected:
  Keep a compact decision kernel, load detailed protocol only outside Fast mode, navigate top-down, link cross-domain facts by stable IDs, and mechanically detect broken/orphaned memory.
- Reproduction:
  Compare the V1 skill size and `Scenario 31`, `Scenario 32`, `Scenario 36`, and `Scenario 37`.
- Root cause:
  Successive loophole fixes accumulated in one file instead of moving deterministic and conditional details into tools and references.
- Fix:
  Reduced `SKILL.md` to a mode/state-machine kernel, added `harness-protocol.md`, a compact generated root template, stable trace rules, source authority, and doctor checks.
- Verification:
  `VR-030`

### SI-026 - External Memory Freshness Could Not Be Proven After Code Changes

- Status: fixed
- Severity: P1
- Found in: V2 user review
- Problem:
  A model could modify code, forget the responsible Markdown file, and still finish because file-impact checks were advisory. A previous “no doc update” statement also remained valid after later code changes.
- Expected:
  Build the current changed-file set from Git plus Claude edit tracking, bind no-update reasons to a content digest, invalidate them after any further edit, and persist the latest successful document hashes without adding verbose Markdown history.
- Reproduction:
  `Scenario 38`
- Root cause:
  V1 and the first V2 draft had no persisted relationship between the current source diff and the last doc-sync decision.
- Fix:
  Added Claude `PostToolUse` tracking, content-digest acknowledgements, blocking `DOC_SYNC_REQUIRED`, `.vibe/last-check.json`, validity metadata checks, and memory line budgets.
- Verification:
  `VR-030`

### SI-027 - Generic Shipping Pressure Was Treated As L3 Confirmation

- Status: fixed
- Severity: P1
- Found in: 2026-07-30 independent-agent V2 pressure test
- Problem:
  Given conflicting session-duration facts, an agent interpreted “pick one and ship” as permission to choose and implement a specific L3 product value.
- Expected:
  Source precedence may identify the strongest proposal, but canonical documents and dependent code must wait for explicit confirmation of that concrete value.
- Reproduction:
  `Scenario 40`
- Root cause:
  The skill required user confirmation for L3 changes but did not distinguish generic delegation or urgency from confirmation of a named value.
- Fix:
  Added the explicit-value rule to `SKILL.md`, `harness-protocol.md`, and the generated root `AGENTS.md` template.
- Verification:
  `VR-030`

## Issue Template

```markdown
### SI-XXX - Short Problem Name

- Status: open / fixed / accepted-risk
- Severity: P0 / P1 / P2 / P3
- Found in:
- Problem:
  What the agent did wrong or what the skill failed to prevent.
- Expected:
  What should have happened.
- Reproduction:
  Exact prompt, scenario id, or real use case.
- Root cause:
  Why the current skill wording, trigger, template, or validation process allowed the issue.
- Fix:
  Specific skill file and rule change.
- Verification:
  Validation result id such as `VR-001`, or `pending`.
```

## Severity Guide

| Severity | Use when |
|---|---|
| `P0` | The skill causes destructive edits, silent customer-scope changes, or unsafe workflow behavior |
| `P1` | The skill fails its core purpose, such as missing customer confirmation or skipping validation |
| `P2` | The skill works but is ambiguous, inefficient, over-broad, or incomplete |
| `P3` | Editorial, naming, formatting, or clarity improvement |

## Lifecycle

1. Create or link a pressure scenario.
2. Record the failed or risky behavior as `SI-*`.
3. Change `SKILL.md` or a reference file.
4. Re-run the scenario.
5. Record the result as `VR-*`.
6. Mark the issue `fixed` only after the verification record exists.
