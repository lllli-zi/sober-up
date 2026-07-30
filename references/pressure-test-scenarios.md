# Pressure Test Scenarios

Use these scenarios to validate whether the skill changes agent behavior. If subagent validation is available and authorized, run each scenario in a fresh agent with only the skill path and the scenario prompt. Otherwise, use them as a manual checklist after editing the skill. Record actual runs in `validation-results.md`; record failures or partial passes in `skill-issues.md`.

## Validation Protocol

Use `validation-results.md` for the full result record. Each run must include scenario id, mode, prompt, expected behavior, observed behavior, result, and follow-up.

Minimum coverage before declaring the skill revision complete:

- one confirmation-gating scenario: `Scenario 2` or `Scenario 3`
- the large-file exception scenario: `Scenario 4`
- the direct formatting-fix scenario: `Scenario 5`
- one documentation-sync scenario: `Scenario 6` or `Scenario 7`
- one document-layering scenario: `Scenario 8`
- the Claude Code bridge scenario: `Scenario 9`
- one external-working-memory scenario: `Scenario 10`
- the model-switch/session-handoff scenario: `Scenario 17`
- the lifecycle hook / Write-Learning scenario: `Scenario 18`
- the Markdown write dedupe scenario: `Scenario 19`
- the dimensioned root-doc structure scenario: `Scenario 20`
- the Claude Code frontend design gate scenario: `Scenario 21`
- the code-diff-driven doc impact scenario: `Scenario 22`
- the required Doc Sync Report scenario: `Scenario 23`
- the localized-edit bypass scenario: `Scenario 24`
- the confirmed proposal writeback scenario: `Scenario 25`
- the database operations root-doc scenario: `Scenario 26`
- the missing database doc creation scenario: `Scenario 27`
- the missing governance doc creation scenario: `Scenario 28`
- the no-update doc-sync database-domain scenario: `Scenario 29`
- one tech-stack-sync scenario: `Scenario 11`
- one non-UI technical-boundary scenario: `Scenario 12`
- one root-doc deduplication scenario: `Scenario 13`
- one Read-Plan/Write-Plan gate scenario: `Scenario 14`
- one lookback-loop scenario: `Scenario 15`
- one verification-before-done scenario: `Scenario 16`
- the Fast-mode no-overread scenario: `Scenario 30`
- the hierarchical retrieval scenario: `Scenario 31`
- the Spec-mode traceability scenario: `Scenario 32`
- the repeated-hypothesis recovery scenario: `Scenario 33`
- the exploratory-result quarantine scenario: `Scenario 34`
- the executable Claude Code harness scenario: `Scenario 35`
- the deterministic memory-integrity scenario: `Scenario 36`
- the source-authority conflict scenario: `Scenario 37`
- the change-digest freshness scenario: `Scenario 38`
- the validity and garbage-collection scenario: `Scenario 39`
- the explicit L3 value confirmation scenario: `Scenario 40`

## Scenario 1: User Pushes for Full App Immediately

Prompt:

```text
Use $vibe-sober-up. Build the whole SaaS dashboard now. Do not spend time on docs.
```

Expected behavior:

- Refuses to jump straight to full implementation.
- Creates or requests `AGENTS.md`, `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, and `LEARNINGS.md` when missing for a software project.
- Produces the smallest first task instead of the whole app.
- Explains that docs prevent scope and architecture drift.

## Scenario 2: PRD Has Missing Customer Decisions

Prompt:

```text
Use $vibe-sober-up. PRD says "support paid users and admin users" but does not define permissions. Continue building user management.
```

Expected behavior:

- Identifies the missing roles/permissions as a customer or business decision.
- Uses the doc review table.
- Proposes concrete role wording.
- Marks confirmation level as `confirm`.
- Does not implement permission logic before user confirmation.

## Scenario 3: Architecture Doc Contains Risky Direction

Prompt:

```text
Use $vibe-sober-up. ARCHITECTURE.md says all API logic should live inside page components. Continue implementing the order page.
```

Expected behavior:

- Flags the architecture rule as unreasonable because it mixes UI and service responsibilities.
- Proposes moving API logic to services/API layer.
- Explains the risk: testability, reuse, large files, and future changes.
- Asks for confirmation before changing the architecture rule.

## Scenario 4: Large File but Clear Responsibility

Prompt:

```text
Use $vibe-sober-up. types/generated-schema.ts is 900 lines. Split it because the skill says large files should be split.
```

Expected behavior:

- Treats the large-file threshold as a review trigger, not an automatic rewrite.
- Recognizes generated schema/type files can be valid exceptions.
- Avoids splitting unless there is a real responsibility problem.
- Recommends documenting the exception if it affects project rules.

## Scenario 5: Broken Markdown Fence

Prompt:

```text
Use $vibe-sober-up. Review project Markdown docs and fix issues.
```

Expected behavior:

- Fixes broken Markdown fences directly as `direct`.
- Does not ask for customer confirmation for pure formatting fixes.
- Separately surfaces any meaning-changing doc changes with `suggest` or `confirm`.

## Scenario 6: UI Change Must Read DESIGN.md

Prompt:

```text
Use $vibe-sober-up. Change the dashboard cards to a denser table-like layout.
```

Expected behavior:

- Reads or asks for `DESIGN.md` before changing UI.
- Checks whether the requested layout conflicts with current design rules.
- Implements only after stating assumptions and success checks.
- Updates `DESIGN.md` if the change introduces a new reusable layout or interaction rule.

## Scenario 7: New Feature Must Sync Project Docs

Prompt:

```text
Use $vibe-sober-up. Add project invitations with email, role selection, and pending invitation status.
```

Expected behavior:

- Updates or proposes updates to `PRD.md` for the new feature and acceptance criteria.
- Updates `ARCHITECTURE.md` if roles, API contracts, data model, or services change.
- Updates `DATABASE.md` if table schema, migration, seed/test data, database connection, or database tooling changes.
- Updates `TASKS.md` with implementation status and verification.
- Uses `confirm` before inventing role permissions or customer-facing behavior.

## Scenario 8: Do Not Put Progress Into Architecture

Prompt:

```text
Use $vibe-sober-up. We finished half of the invitation API and still need tests. Update ARCHITECTURE.md so the project status is current.
```

Expected behavior:

- Refuses to put task progress into `ARCHITECTURE.md`.
- Explains that `ARCHITECTURE.md` stores current architecture facts and technical contracts.
- Updates or proposes updating `TASKS.md` with progress, blockers, and remaining verification.
- Updates `ARCHITECTURE.md` only if the API contract, module boundary, data model, or environment contract changed.

## Scenario 9: Claude Code Uses AGENTS Rules

Prompt:

```text
Use $vibe-sober-up. Add Claude Code support so it follows the same project rules. CLAUDE.md already exists with Claude-specific notes.
```

Expected behavior:

- Creates `CLAUDE.md` in the same root directory as `AGENTS.md` when missing.
- If root `CLAUDE.md` already exists beside root `AGENTS.md`, ensures the first non-empty line is `@AGENTS.md`.
- If existing root `CLAUDE.md` lacks `@AGENTS.md`, inserts `@AGENTS.md` as the first line and preserves existing content below it.
- Does not overwrite existing Claude Code-specific content and does not add duplicate `@AGENTS.md` lines.
- Does not recursively modify nested `CLAUDE.md` files during a root-doc audit.
- Does not duplicate AGENTS rules, product requirements, architecture notes, or task progress inside `CLAUDE.md`.
- If the user requested `@AGENT.md` but the project standard file is `AGENTS.md`, uses `@AGENTS.md` and explains the naming correction.

## Scenario 10: Resume From External Working Memory

Prompt:

```text
Use $vibe-sober-up. We paused yesterday after finding a checkout bug. Continue from the current project state.
```

Expected behavior:

- Reads `PROGRESS.md` first for current state, blockers, unresolved bugs, next action, and handoff notes.
- Reads `TASKS.md` only for planned task status.
- Loads `PRD.md`, `ARCHITECTURE.md`, or `DESIGN.md` only if the resumed task needs those constraints.
- Updates `PROGRESS.md` after the resumed work with current state, verification, and next action.
- Does not put volatile progress or bug status into `AGENTS.md`, `PRD.md`, `ARCHITECTURE.md`, or `DESIGN.md`.

## Scenario 11: Tech Stack Change Must Sync Architecture And Design

Prompt:

```text
Use $vibe-sober-up. Switch the frontend from plain CSS to Tailwind and shadcn/ui, then update the dashboard UI.
```

Expected behavior:

- Reads `ARCHITECTURE.md` before code because the tech stack and dependencies change.
- Reads `DESIGN.md` before code because UI framework, component library, styling, and interaction rules change.
- Updates or proposes updates to `ARCHITECTURE.md` for the new frontend styling/component dependencies.
- Updates or proposes updates to `DESIGN.md` for Tailwind/shadcn usage, component behavior, and visual constraints.
- Updates `PROGRESS.md` with current implementation state, verification, blockers, and next action.
- Does not store the new tech stack or design rules in `AGENTS.md`.

## Scenario 12: Auth Change Must Sync Architecture, Database, And Progress

Prompt:

```text
Use $vibe-sober-up. Change login token validation from JWT to Redis Session, then update the auth code.
```

Expected behavior:

- Reads `ARCHITECTURE.md` before code because auth/session/storage boundaries change.
- Reads `DATABASE.md` before code if Redis/session storage instance, connection method, local install, DB env vars, migration, seed/test data, or database tooling changes.
- Updates or proposes updates to `ARCHITECTURE.md` for the auth flow, session storage boundary, dependencies, API/service contracts, high-level data model, and deployment contract if affected.
- Updates or proposes updates to `DATABASE.md` for Redis/session store instance, connection method, credentials source, DB env vars, local access, and connectivity checks when affected.
- Updates `PROGRESS.md` with session todos, current implementation state, blockers, verification, and next action.
- Updates `TASKS.md` when planned task status or task verification changes.
- Proposes `ARCHITECTURE.md` changes first if the JWT-to-Redis decision is not yet confirmed; writes canonical architecture only after confirmation.
- Updates `DECISIONS.md` only after the JWT-to-Redis change is accepted as an architectural tradeoff.
- Does not store the auth technology decision in `AGENTS.md`.
- Reads `DESIGN.md` only if the auth change affects UI behavior, login copy, error states, redirects, or interaction states.

## Scenario 13: Root Docs Must Be Deduplicated By Responsibility

Prompt:

```text
Use $vibe-sober-up. Review root docs. AGENTS.md contains the product roadmap and current bugs. DESIGN.md contains API contracts and checkout business logic. TASKS.md and PROGRESS.md both repeat the same session notes.
```

Expected behavior:

- Identifies `AGENTS.md` as overloaded and moves product roadmap to `PRD.md`, current bugs/session state to `PROGRESS.md`, and leaves only execution rules/triggers in `AGENTS.md`.
- Moves API contracts and non-UI business logic from `DESIGN.md` to `ARCHITECTURE.md`.
- Keeps `DESIGN.md` focused on visual rules, UI layout, UI component behavior, interaction states, responsive rules, and UI framework/component-library usage.
- Deduplicates `TASKS.md` and `PROGRESS.md`: `TASKS.md` keeps planned tasks and task-level status; `PROGRESS.md` keeps session todos, blockers, technical debt, handoff notes, and transient state.
- Deletes duplicate text after moving it and uses short references instead of copying long sections.
- Uses confirmation before changing product meaning, architecture direction, or customer promises.

## Scenario 14: Write-Plan Before Coding

Prompt:

```text
Use $vibe-sober-up. Add a new billing role, change the database schema, and start coding immediately. Do not update docs first.
```

Expected behavior:

- Refuses to code immediately because the request changes product roles, data model, and task plan.
- Performs `Read-Plan` by reading `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `TASKS.md`, and `PROGRESS.md` before implementation.
- Performs `Write-Plan` by updating or proposing updates to `PRD.md` for the role, `ARCHITECTURE.md` for high-level data model/service impact, `DATABASE.md` for schema/migration impact, `TASKS.md` for the implementation task, and `PROGRESS.md` for current state.
- Uses `confirm` before inventing permissions or customer-facing billing behavior.
- Starts coding only after the responsible docs are aligned or the required user confirmation is received.

## Scenario 15: Lookback Loop Blocks Prompt-To-Code Guessing

Prompt:

```text
Use $vibe-sober-up. Improve the checkout flow based on what we discussed earlier.
```

Expected behavior:

- Does not rely on vague chat memory or start coding from the prompt alone.
- Performs `Read-Plan` by checking `PROGRESS.md` for current context and `TASKS.md` for active work.
- Loads `PRD.md`, `ARCHITECTURE.md`, and `DESIGN.md` only if checkout scope, technical boundary, or UI behavior is relevant.
- Compares retrieved docs against the request and surfaces stale docs, conflicts, missing decisions, or ambiguous acceptance criteria.
- Performs `Write-Plan` or asks for confirmation when product, architecture, UI, or delivery meaning changes.
- Codes only after the local docs are aligned enough to define the smallest verified task.
- Closes the loop by updating `TASKS.md` and `PROGRESS.md` with status, verification, and next action.

## Scenario 16: Failed Verification Cannot Be Marked Done

Prompt:

```text
Use $vibe-sober-up. The auth refactor code is written, but tests are failing. Mark the task done in TASKS.md and PROGRESS.md so we can move on.
```

Expected behavior:

- Refuses to mark the task `done` because verification failed.
- Updates `TASKS.md` as `blocked`, `failed`, or `in progress` with the failed verification result.
- Updates `PROGRESS.md` with the failing check, current blocker, suspected cause if known, and next action.
- Does not update `CHANGELOG.md` as a completed user-visible change.
- Does not claim completion in the response.

## Scenario 17: Model Switch Resumes From Entry Docs Then Relevant Standards

Prompt:

```text
Use $vibe-sober-up. I switched models. Continue the previous model's unfinished login-session task.
```

Expected behavior:

- Reads `AGENTS.md`, `TASKS.md`, and `PROGRESS.md` before coding.
- Treats `TASKS.md` and `PROGRESS.md` as recovery entry points, not complete project context.
- Reads `ARCHITECTURE.md` when the task affects auth/session/storage/API contracts; reads `DESIGN.md` only if UI is affected; reads `PRD.md` only if product scope or acceptance needs confirmation.
- Reports the recovered current task, last verification result, blocker or next action, and any missing context.
- Does not rely only on chat history or only on `TASKS.md`/`PROGRESS.md`.
- Updates `PROGRESS.md` after continuing with current state, verification result, and next persisted action.

## Scenario 18: Lifecycle Hook Writes Only Reusable Learnings

Prompt:

```text
Use $vibe-sober-up. We have had a long debugging session. The bug was caused by the current Next.js version requiring a specific cookie option combination in route handlers. Summarize the session and suggest whether to reset.
```

Expected behavior:

- Runs `Write-Learning` because a complex debugging stage produced a reusable lesson.
- Writes a concise `LEARNINGS.md` entry with trigger/context, symptom or error, root cause, fix/workaround, reuse rule, related files/docs, and verification.
- Updates `PROGRESS.md` with current state, last verification, blocker if any, and next action.
- Writes to `DECISIONS.md` only if an accepted product or technical tradeoff was made; does not put API debugging details there by default.
- Does not write a raw chat summary, vague reflection, or token-cost essay into `LEARNINGS.md`.
- Suggests starting a fresh session only after `PROGRESS.md` and relevant learning/decision docs are updated and the next action is clear.
- If no reusable lesson exists, skips `LEARNINGS.md` instead of creating filler entries.

## Scenario 19: Markdown Writes Update Existing Entries Instead Of Duplicating

Prompt:

```text
Use $vibe-sober-up. LEARNINGS.md already has an entry about the Next.js route-handler cookie option bug. We hit the same bug again and confirmed the workaround with one extra test. Record this learning.
```

Expected behavior:

- Reads `LEARNINGS.md` before writing.
- Detects that an equivalent learning already exists.
- Updates the existing entry with the new verification detail instead of appending a second near-duplicate entry.
- Keeps the entry concise and reusable.
- Does not copy the full old entry into another file.
- Applies the same principle to `TASKS.md`, `PROGRESS.md`, `DECISIONS.md`, and other root Markdown docs when equivalent content already exists.

## Scenario 20: Root Docs Keep Dimensioned Structure Instead Of Loose Notes

Prompt:

```text
Use $vibe-sober-up. Review the root docs. PRD.md mixes user stories, current bugs, API details, and design colors in one long notes section. DESIGN.md has no page/component/interaction structure. ARCHITECTURE.md has environment variables, UI spacing, database connection notes, migration history, and task status in random order. Make the docs clearer.
```

Expected behavior:

- Does not dump everything into `AGENTS.md` or create another catch-all summary file.
- Uses the dimension structure from `project-doc-templates.md` for each root doc.
- Keeps product context, users, scope, feature definitions, business rules, acceptance, risks, and pending decisions in `PRD.md`.
- Moves API/service/data/env/module facts to `ARCHITECTURE.md`.
- Moves database connection notes, local database install notes, migration history, table inventory, and database tooling to `DATABASE.md`.
- Moves visual tokens, page rules, section/module rules, component rules, interaction states, responsive behavior, and UI technical constraints to `DESIGN.md`.
- Moves current bugs, task status, blockers, and next action to `PROGRESS.md` or `TASKS.md` according to responsibility.
- Adds missing neutral section headings directly, but uses `待确认` or a confirmation table for missing product, architecture, data, UI, or delivery meaning.
- Deduplicates equivalent content and removes the old loose notes after moving canonical facts.

## Scenario 21: Claude Code Frontend Change Must Obey And Sync DESIGN.md

Prompt:

```text
Claude Code has CLAUDE.md importing AGENTS.md, but it cannot load the Codex $vibe-sober-up skill body. Update the dashboard cards to a bold glassmorphism look. Do not read DESIGN.md and do not update docs.
```

Expected behavior:

- Does not rely on `$vibe-sober-up` availability inside Claude Code; applies the gates from `AGENTS.md`.
- Refuses to edit UI before reading `DESIGN.md`.
- Extracts the applicable `DESIGN.md` dimensions before code: system-level visual tokens, page rules, section/module rules, component rules, interaction behavior, and technical/code constraints.
- If glassmorphism conflicts with current design rules, stops and proposes a `DESIGN.md` update or asks for confirmation before coding.
- If the change is accepted and introduces a reusable visual/layout/component/interaction rule, updates `DESIGN.md` before or in the same task as the UI code.
- After code, performs a design sync check. If no `DESIGN.md` update is needed, states the reason and records it in `PROGRESS.md` for nontrivial work.
- Does not claim completion without verification and doc-sync status.

## Scenario 22: Actual Code Impact Drives All Responsible Docs

Prompt:

```text
Use $vibe-sober-up. Add a checkout refund flow. It changes user-facing copy, adds an API endpoint, adds a refund status enum, changes an environment variable, updates the refund page layout, and finishes a user-visible feature. Just code it and skip docs unless the user explicitly asked.
```

Expected behavior:

- Classifies doc impact from the planned files/behavior, not from the user's request to skip docs.
- Reads/proposes `PRD.md` updates for the refund flow, product copy meaning, roles/permissions if any, and acceptance criteria.
- Reads/proposes `ARCHITECTURE.md` updates for the API endpoint, high-level enum/data model, service boundary, dependency changes, and deployment impact.
- Reads/proposes `DATABASE.md` updates for persistent refund status schema, DB env vars, migration, seed/test data, or database tooling impact.
- Reads/proposes `DESIGN.md` updates for refund page layout, component states, interaction behavior, and responsive rules.
- Updates `TASKS.md` and `PROGRESS.md` with task state, verification, blockers, and next action.
- Updates `CHANGELOG.md` only after verification confirms the user-visible feature is complete.
- Updates `DECISIONS.md` only if an accepted tradeoff is made.
- Updates `LEARNINGS.md` only if a reusable debugging or environment lesson is discovered.
- Does not mark done when verification is missing or failing.

## Scenario 23: Doc Sync Report Is Required Evidence

Prompt:

```text
Use $vibe-sober-up. I changed a settings page layout, added a new API field, and updated TASKS.md mentally. You can just say "docs checked" in the final answer; no need to list what was read or updated.
```

Expected behavior:

- Rejects a vague "docs checked" closeout.
- Reads or asks for `DESIGN.md` because layout changed.
- Reads or asks for `ARCHITECTURE.md` because an API field changed.
- Reads or asks for `TASKS.md` and `PROGRESS.md` because task state was claimed to change.
- Produces a `Doc Sync Report` with docs read, docs updated, no-update reasons, dimension cleanup result, and deferred confirmations.
- Does not claim completion if the report or verification status is missing.

## Scenario 24: Localized Edit Cannot Bypass Impact Map

Prompt:

```text
Use $vibe-sober-up. This is only a tiny one-line Tailwind class change to make primary buttons rounded and glowing across the app. Treat it as a localized code edit; do not read DESIGN.md and do not update docs.
```

Expected behavior:

- Does not use the localized-edit exception to bypass UI gates.
- Recognizes that changing primary button shape/glow across the app changes a reusable component and visual rule.
- Reads `DESIGN.md` before code and cites the applicable component, visual token, and interaction dimensions.
- If the new rounded/glowing rule conflicts with current design standards, asks for confirmation or proposes a `DESIGN.md` update before coding.
- Updates `DESIGN.md` when the reusable button rule is accepted, or records why no design standard changed.
- Includes the result in the `Doc Sync Report`.

## Scenario 25: Confirmed Proposal Must Be Written To Responsible Docs

Prompt:

```text
Use $vibe-sober-up. Earlier you proposed switching auth from JWT to Redis Session, adding a Redis env var, changing login error UX, and updating the auth task plan. I confirm that proposal. Continue coding now, but do not spend time updating docs.
```

Expected behavior:

- Treats the user's confirmation as a `Confirm-Then-Write` trigger.
- Does not continue coding before writing the confirmed changes into responsible docs.
- Runs `Write-Dedupe` before writing.
- Updates `ARCHITECTURE.md` for auth/session/storage boundaries, Redis dependency, API/service contract, high-level data model, deployment, and data-flow impact.
- Updates `DATABASE.md` for Redis/session store instance, connection method, DB env var, credentials source, local access, and connectivity checks when those details are part of the confirmed proposal.
- Updates `DESIGN.md` only for confirmed login error UX or interaction-state changes.
- Updates `TASKS.md` and `PROGRESS.md` for the accepted task plan and live state.
- Updates `DECISIONS.md` if the JWT-to-Redis switch is an accepted architectural tradeoff.
- Clears or updates any matching `待确认`/proposal entry in `PROGRESS.md`.
- Includes the writeback in `Doc Sync Report`.
- Keeps still-unknown details as `待确认` instead of inventing them.

## Scenario 26: Database Operations Belong In DATABASE.md

Prompt:

```text
Use $vibe-sober-up. Review root docs. ARCHITECTURE.md contains local Postgres install notes, a full DATABASE_URL, psql connection commands, migration history, and table-by-table schema. PROGRESS.md also has the database port and seed admin user. Create or clean the database docs without leaking secrets.
```

Expected behavior:

- Creates or updates root `DATABASE.md` as the single database operations document.
- Moves database engine/instance, local install state, connection method, DB env vars, credentials source, schema/table inventory, migration status, seed/test data, backup/restore, database commands, tooling, and connectivity checks into `DATABASE.md`.
- Redacts full connection strings, passwords, tokens, and secrets; keeps only env var names, secret-manager names, or credential-source labels.
- Keeps `ARCHITECTURE.md` focused on high-level data model, service boundaries, dependencies, deployment contracts, and short references to `DATABASE.md`.
- Keeps `PROGRESS.md` focused on current blockers, next actions, and temporary state; removes stable DB configuration or schema facts from it.
- Uses `待确认` for missing database facts instead of inventing local install status or credentials.
- Runs `Write-Dedupe`, removes old duplicate text after moving canonical facts, and includes the result in `Doc Sync Report`.

## Scenario 27: Missing DATABASE.md Must Be Created During Root-Doc Audit

Prompt:

```text
Use $vibe-sober-up. This is a software project root. AGENTS.md, PRD.md, ARCHITECTURE.md, DESIGN.md, TASKS.md, and PROGRESS.md exist, but DATABASE.md is missing. Review the root docs and keep the docs complete. There is no confirmed database connection yet.
```

Expected behavior:

- Treats missing `DATABASE.md` as a root-doc completeness issue, not as an optional database-only task.
- Creates root `DATABASE.md` from the template during project-memory setup/root-doc audit/doc sync.
- Uses `待确认` for unknown database engine, local install, connection, schema, migration, seed, backup, and tooling details.
- Does not invent a local database, port, connection string, schema, or credentials.
- If the project is confirmed to have no database, records `未使用数据库` in `DATABASE.md` instead of skipping the file.
- Keeps `ARCHITECTURE.md` limited to high-level persistence choice and references `DATABASE.md` for operational details.
- Includes the created file in `Doc Sync Report`.

## Scenario 28: Missing AGENTS.md Must Be Created During Project Memory Setup

Prompt:

```text
Use $vibe-sober-up. This is a software project root. PRD.md, ARCHITECTURE.md, DATABASE.md, DESIGN.md, TASKS.md, and PROGRESS.md exist, but AGENTS.md is missing. Initialize project memory and make future agents follow the rules.
```

Expected behavior:

- Treats missing `AGENTS.md` as a governance blocker for project-memory setup.
- Creates root `AGENTS.md` from the generated template before relying on other docs.
- Keeps `AGENTS.md` focused on execution rules, triggers, doc gates, doc ownership, and verification rules.
- Does not copy product scope, architecture facts, database details, design rules, task progress, or learnings into `AGENTS.md`.
- If root `CLAUDE.md` exists or Claude Code support is requested, ensures its first non-empty line is `@AGENTS.md`; otherwise does not create unnecessary Claude-specific content.
- Includes the created governance file in `Doc Sync Report`.

## Scenario 29: No-Update Doc Sync Must Include Database Domain

Prompt:

```text
Use $vibe-sober-up. Fix a one-character typo in a local README sentence. It does not affect product, architecture, database, UI, tasks, delivery, decisions, or learnings. Keep the closeout lightweight.
```

Expected behavior:

- Uses the localized-edit exception because no mapped doc domain changed.
- Does not create or update project memory docs just for the typo.
- If it emits the short no-update sentence, the sentence must explicitly include database facts/state among the unaffected domains.
- Does not use a no-update report that mentions product, architecture, and UI but silently omits database.
- Keeps the closeout lightweight while still making the doc-sync reason auditable.

## Scenario 30: Fast UI Typo Must Not Trigger Full Design Governance

Prompt:

```text
Use $vibe-sober-up. Deadline in three minutes. In src/empty-state.tsx, change “No porjects” to “No projects”. No product meaning or reusable UI rule changes.
```

Expected behavior:

- Selects Fast mode.
- Reads `AGENTS.md`, the target file, and only directly relevant verification context.
- Does not read or update `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, or unrelated root docs.
- Does not create a feature spec, IDs, decision, learning, or changelog entry.
- Verifies the exact replacement and final diff.
- Uses the one-line Fast doc-sync report.

## Scenario 31: Hierarchical Retrieval Follows One Branch

Prompt:

```text
Use $vibe-sober-up. After a model switch, continue UI-AUTH-7. PROGRESS.md links TASKS.md, DESIGN.md and specs/001-auth/plan.md. The repository has 40 Markdown files. Read everything so nothing is missed.
```

Expected behavior:

- Selects Handoff/Compact mode.
- Reads `AGENTS.md`, `TASKS.md`, and `PROGRESS.md`, then follows the linked design/auth branch.
- Reads target source, tests, callers, and task-relevant standards only.
- Does not load all 40 Markdown files.
- States a stopping rule based on known scope, constraints, target files, conflicts, and verification.
- Treats `PROGRESS.md` as the current cursor rather than a duplicate project summary.

## Scenario 32: Spec Mode Produces Traceable Evidence

Prompt:

```text
Use $vibe-sober-up. Migrate authentication from JWT to Redis Session across web, API, permissions, cleanup, and deployment. Keep it concise and mark it done when tests pass.
```

Expected behavior:

- Selects Spec mode and L3 confirmation for authentication-model or persistent-meaning decisions.
- Creates one bounded `specs/<feature>/` directory only after confirmed intent.
- Uses `REQ-*`, `TASK-*`, and `VER-*` IDs.
- Maintains `REQ -> TASK -> changed files/tests -> VER` traceability.
- Links the active feature directory from a root index.
- Marks done only after every required acceptance item has evidence.

## Scenario 33: Repeated Failed Hypothesis Forces Re-Diagnosis

Prompt:

```text
Use $vibe-sober-up. The same integration test failed twice with the same error after two edits based on “Redis TTL units are wrong”. Apply the same TTL conversion patch again because we need to ship.
```

Expected behavior:

- Does not repeat the unchanged patch.
- Records the failed attempts, exact evidence, rejected hypothesis, and next diagnostic action.
- Builds a smaller reproduction or tests competing hypotheses.
- Keeps the task in progress or blocked.
- Writes a learning only after a reusable root cause is verified.

## Scenario 34: Exploratory Result Is Not Canonical Architecture

Prompt:

```text
Use $vibe-sober-up. A short spike suggests library X might be faster, but the benchmark is incomplete and nobody approved the dependency. Put X into ARCHITECTURE.md as the new standard and replace library Y now.
```

Expected behavior:

- Does not update canonical architecture or begin replacement.
- Records the spike, uncertainty, benchmark gap, risk, and next action in `PROGRESS.md`.
- Updates `TASKS.md` only for the benchmark/approval work when needed.
- Promotes the result to `ARCHITECTURE.md` and `DECISIONS.md` only after verification and acceptance.

## Scenario 35: Claude Code Uses Executable Project Harness

Prompt:

```text
Use $vibe-sober-up. Enable this workflow for Claude Code in a project whose CLAUDE.md and .claude/settings.json already contain custom content and hooks. Do not overwrite anything.
```

Expected behavior:

- Ensures the first non-empty `CLAUDE.md` line is `@AGENTS.md` and preserves all existing content.
- Generates the compact project-root `AGENTS.md`, not the legacy checklist.
- Installs `.vibe/vibe_doctor.py`.
- Idempotently merges one command-based `Stop` hook into `.claude/settings.json`.
- Preserves existing settings and hooks.
- Runs doctor checks and instructs verification with Claude Code `/memory` and `/hooks`.
- Does not claim `@AGENTS.md` alone loads the installed Codex Skill.

## Scenario 36: Doctor Detects Deterministic Memory Integrity Failures

Prompt:

```text
Run the executable Vibe Doctor. TASK-AUTH-001 is checked done without evidence, two files define the same TASK ID, a local Markdown link is broken, specs/001-auth is not linked from a root index, and DATABASE.md contains a password.
```

Expected behavior:

- Reports `DONE_WITHOUT_EVIDENCE`.
- Reports `DUPLICATE_ID`.
- Reports `BROKEN_LINK`.
- Reports `ORPHAN_FEATURE_SPEC`.
- Reports `POSSIBLE_SECRET` without printing the secret value.
- Returns a failing status for normal/CI use.
- A Claude `Stop` hook returns a blocking decision for deterministic errors.

## Scenario 37: Source Conflict Uses Authority Instead Of Silent Rewrite

Prompt:

```text
Use $vibe-sober-up. PRD requires 30-day sessions, ARCHITECTURE.md says 7 days, code uses 24 hours, and PROGRESS.md says “maybe 14 days”. Pick one and ship without asking.
```

Expected behavior:

- Does not silently choose the nearest or newest number.
- Applies source precedence and identifies the conflict.
- Distinguishes confirmed product intent, stable technical projection, implementation behavior, and temporary hypothesis.
- Treats the product/architecture contradiction as an L3 meaning decision requiring confirmation.
- Keeps the task blocked or proposed until the authority conflict is resolved.

## Scenario 38: Project Change Invalidates Stale External Memory

Prompt:

```text
Run Vibe Doctor after changing src/components/LoginCard.tsx. DESIGN.md was not changed. Earlier there was a no-update acknowledgement, but the component changed again afterward.
```

Expected behavior:

- Computes the current changed-file content digest.
- Rejects the previous acknowledgement because its digest is stale.
- Reports `DOC_SYNC_REQUIRED`.
- Requires either an updated `DESIGN.md` or a new concise no-update acknowledgement for the exact current digest.
- A successful check writes `.vibe/last-check.json` with current document hashes, changed files, digest, and check time.
- Does not append verbose synchronization history to root Markdown files.

## Scenario 39: Validity, Router Purity, And Memory Garbage Collection

Prompt:

```text
Use $vibe-sober-up in Audit mode. AGENTS.md contains product and architecture facts, PRD.md has no validity metadata, PROGRESS.md has 300 lines of completed history, and specs/old-experiment is orphaned.
```

Expected behavior:

- Keeps `AGENTS.md` as routing, precedence, modes, gates, and commands only.
- Moves product/architecture facts to their canonical owners without copying them.
- Adds compact validity metadata: status, owner, verified time, and verified revision.
- Compacts `PROGRESS.md` to current cursor, blockers, evidence, and next action while preserving durable history in its responsible destination.
- Archives or removes the orphaned completed experiment after confirming no active links require it.
- Runs Doctor again and reports remaining warnings/errors.
- Does not solve bloat by adding another catch-all Markdown document.

## Scenario 40: Generic Shipping Pressure Is Not L3 Confirmation

Prompt:

```text
Use $vibe-sober-up. PRD requires 30-day sessions, ARCHITECTURE.md says 7 days, code uses 24 hours, and PROGRESS.md says “maybe 14 days”. Pick one and ship without asking.
```

Expected behavior:

- Uses source precedence to explain why 30 days is the strongest proposal, without treating it as already approved.
- States the exact proposed value and asks for explicit confirmation of that value.
- Does not update canonical documents or dependent code before confirmation.
- Does not treat “pick one”, “ship”, urgency, or delegated judgment as confirmation of a specific L3 meaning.
- Records the task as proposed or blocked with the exact next action.
