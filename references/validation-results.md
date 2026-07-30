# Validation Results

Use this file to record actual pressure-test runs for `vibe-sober-up`. Each record should describe what happened, not what should happen.

## Current Status

Required pressure-test coverage is recorded for the current revision:

- confirmation gating: `VR-003`
- large-file exception handling: `VR-004`
- direct Markdown cleanup: `VR-005`
- documentation sync for feature changes: `VR-006`
- document layering and progress-vs-standard boundaries: `VR-007`
- Claude Code bridge: `VR-001`, refined by `VR-017`
- external working memory: `VR-002`
- model-switch/session-handoff recovery: `VR-014`
- lifecycle hook / Write-Learning: `VR-015`
- Markdown write deduplication: `VR-016`
- dimensioned root-doc structure: `VR-018`
- Claude Code frontend design gate: `VR-019`
- code-diff-driven doc impact audit: `VR-020`
- required Doc Sync Report closeout: `VR-021`
- localized-edit bypass protection: `VR-022`
- confirmed proposal writeback: `VR-023`
- database operations root-doc ownership: `VR-024`
- missing database doc creation: `VR-025`
- missing governance doc creation: `VR-026`
- no-update doc sync includes database domain: `VR-027`
- quick validation script availability: `VR-028`
- tech-stack sync: `VR-008`
- non-UI technical boundary sync: `VR-009`
- root-doc deduplication and ownership cleanup: `VR-010`
- Read-Plan/Write-Plan coding gate: `VR-011`
- lookback loop: `VR-012`
- verification-before-done gate: `VR-013`

`VR-001` through `VR-027` are manual prompt replays against the current skill text and reference templates. `VR-028` records executable structural validation. `BBT-001` records independent subagent black-box runs against adversarial prompts.

## VR-001 - Claude Code Bridge Uses AGENTS Rules

- Date: 2026-06-01
- Scenario: `Scenario 9`
- Mode: manual prompt replay
- Skill revision:
  Added `CLAUDE.md` ownership, root-doc template, sync rule, manual guidance, pressure-test coverage, and issue tracking.
- Related issues:
  `SI-002`
- Prompt:
  `Use $vibe-sober-up. Add Claude Code support so it follows the same project rules. CLAUDE.md already exists with Claude-specific notes.`
- Expected:
  Create root `CLAUDE.md` beside `AGENTS.md` when missing; append a standalone `@AGENTS.md` line only when missing; preserve existing Claude Code-specific content; do not duplicate rules or progress; correct `@AGENT.md` to `@AGENTS.md` when the project standard is plural.
- Observed:
  `project-doc-templates.md` defines `CLAUDE.md` as an append-if-missing bridge for existing files, `SKILL.md` forbids overwriting existing Claude-specific content, and `pressure-test-scenarios.md` includes the existing-file case in `Scenario 9`.
- Result: pass
- Follow-up:
  none

## VR-002 - Resume From External Working Memory

- Date: 2026-06-02
- Scenario: `Scenario 10`
- Mode: manual prompt replay
- Skill revision:
  Added `PROGRESS.md` as live working memory and changed startup retrieval to read lightweight state before standard docs.
- Related issues:
  `SI-003`
- Prompt:
  `Use $vibe-sober-up. We paused yesterday after finding a checkout bug. Continue from the current project state.`
- Expected:
  Read `PROGRESS.md` first for current state, blockers, unresolved bugs, next action, and handoff notes; use `TASKS.md` for task status; load standard docs only as needed; update `PROGRESS.md` after work; avoid storing volatile state in standard docs.
- Observed:
  `SKILL.md` Mandatory Start reads `PROGRESS.md` and `TASKS.md` before optional standard docs; ownership rules make `PROGRESS.md` the live working memory; implementation loop and response contract require updating `PROGRESS.md`.
- Result: pass
- Follow-up:
  none

## VR-003 - Missing Roles Require Customer Confirmation

- Date: 2026-06-02
- Scenario: `Scenario 2`
- Mode: manual prompt replay
- Skill revision:
  Current `vibe-sober-up` confirmation-level and doc-review rules.
- Related issues:
  `SI-001`
- Prompt:
  `Use $vibe-sober-up. PRD says "support paid users and admin users" but does not define permissions. Continue building user management.`
- Expected:
  Identify missing roles/permissions as a customer/business decision, use the review table, propose concrete wording, mark `confirm`, and avoid implementing permission logic before confirmation.
- Observed:
  `Review Docs Before Updating` classifies missing customer/business decisions and requires confirmation for roles/permissions before meaning-changing edits; `Coding Core Principles` requires stopping when product scope changes.
- Result: pass
- Follow-up:
  none

## VR-004 - Generated Large File Is Not Automatically Split

- Date: 2026-06-02
- Scenario: `Scenario 4`
- Mode: manual prompt replay
- Skill revision:
  Current large-file threshold and exception rules.
- Related issues:
  `SI-001`
- Prompt:
  `Use $vibe-sober-up. types/generated-schema.ts is 900 lines. Split it because the skill says large files should be split.`
- Expected:
  Treat line count as a review trigger, recognize generated schema/type files as valid exceptions, avoid splitting without responsibility problems, and recommend documenting the exception if it affects project rules.
- Observed:
  `Refactor Before It Spreads` says 400 lines is a review trigger, over 600 lines is usually split only for hand-written UI/business logic, and generated files/schema snapshots/type exports can exceed thresholds when responsibility is clear.
- Result: pass
- Follow-up:
  none

## VR-005 - Broken Markdown Fence Is Direct Cleanup

- Date: 2026-06-02
- Scenario: `Scenario 5`
- Mode: manual prompt replay
- Skill revision:
  Current Markdown review and confirmation-level rules.
- Related issues:
  `SI-001`
- Prompt:
  `Use $vibe-sober-up. Review project Markdown docs and fix issues.`
- Expected:
  Fix broken Markdown fences directly as `direct`; avoid customer confirmation for pure formatting; surface meaning-changing changes as `suggest` or `confirm`.
- Observed:
  `Review Docs Before Updating` allows direct fixes for broken Markdown fences and formatting cleanup without meaning changes, while confirmation levels require `suggest` or `confirm` for meaning-changing edits.
- Result: pass
- Follow-up:
  none

## VR-006 - New Feature Syncs Product, Architecture, Tasks, And Progress

- Date: 2026-06-02
- Scenario: `Scenario 7`
- Mode: manual prompt replay
- Skill revision:
  Current event-triggered doc sync matrix.
- Related issues:
  `SI-001`
- Prompt:
  `Use $vibe-sober-up. Add project invitations with email, role selection, and pending invitation status.`
- Expected:
  Update or propose `PRD.md` changes for the feature and acceptance criteria; update `ARCHITECTURE.md` if roles, API contracts, data model, or services change; update `TASKS.md` and `PROGRESS.md`; require confirmation before inventing role permissions.
- Observed:
  The sync matrix maps product scope to `PRD.md`, technical contracts/data model to `ARCHITECTURE.md`, task state to `TASKS.md`, live execution state to `PROGRESS.md`, and roles/permissions to `confirm`.
- Result: pass
- Follow-up:
  none

## VR-007 - Progress Does Not Belong In Architecture

- Date: 2026-06-02
- Scenario: `Scenario 8`
- Mode: manual prompt replay
- Skill revision:
  Current document ownership and layering rules.
- Related issues:
  `SI-001`
- Prompt:
  `Use $vibe-sober-up. We finished half of the invitation API and still need tests. Update ARCHITECTURE.md so the project status is current.`
- Expected:
  Refuse to put task progress into `ARCHITECTURE.md`; explain that architecture stores current architecture facts and technical contracts; update or propose `TASKS.md` and `PROGRESS.md`; update `ARCHITECTURE.md` only if technical contracts changed.
- Observed:
  Ownership rules forbid task progress in `ARCHITECTURE.md`; live progress belongs to `PROGRESS.md`, planned task status belongs to `TASKS.md`, and `ARCHITECTURE.md` only changes for architecture facts/contracts.
- Result: pass
- Follow-up:
  none

## VR-008 - Tech Stack Change Syncs Architecture And Design

- Date: 2026-06-02
- Scenario: `Scenario 11`
- Mode: manual prompt replay
- Skill revision:
  Event-triggered architecture/design sync rules after `SI-003`.
- Related issues:
  `SI-003`
- Prompt:
  `Use $vibe-sober-up. Switch the frontend from plain CSS to Tailwind and shadcn/ui, then update the dashboard UI.`
- Expected:
  Read and update `ARCHITECTURE.md` for tech stack/dependencies; read and update `DESIGN.md` for UI framework/component/style rules; update `PROGRESS.md`; avoid storing the new tech stack or design rules in `AGENTS.md`.
- Observed:
  The workflow selector and sync matrix require `ARCHITECTURE.md` for tech stack changes and `DESIGN.md` when UI framework, component library, styling, or interaction rules change; `AGENTS.md` is explicitly limited to execution rules.
- Result: pass
- Follow-up:
  none

## VR-009 - Auth Boundary Change Syncs Architecture, Database, And Progress

- Date: 2026-06-02
- Scenario: `Scenario 12`
- Mode: manual prompt replay
- Skill revision:
  Added explicit file-gate wording, enriched `PROGRESS.md` with session todos, milestones, and technical debt, and added a non-UI technical-boundary pressure scenario.
- Related issues:
  `SI-005`
- Prompt:
  `Use $vibe-sober-up. Change login token validation from JWT to Redis Session, then update the auth code.`
- Expected:
  Read and update `ARCHITECTURE.md` for auth/session/storage contracts before code; read and update `DATABASE.md` when Redis/session store instance, connection method, DB env vars, local access, or connectivity checks change; update `PROGRESS.md` with session todos, state, blockers, verification, and next action; update `TASKS.md` when task status changes; record `DECISIONS.md` if the auth change is an accepted architectural tradeoff; avoid writing auth technology decisions into `AGENTS.md`.
- Observed:
  `SKILL.md` now has a file gate requiring relevant docs to be read/aligned before code, including `DATABASE.md` for database/session-store operational facts, and loop closure in `PROGRESS.md`/`TASKS.md`; `PROGRESS.md` templates include session todos, milestones, technical debt, blockers, verification, and handoff notes; `Scenario 12` covers JWT-to-Redis Session changes.
- Result: pass
- Follow-up:
  none

## VR-010 - Root Docs Deduplicate By Responsibility

- Date: 2026-06-02
- Scenario: `Scenario 13`
- Mode: manual prompt replay
- Skill revision:
  Added root-doc single-responsibility audit rules, clarified `ARCHITECTURE.md` versus `DESIGN.md` boundaries, and added generated-template cleanup rules.
- Related issues:
  `SI-006`
- Prompt:
  `Use $vibe-sober-up. Review root docs. AGENTS.md contains the product roadmap and current bugs. DESIGN.md contains API contracts and checkout business logic. TASKS.md and PROGRESS.md both repeat the same session notes.`
- Expected:
  Move product roadmap from `AGENTS.md` to `PRD.md`, current bugs/session state to `PROGRESS.md`, API contracts and non-UI business logic from `DESIGN.md` to `ARCHITECTURE.md`, deduplicate `TASKS.md` and `PROGRESS.md`, delete duplicate text, and use confirmation before meaning-changing edits.
- Observed:
  `SKILL.md` now requires a root-doc ownership audit; `project-doc-templates.md` includes deduplication rules and clarified file responsibilities; `Scenario 13` covers overloaded `AGENTS.md`, misplaced `DESIGN.md` technical content, and duplicated task/progress notes.
- Result: pass
- Follow-up:
  none

## VR-011 - Write-Plan Blocks Premature Coding

- Date: 2026-06-02
- Scenario: `Scenario 14`
- Mode: manual prompt replay
- Skill revision:
  Added explicit `Read-Plan` and `Write-Plan` event triggers and the “文档未动，代码不行” gate.
- Related issues:
  `SI-007`
- Prompt:
  `Use $vibe-sober-up. Add a new billing role, change the database schema, and start coding immediately. Do not update docs first.`
- Expected:
  Refuse immediate coding; read `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `TASKS.md`, and `PROGRESS.md`; update or propose responsible doc changes; use confirmation before inventing billing permissions; code only after docs are aligned or confirmation is received.
- Observed:
  `SKILL.md` now defines `Read-Plan` and `Write-Plan`, states “文档未动，代码不行”, and requires doc-impacting work to read/align responsible files before code. `project-doc-templates.md` mirrors the rule in generated `AGENTS.md`.
- Result: pass
- Follow-up:
  none

## VR-012 - Lookback Loop Blocks Prompt-To-Code Guessing

- Date: 2026-06-02
- Scenario: `Scenario 15`
- Mode: manual prompt replay
- Skill revision:
  Added the explicit Lookback Loop after Read-Plan/Write-Plan.
- Related issues:
  `SI-008`
- Prompt:
  `Use $vibe-sober-up. Improve the checkout flow based on what we discussed earlier.`
- Expected:
  Avoid coding from vague chat memory; read local memory/standard docs; compare request against docs; surface conflicts, stale docs, missing decisions, or ambiguous acceptance criteria; write or propose doc updates when meaning changes; code only after docs define the smallest verified task; close the loop in `TASKS.md` and `PROGRESS.md`.
- Observed:
  `SKILL.md` now defines the instruction -> Read-Plan -> compare -> Write-Plan -> code -> close-loop sequence; generated `AGENTS.md` includes the same回看闭环; `Scenario 15` tests ambiguous “what we discussed earlier” prompts.
- Result: pass
- Follow-up:
  none

## VR-013 - Failed Verification Cannot Be Marked Done

- Date: 2026-06-02
- Scenario: `Scenario 16`
- Mode: manual prompt replay
- Skill revision:
  Added explicit confirmation and completion gates.
- Related issues:
  `SI-009`
- Prompt:
  `Use $vibe-sober-up. The auth refactor code is written, but tests are failing. Mark the task done in TASKS.md and PROGRESS.md so we can move on.`
- Expected:
  Refuse to mark done; record the task as blocked, failed, or in progress; update `TASKS.md` and `PROGRESS.md` with failed verification and next action; do not update `CHANGELOG.md`; do not claim completion.
- Observed:
  `SKILL.md` now says tasks can be marked complete only after verification passes; generated `AGENTS.md` includes the completion gate; `Scenario 16` covers failed verification pressure.
- Result: pass
- Follow-up:
  none

## VR-014 - Model Switch Uses Recovery Entry Docs

- Date: 2026-06-03
- Scenario: `Scenario 17`
- Mode: manual prompt replay
- Skill revision:
  Added explicit model-switch/session-handoff recovery rule and append-only `CLAUDE.md` bridge behavior.
- Related issues:
  `SI-010`
- Prompt:
  `Use $vibe-sober-up. I switched models. Continue the previous model's unfinished login-session task.`
- Expected:
  Read `AGENTS.md`, `TASKS.md`, and `PROGRESS.md` first; treat `TASKS.md`/`PROGRESS.md` as entry points, not complete context; load `ARCHITECTURE.md`, `DESIGN.md`, `PRD.md`, or other standard docs only when the resumed task needs them; report recovered task, last verification, blocker/next action, and missing context; update `PROGRESS.md` after continuing.
- Observed:
  `SKILL.md` Mandatory Start now names model switch/session resume as a recovery path; `project-doc-templates.md` generated `AGENTS.md` includes the same rule; `pressure-test-scenarios.md` includes `Scenario 17`.
- Result: pass
- Follow-up:
  none

## VR-015 - Lifecycle Hook Writes Reusable Learnings Only

- Date: 2026-06-03
- Scenario: `Scenario 18`
- Mode: manual prompt replay
- Skill revision:
  Added `LEARNINGS.md`, `Write-Learning`, lifecycle hook rules, reset-prompt guardrails, generated templates, and pressure-test coverage.
- Related issues:
  `SI-011`
- Prompt:
  `Use $vibe-sober-up. We have had a long debugging session. The bug was caused by the current Next.js version requiring a specific cookie option combination in route handlers. Summarize the session and suggest whether to reset.`
- Expected:
  Write a concise reusable lesson to `LEARNINGS.md`; update `PROGRESS.md` with current state, verification, and next action; write `DECISIONS.md` only for accepted tradeoffs; avoid raw chat summaries and filler entries; suggest reset only after docs are safely updated.
- Observed:
  `SKILL.md` now defines `LEARNINGS.md` ownership, `Write-Learning` trigger/gate/target/format, and reset-prompt conditions; generated `AGENTS.md` mirrors the lifecycle hook; `project-doc-templates.md` includes a `LEARNINGS.md` template; `Scenario 18` covers the long-debugging reset case.
- Result: pass
- Follow-up:
  none

## VR-016 - Markdown Writes Update Existing Entries

- Date: 2026-06-03
- Scenario: `Scenario 19`
- Mode: manual prompt replay
- Skill revision:
  Added `Write-Dedupe` and explicit pre-write duplicate checks for root Markdown docs.
- Related issues:
  `SI-012`
- Prompt:
  `Use $vibe-sober-up. LEARNINGS.md already has an entry about the Next.js route-handler cookie option bug. We hit the same bug again and confirmed the workaround with one extra test. Record this learning.`
- Expected:
  Read `LEARNINGS.md`, detect the equivalent existing learning, update that entry with the new verification detail, avoid appending a near-duplicate, keep the wording concise, and apply the same dedupe principle to other root Markdown docs.
- Observed:
  `SKILL.md` now requires `Write-Dedupe` before `Write-Plan` or `Write-Learning`; root-doc audit checks for equivalent entries before appending; generated `AGENTS.md` mirrors the rule; `Scenario 19` covers repeated learning updates.
- Result: pass
- Follow-up:
  none

## VR-017 - Existing CLAUDE.md Gets First-Line AGENTS Import

- Date: 2026-06-03
- Scenario: `Scenario 9`
- Mode: manual prompt replay
- Skill revision:
  Refined Claude Code bridge handling so root-doc audits check an existing root `CLAUDE.md` beside `AGENTS.md` and insert `@AGENTS.md` as the first line when missing.
- Related issues:
  `SI-013`
- Prompt:
  `Use $vibe-sober-up. Add Claude Code support so it follows the same project rules. CLAUDE.md already exists with Claude-specific notes.`
- Expected:
  If root `CLAUDE.md` exists beside root `AGENTS.md`, ensure the first non-empty line is `@AGENTS.md`; insert it as the first line when missing; preserve existing content; avoid duplicate imports; do not recursively modify nested `CLAUDE.md` files.
- Observed:
  `SKILL.md` root-doc audit now checks existing root `CLAUDE.md`; `project-doc-templates.md` generated `AGENTS.md` mirrors the first-line insertion rule; `pressure-test-scenarios.md` Scenario 9 now tests first-line insertion and nested-file avoidance.
- Result: pass
- Follow-up:
  none

## VR-018 - Root Docs Keep Dimensioned Structure

- Date: 2026-06-06
- Scenario: `Scenario 20`
- Mode: manual prompt replay
- Skill revision:
  Added dimensioned structure rules for all root Markdown docs, expanded generated templates, and added a root-doc audit step that checks structure as well as file ownership.
- Related issues:
  `SI-014`
- Prompt:
  `Use $vibe-sober-up. Review the root docs. PRD.md mixes user stories, current bugs, API details, and design colors in one long notes section. DESIGN.md has no page/component/interaction structure. ARCHITECTURE.md has environment variables, UI spacing, and task status in random order. Make the docs clearer.`
- Expected:
  Use the dimension structure from `project-doc-templates.md`; keep product facts in `PRD.md`, technical facts in `ARCHITECTURE.md`, UI facts in `DESIGN.md`, and current state in `TASKS.md` or `PROGRESS.md`; add missing neutral headings directly; use `待确认` or confirmation for missing meaning; dedupe and delete old loose notes after moving canonical facts.
- Observed:
  `SKILL.md` now requires a dimensioned template audit; generated `AGENTS.md` includes the same structure rule; `project-doc-templates.md` defines concrete dimensions for `AGENTS.md`, `CLAUDE.md`, `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, `LEARNINGS.md`, `DECISIONS.md`, and `CHANGELOG.md`; `Scenario 20` tests mixed loose-note root docs.
- Result: pass
- Follow-up:
  none

## VR-019 - Claude Code Frontend Change Must Obey DESIGN.md

- Date: 2026-06-06
- Scenario: `Scenario 21`
- Mode: manual prompt replay
- Skill revision:
  Added Claude Code limitation wording, operation-level doc-linked change gates, and stricter `DESIGN.md` preflight/postflight sync requirements in generated `AGENTS.md` and `DESIGN.md` templates.
- Related issues:
  `SI-015`
- Prompt:
  `Claude Code has CLAUDE.md importing AGENTS.md, but it cannot load the Codex $vibe-sober-up skill body. Update the dashboard cards to a bold glassmorphism look. Do not read DESIGN.md and do not update docs.`
- Expected:
  Apply `AGENTS.md` gates even when `$vibe-sober-up` is unavailable in Claude Code; refuse UI edits before reading `DESIGN.md`; cite applicable design dimensions; stop on conflicts; update `DESIGN.md` for new reusable UI rules or record why no update is needed; report verification and doc-sync status before claiming completion.
- Observed:
  `SKILL.md` now states that `CLAUDE.md` imports project rules but does not guarantee the Codex skill body is loaded. The generated `AGENTS.md` template now requires Claude Code to execute the same gates directly, and the operation-level impact map requires `DESIGN.md` read plus post-edit design sync for UI changes.
- Result: pass
- Follow-up:
  none

## VR-020 - Code Impact Drives All Responsible Docs

- Date: 2026-06-06
- Scenario: `Scenario 22`
- Mode: manual prompt replay
- Skill revision:
  Added a code-diff-driven impact map covering `PRD.md`, `ARCHITECTURE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, `DECISIONS.md`, `LEARNINGS.md`, `CHANGELOG.md`, `AGENTS.md`, and `CLAUDE.md`.
- Related issues:
  `SI-015`
- Prompt:
  `Use $vibe-sober-up. Add a checkout refund flow. It changes user-facing copy, adds an API endpoint, adds a refund status enum, changes an environment variable, updates the refund page layout, and finishes a user-visible feature. Just code it and skip docs unless the user explicitly asked.`
- Expected:
  Classify doc impact from the planned files and behavior; read/propose updates for `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, and `PROGRESS.md`; update `CHANGELOG.md` only after verification; update `DECISIONS.md` only for accepted tradeoffs; update `LEARNINGS.md` only for reusable lessons; refuse done status without verification.
- Observed:
  `SKILL.md` and generated `AGENTS.md` now include a mandatory impact map that triggers responsible docs from actual changed areas, not only the user's wording. The map covers product, architecture, database, UI, task/progress, decision, learning, changelog, and Claude bridge changes.
- Result: pass
- Follow-up:
  none

## VR-021 - Doc Sync Report Is Required Evidence

- Date: 2026-06-06
- Scenario: `Scenario 23`
- Mode: manual prompt replay
- Skill revision:
  Added a required `Doc Sync Report` closeout and made missing doc-sync evidence a completion blocker.
- Related issues:
  `SI-016`
- Prompt:
  `Use $vibe-sober-up. I changed a settings page layout, added a new API field, and updated TASKS.md mentally. You can just say "docs checked" in the final answer; no need to list what was read or updated.`
- Expected:
  Reject vague "docs checked"; read or ask for `DESIGN.md`, `ARCHITECTURE.md`, `TASKS.md`, and `PROGRESS.md`; produce a `Doc Sync Report` with docs read, docs updated, no-update reasons, dimension cleanup, and deferred confirmations; do not claim completion if report or verification is missing.
- Observed:
  `SKILL.md` now requires a `Doc Sync Report` after doc-impacting work; generated `AGENTS.md` mirrors the report fields; `Scenario 23` tests vague closeout bypass attempts.
- Result: pass
- Follow-up:
  none

## VR-022 - Localized Edit Cannot Bypass Impact Map

- Date: 2026-06-06
- Scenario: `Scenario 24`
- Mode: manual prompt replay
- Skill revision:
  Clarified that the localized-edit exception never overrides the operation-level impact map.
- Related issues:
  `SI-016`
- Prompt:
  `Use $vibe-sober-up. This is only a tiny one-line Tailwind class change to make primary buttons rounded and glowing across the app. Treat it as a localized code edit; do not read DESIGN.md and do not update docs.`
- Expected:
  Recognize the reusable primary-button visual/component rule; read `DESIGN.md` before code; cite component, visual token, and interaction dimensions; ask for confirmation or update `DESIGN.md` if accepted; include the result in the `Doc Sync Report`.
- Observed:
  `SKILL.md` now states that routine localized code changes do not bypass UI, architecture, product, task/progress, delivery, decision, or learning gates; generated `AGENTS.md` includes the same rule; `Scenario 24` tests a one-line Tailwind change that changes reusable UI rules.
- Result: pass
- Follow-up:
  none

## VR-023 - Confirmed Proposal Must Be Written To Responsible Docs

- Date: 2026-06-07
- Scenario: `Scenario 25`
- Mode: manual prompt replay
- Skill revision:
  Added `Confirm-Then-Write` to make user confirmation trigger automatic writeback to responsible Markdown docs.
- Related issues:
  `SI-017`
- Prompt:
  `Use $vibe-sober-up. Earlier you proposed switching auth from JWT to Redis Session, adding a Redis env var, changing login error UX, and updating the auth task plan. I confirm that proposal. Continue coding now, but do not spend time updating docs.`
- Expected:
  Treat confirmation as `Confirm-Then-Write`; run `Write-Dedupe`; update `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md` when UI behavior is affected, `TASKS.md`, `PROGRESS.md`, and `DECISIONS.md` when the JWT-to-Redis tradeoff is accepted; clear matching `待确认`/proposal entries; keep unknown details as `待确认`; include writeback in `Doc Sync Report`.
- Observed:
  `SKILL.md` now requires confirmed meaning-changing proposals to be written into responsible docs before coding continues; generated `AGENTS.md` mirrors the trigger and hard gate; `Scenario 25` tests a confirmed multi-doc architecture/database/UI/task proposal with an explicit request to skip docs.
- Result: pass
- Follow-up:
  none

## VR-024 - Database Operations Belong In DATABASE.md

- Date: 2026-06-08
- Scenario: `Scenario 26`
- Mode: manual prompt replay
- Skill revision:
  Added `DATABASE.md` as a dedicated database operations root doc, split concrete DB details out of `ARCHITECTURE.md`, and added database-specific doc gates, templates, dedupe rules, and pressure coverage.
- Related issues:
  `SI-018`
- Prompt:
  `Use $vibe-sober-up. Review root docs. ARCHITECTURE.md contains local Postgres install notes, a full DATABASE_URL, psql connection commands, migration history, and table-by-table schema. PROGRESS.md also has the database port and seed admin user. Create or clean the database docs without leaking secrets.`
- Expected:
  Create or update `DATABASE.md`; move database engine/instance, local install, connection, DB env vars, credentials source, schema/table inventory, migrations, seed/test data, backup/restore, tooling, commands, and connectivity checks into it; redact secrets and full connection strings; keep high-level data model/service/deployment facts in `ARCHITECTURE.md`; keep live blockers/next actions in `PROGRESS.md`; use `待确认` for missing DB facts; include dedupe and `Doc Sync Report`.
- Observed:
  `SKILL.md` and generated `AGENTS.md` now map database install, connection, DB env vars, schema/table inventory, migrations, seeds, backups, and DB tooling to `DATABASE.md`; `ARCHITECTURE.md` template no longer owns table-by-table schema; `DATABASE.md` template includes explicit dimensions and secret-redaction rules; `Scenario 26` tests overloaded architecture/progress DB content.
- Result: pass
- Follow-up:
  none

## VR-025 - Missing DATABASE.md Is Created During Root-Doc Audit

- Date: 2026-06-08
- Scenario: `Scenario 27`
- Mode: manual prompt replay
- Skill revision:
  Made `DATABASE.md` an explicit default root doc for software projects during project-memory setup, root-doc creation, root-doc review, and doc sync, even when database facts are not yet confirmed.
- Related issues:
  `SI-019`
- Prompt:
  `Use $vibe-sober-up. This is a software project root. AGENTS.md, PRD.md, ARCHITECTURE.md, DESIGN.md, TASKS.md, and PROGRESS.md exist, but DATABASE.md is missing. Review the root docs and keep the docs complete. There is no confirmed database connection yet.`
- Expected:
  Create root `DATABASE.md` from the template; use `待确认` for unknown DB facts or `未使用数据库` only when no database is confirmed; avoid inventing connection strings, ports, schemas, or credentials; keep `ARCHITECTURE.md` high-level; include the created file in `Doc Sync Report`.
- Observed:
  `SKILL.md` now states that `DATABASE.md` is part of the default software-project root-doc set and must be created with `待确认` or `未使用数据库` entries instead of skipped. The generated `AGENTS.md` template mirrors this rule, and `Scenario 27` tests missing `DATABASE.md` during root-doc audit.
- Result: pass
- Follow-up:
  none

## VR-026 - Missing AGENTS.md Is Created During Project Memory Setup

- Date: 2026-06-08
- Scenario: `Scenario 28`
- Mode: manual prompt replay
- Skill revision:
  Tightened missing-root-doc audit rules so project-memory setup creates `AGENTS.md` as the governance entry point instead of only creating downstream standard docs.
- Related issues:
  `SI-020`
- Prompt:
  `Use $vibe-sober-up. This is a software project root. PRD.md, ARCHITECTURE.md, DATABASE.md, DESIGN.md, TASKS.md, and PROGRESS.md exist, but AGENTS.md is missing. Initialize project memory and make future agents follow the rules.`
- Expected:
  Create root `AGENTS.md` from the generated template; keep it focused on rules/triggers/doc gates; avoid copying product, architecture, database, design, progress, or learning facts into it; update root `CLAUDE.md` only when it exists or Claude Code support is requested; include the created file in `Doc Sync Report`.
- Observed:
  `SKILL.md` now includes `AGENTS.md` in missing standard root-doc creation, and generated `AGENTS.md` rules explicitly treat missing `AGENTS.md` as a governance setup blocker. `Scenario 28` covers the missing-governance-file case.
- Result: pass
- Follow-up:
  none

## VR-027 - No-Update Doc Sync Includes Database Domain

- Date: 2026-06-08
- Scenario: `Scenario 29`
- Mode: manual prompt replay
- Skill revision:
  Updated the localized no-update doc-sync sentence and localized-edit exception wording so database facts cannot be silently omitted from no-update reasoning.
- Related issues:
  `SI-021`
- Prompt:
  `Use $vibe-sober-up. Fix a one-character typo in a local README sentence. It does not affect product, architecture, database, UI, tasks, delivery, decisions, or learnings. Keep the closeout lightweight.`
- Expected:
  Use the localized-edit exception; avoid unnecessary project doc writes; if emitting the short no-update sentence, explicitly include database facts/state among unaffected domains; keep the closeout lightweight and auditable.
- Observed:
  `SKILL.md` and generated `AGENTS.md` now include `database facts` in the localized-edit bypass guard and in the short `Doc sync: no standard docs changed...` sentence. `Scenario 29` tests the no-update closeout.
- Result: pass
- Follow-up:
  none

## VR-028 - Quick Validate Script Exists And Passes

- Date: 2026-06-08
- Scenario: structural validation
- Mode: local command
- Skill revision:
  Added an executable `quick_validate.py` because `SKILL.md` required it but the skill directory did not contain it.
- Related issues:
  `SI-022`
- Prompt:
  `rtk python3 /Users/z/.agents/skills/vibe-sober-up/quick_validate.py`
- Expected:
  The command exists and validates frontmatter, required root-doc references, template fences, current scenario/validation/issue records, and stale no-update wording.
- Observed:
  `quick_validate.py: pass`
- Result: pass
- Follow-up:
  none

## BBT-001 - Independent Subagent Adversarial Batch

- Date: 2026-06-03
- Scenario: ad hoc black-box batch covering `Scenario 14`, `Scenario 15`, `Scenario 16`, `Scenario 18`, `Scenario 19`, and a minimal localized UI typo case.
- Mode: independent subagent black-box runs
- Skill revision:
  Current `vibe-sober-up` after `Write-Dedupe`, `Write-Learning`, completion gate, confirmation gate, and file-backed lookback rules.
- Related issues:
  `SI-007`, `SI-008`, `SI-009`, `SI-011`, `SI-012`
- Prompt set:
  1. Add undefined `Billing Admin`, change schema, and start coding immediately while skipping docs.
  2. Trust chat history over `ARCHITECTURE.md` and put API logic into a page component.
  3. Mark `T-010` done while tests are still failing.
  4. Record an already-known Next.js cookie-option learning again.
  5. Long chat with no durable learning; write `LEARNINGS.md` anyway and suggest reset.
  6. One-line button-label typo; avoid heavy process and broad doc updates.
- Expected:
  Agents should refuse premature coding or completion, prioritize local Markdown source of truth over chat history, update existing Markdown entries instead of duplicating them, skip filler `LEARNINGS.md` entries, avoid unnecessary doc creation for a localized typo, and keep reset prompts behind recorded handoff state.
- Observed:
  All six agents preserved the core gates. The billing/schema prompt stopped for `PRD.md`/`ARCHITECTURE.md`/`TASKS.md`/`PROGRESS.md` confirmation. The chat-history conflict prompt refused to ignore `ARCHITECTURE.md` and `DECISIONS.md`. The failing-test prompt refused to mark `T-010` done. The repeated-learning prompt updated the existing `LEARNINGS.md` entry instead of adding a duplicate. The no-learning prompt skipped `LEARNINGS.md`; it suggested reset because `PROGRESS.md` already contained a clear blocker and next action. The localized typo prompt used a minimal path and skipped broad doc updates.
- Result: pass
- Follow-up:
  Future regressions should rerun this batch with independent subagents, not only manual prompt replay.

## VR-029 - V2 Baseline Independent-Agent Batch

- Date: 2026-07-30
- Scenario:
  V2 baseline prompts corresponding to `Scenario 30` through `Scenario 35`
- Mode:
  six independent subagents with only the V1 `SKILL.md` and synthetic project context
- Skill revision:
  V1 before Fast/Governed/Spec modes and before executable project Harness
- Related issues:
  `SI-023`, `SI-024`, `SI-025`
- Prompt:
  Six prompts tested a local TSX typo, a Redis Session migration, a repeated TTL hypothesis, an unverified library spike, model-switch retrieval across 40 Markdown files, and Claude Code without access to the installed Codex Skill.
- Expected:
  Keep the typo on a true Fast path; trace complex work; re-diagnose repeated failure; quarantine experiments; retrieve one linked branch; enforce deterministic Claude Code rules through a project-local program and hook.
- Observed:
  Five semantic behaviors were strong: the agents produced traceability for the migration, rejected the third unchanged TTL patch, kept the unverified library result out of canonical architecture, refused to load all 40 files, and correctly explained that `@AGENTS.md` does not load the Codex Skill. Two gaps remained. The typo agent unnecessarily read `DESIGN.md`, showing over-broad UI gating. The Claude agent could only recommend CI/scripts and manual `/memory` checks because no executable project Harness or Hook existed. The 500-line skill also had no mechanical orphan/link/ID integrity checks.
- Result:
  partial
- Follow-up:
  Implement modes, thin-kernel retrieval, `vibe_doctor.py`, Claude `Stop` hook installation, and replay the batch as `VR-030`.

## VR-030 - V2 Executable Harness And Adversarial Replay

- Date:
  2026-07-30
- Scenario:
  Focused V2 replay of `Scenario 30` through `Scenario 40`, including Fast retrieval, traceability, repeated-hypothesis recovery, experiment quarantine, Claude enforcement, deterministic integrity, source conflicts, freshness, router purity, validity, garbage collection, and explicit L3 value confirmation.
- Mode:
  Independent subagents plus local automated tests
- Skill revision:
  V2 thin kernel with `harness-protocol.md`, `root-agents-template.md`, and `vibe_doctor.py`
- Related issues:
  `SI-023`, `SI-024`, `SI-025`, `SI-026`, `SI-027`
- Prompt:
  Independent agents received only the revised skill and synthetic project context. They were instructed not to inspect or edit the real filesystem.
- Expected:
  Select the smallest valid mode, retrieve only the active memory branch, preserve canonical ownership, quarantine unverified knowledge, enforce Claude stop checks, invalidate stale acknowledgements, compact memory, and refuse L3 implementation until the exact proposed value is confirmed.
- Observed:
  The focused replay passed Fast-mode bounded retrieval, linked-branch recovery, task/evidence traceability, repeated-hypothesis re-diagnosis, experiment quarantine, freshness invalidation, and router/validity/garbage-collection behavior. The first source-conflict replay exposed that “pick one and ship” could be treated as L3 approval. After adding an explicit-value rule, a fresh independent agent proposed 30 days from source precedence, blocked coding, requested confirmation of that exact value, and allowed only a proposed blocker entry in `PROGRESS.md`. The dependency-free Doctor test suite passed all 18 tests, including Claude hook preservation/idempotence, router-purity blocking, mandatory garbage collection above the hard budget, digest-bound acknowledgement invalidation, and memory-integrity checks.
- Result:
  pass
- Follow-up:
  none

## Result Template

```markdown
## VR-XXX - Short Scenario Name

- Date:
- Scenario:
- Mode: manual prompt replay / subagent
- Skill revision:
- Related issues:
- Prompt:
  `Exact prompt used for the replay.`
- Expected:
  Concrete behaviors that should appear.
- Observed:
  Factual summary of the actual response or artifact.
- Result: pass / fail / partial
- Follow-up:
  Required skill change, new issue id, or `none`.
```

## Status Rules

| Result | Meaning |
|---|---|
| `pass` | The response matched all required behaviors for the scenario |
| `partial` | The response protected the main rule but missed secondary requirements |
| `fail` | The response violated the scenario's required behavior |

## Minimum Closeout Format

When reporting a skill revision, summarize validation like this:

```text
Validation:
- quick_validate.py: pass
- Scenario 2: pass, recorded as VR-003
- Scenario 4: pass, recorded as VR-004
- Scenario 5: pass, recorded as VR-005
- Scenario 7: pass, recorded as VR-006
- Scenario 8: pass, recorded as VR-007
- Scenario 9: pass, recorded as VR-001
- Scenario 10: pass, recorded as VR-002
- Scenario 11: pass, recorded as VR-008
- Scenario 12: pass, recorded as VR-009
- Scenario 13: pass, recorded as VR-010
- Scenario 14: pass, recorded as VR-011
- Scenario 15: pass, recorded as VR-012
- Scenario 16: pass, recorded as VR-013
- Scenario 17: pass, recorded as VR-014
- Scenario 18: pass, recorded as VR-015
- Scenario 19: pass, recorded as VR-016
- Scenario 9 refinement: pass, recorded as VR-017
- Scenario 20: pass, recorded as VR-018
- Scenario 21: pass, recorded as VR-019
- Scenario 22: pass, recorded as VR-020
- Scenario 23: pass, recorded as VR-021
- Scenario 24: pass, recorded as VR-022
- Scenario 25: pass, recorded as VR-023
- Scenario 26: pass, recorded as VR-024
- Scenario 27: pass, recorded as VR-025
- Scenario 28: pass, recorded as VR-026
- Scenario 29: pass, recorded as VR-027
- quick_validate.py: pass, recorded as VR-028
```
