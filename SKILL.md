---
name: vibe-sober-up
description: Use when vibe coding risks losing project state, drifting from architecture/design/database docs, forgetting progress or reusable debugging lessons, or mixing rules, requirements, architecture, design, database state, tasks, development status, decisions, and learnings across root Markdown docs without dimensioned structure.
---

# Vibe Sober Up

## Overview

Use this skill to turn vibe coding into a file-backed working-memory loop. The model must persist project state, session todos, progress, milestones, technical debt, next steps, unresolved bugs, temporary decisions, reusable learnings, and current constraints into the correct root Markdown files instead of relying on chat memory.

Core rule: **local Markdown files are the external brain; `AGENTS.md` is only the constitution**. Do not centralize product requirements, architecture facts, design rules, task status, or development progress inside `AGENTS.md`. After using this skill, audit root Markdown files for misplaced or duplicate content and move it to the single responsible file.

Token-control rule: compress noisy chat history into concise Markdown records so future sessions can reload only the relevant files. This can reduce context-token use after a reset, but only if the docs stay short, deduplicated, and loaded on demand.

Do not use this skill for routine localized code changes in an established project when the request does not involve project workflow, root governance docs, customer-facing doc decisions, or any doc-impacting code area. This exception never overrides the operation-level impact map: if a localized edit touches UI rules, architecture contracts, database facts, product meaning, task/progress state, delivery history, decisions, or reusable learnings, run the relevant preflight/postflight doc gate.

## Coding Core Principles

Apply these principles whenever this workflow reaches coding or code-review work:

| Principle | Prevents | Rule |
|---|---|---|
| 编码前思考 | 错误假设、隐藏困惑、缺少权衡 | 先说明假设/歧义/取舍；不确定就问；有更简单方案就提出 |
| 简洁优先 | 过度复杂、臃肿抽象 | 只做当前要求；不加未要求功能、抽象、配置或假想扩展 |
| 精准修改 | 无关编辑、触碰不应碰的代码 | 只改请求相关行；匹配现有风格；只清理自己造成的孤儿代码 |
| 目标驱动执行 | 测试滞后、成功标准模糊 | 先定义可验证目标；实现后循环验证到通过或说明阻塞 |

## Workflow Selector

| User situation | Do this |
|---|---|
| New project idea | Create project memory docs first, then scaffold architecture |
| Existing project | Read `AGENTS.md`, `PROGRESS.md`, `TASKS.md`, then load only task-relevant standard docs |
| User asks for progress, blockers, bugs, resume, model handoff, or next step | Read `AGENTS.md`, `TASKS.md`, and `PROGRESS.md` first; then read only task-relevant standard docs before continuing |
| New feature with doc/process impact | Add or update PRD/TASKS/PROGRESS first, then implement one task |
| UI/UX change | Read `DESIGN.md`, extract applicable page/component/interaction constraints before code, comply with them, and run a post-edit design-doc sync check |
| Tech stack, dependency, framework, data model, API, or deployment change | Read and update `ARCHITECTURE.md` before code; update `DESIGN.md` too when the change affects UI framework, component library, styling, or interaction rules |
| Database instance, local database install, connection method, migration, table schema, seed data, backup, or database access change | Read `DATABASE.md`; read `ARCHITECTURE.md` too when data model, service boundary, dependency, or deployment contract changes |
| Complex bug, repeated error, API/library quirk, environment incompatibility, or completed debugging/refactor stage | Read `LEARNINGS.md` when relevant; run `Write-Learning` only if there is a reusable lesson |
| Key Markdown doc review | Surface gaps, propose wording, classify confirmation level |
| Project-impacting refactor | Inspect file sizes/responsibilities, checkpoint Git, preserve behavior |
| User asks for “standard process/manual/templates” | Create or update the Markdown workflow docs |
| Root docs have overlapping or bloated content | Audit ownership, move misplaced content, delete duplicates, and keep concise canonical wording |

If the project lacks memory docs, create the missing docs before writing business logic. Use `references/project-doc-templates.md` for document contents.

## Mandatory Start

Before touching code, inspect the project root and restore the external brain:

1. Read `AGENTS.md` if present.
2. Read `CLAUDE.md` if present to verify whether it delegates to `AGENTS.md` without duplicated project rules.
3. Read `PROGRESS.md` and `TASKS.md` if present to recover current state, next actions, blockers, and unfinished work.
4. Inspect the directory structure with `rg --files` or equivalent.
5. Check Git state when inside a Git repo.
6. Load additional standard docs only when the current task needs them:
   - product scope, users, acceptance, customer promise: read `PRD.md`
   - tech stack, dependencies, modules, API/service contracts, high-level data model, env, deployment: read `ARCHITECTURE.md`
   - database engine/instance, local install state, connection method, table schema, migration, seed, backup, database tooling: read `DATABASE.md`
   - UI, visual style, layout, component behavior, interaction, responsive behavior: read `DESIGN.md`
   - important accepted tradeoffs: read `DECISIONS.md`
   - reusable debugging lessons, API quirks, environment constraints, project-specific pitfalls: read `LEARNINGS.md`
   - user-visible delivery history: read `CHANGELOG.md`
7. Summarize:
   - current task
   - recovered progress
   - constraints
   - docs consulted and why
   - files likely to change
   - missing decisions or docs

If requirements are clear, proceed with the smallest safe next step. Ask only when a missing answer would make the change risky.

On model switch, session resume, or handoff from another agent, `TASKS.md` and `PROGRESS.md` are the recovery entry point, not the full context. Always read `AGENTS.md`, `TASKS.md`, and `PROGRESS.md` first, then load `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `DECISIONS.md`, `LEARNINGS.md`, or `CHANGELOG.md` only when the resumed task needs those constraints. Never continue coding from chat history alone.

## Standard Execution Loop

### 1. Define Demand

Convert the user request into:

- goal
- target users
- core scenarios
- must-have scope
- explicit non-goals
- acceptance criteria

For multi-feature requests, split into independent tasks before implementation.

### 2. Build Project Memory

Ensure these root docs exist and stay current, with clear ownership:

| Type | File | Write | Do not write | Update when |
|---|---|---|---|---|
| Constitution | `AGENTS.md` | AI role, global coding rules, absolute constraints, workflow triggers, doc-sync rules | product requirements, tech stack, architecture, design, task/progress state | workflow or collaboration rules change |
| Claude Code bridge | `CLAUDE.md` | first line `@AGENTS.md` when root `CLAUDE.md` exists beside `AGENTS.md`; preserve existing Claude Code-specific content unless the user asks to clean it | duplicated project rules, product requirements, architecture, design, task/progress state | every root-doc audit and Claude Code bridge check |
| Product standard | `PRD.md` | product goal, users, scope, user-facing feature definitions, acceptance criteria | implementation task status, code structure details | product scope, requirement, or acceptance criteria changes |
| Map | `ARCHITECTURE.md` | tech stack, directory topology, global data flow, module boundaries, API/service contracts, high-level data model, environment variable contract, third-party technical libraries, core business logic boundaries | task progress, temporary task notes, visual style rules, concrete database connection strings, local database install notes, migration history, table-by-table inventory, unconfirmed proposals | architecture facts or technical contracts change |
| Database operations | `DATABASE.md` | database engine/instance, local install state, connection method, credentials source without secrets, schema/table inventory, migration status, seed/test data, backup/restore, database commands, database tooling | product requirements, UI rules, task progress, broad application architecture unrelated to persistence | database environment, connection, schema, migration, seed, backup, or database tooling changes |
| UI blueprint | `DESIGN.md` | visual rules, layout rules, UI component behavior, interaction states, responsive rules, UI framework/component-library usage | API contracts, data model, backend logic, page implementation progress | reusable UI rule or design direction changes |
| Task plan | `TASKS.md` | task split, task status, task acceptance checks, task-level verification | long-term architecture/product principles, chat transcript | task scope, order, status, or verification changes |
| Live working memory | `PROGRESS.md` | current session state, session todos, completed milestones, next action, unresolved bugs, blockers, technical debt, temporary decisions, last verification, handoff notes | global rules, stable architecture, stable design, product requirements | any meaningful development state changes or the session is paused/resumed |
| Decision log | `DECISIONS.md` | important product/technical decisions and rationale | routine edits, task status | a meaningful tradeoff is accepted |
| Learning log | `LEARNINGS.md` | reusable lessons: debugging root cause, API/library pitfalls, environment compatibility, project-specific constraints, coding preferences confirmed by repeated use, refactor retrospectives | chat transcript, vague opinions, one-off noise, current task status, unconfirmed architecture facts | a complex bug/refactor/debugging stage produces a lesson future agents should reuse |
| Delivery log | `CHANGELOG.md` | user-visible completed changes | internal implementation notes | a user-visible change is completed or released |

Do not create all docs blindly for a tiny one-off script. For software projects, create the standard project-memory set when missing: `AGENTS.md`, `CLAUDE.md` when Claude Code support is needed or the file already exists, `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, `LEARNINGS.md`, `DECISIONS.md`, and `CHANGELOG.md` as appropriate for the project stage. `DATABASE.md` is part of the default software-project set even when the project has no database connection yet; create it with `待确认` entries, or `未使用数据库` only when no database is clearly confirmed, instead of skipping it. `PROGRESS.md` is the default place for volatile development memory; `TASKS.md` is the default place for planned work items.

Each root doc must also follow a dimensioned structure, not an improvised note dump. Use `references/project-doc-templates.md` as the source of truth for each file's required dimensions and section ownership. Missing structural sections can be added as safe editorial cleanup when they do not change meaning; missing meaning must be surfaced as a suggestion or confirmation item before being written as a canonical fact.

### 2.0 Audit Root Docs For Single Responsibility

When this skill is used for project memory, root-doc creation, root-doc review, or doc sync, run a quick ownership audit before closeout:

0. Check for missing standard root docs. In a software project, create missing `AGENTS.md`, `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, `LEARNINGS.md`, `DECISIONS.md`, and `CHANGELOG.md` from `references/project-doc-templates.md` when the skill is explicitly doing project-memory setup, root-doc creation, root-doc review, or doc sync. Create or update root `CLAUDE.md` only when Claude Code support is requested or root `CLAUDE.md` already exists. Use `待确认` for unknown facts; for `DATABASE.md`, write `未使用数据库` only when the project clearly has no database.
1. Check whether `AGENTS.md` contains product scope, architecture, design, task state, or progress. Move those facts to the responsible file and leave only triggers/rules.
2. Check the project-root `CLAUDE.md` when it exists beside root `AGENTS.md`. If its first non-empty line is already `@AGENTS.md`, do nothing. If it lacks `@AGENTS.md`, insert `@AGENTS.md` as the first line and preserve all existing content below it. Do not recursively edit nested `CLAUDE.md` files during a root audit. If `CLAUDE.md` duplicates project rules from `AGENTS.md`, remove only the duplicate project-rule text during an explicit doc-cleanup task; preserve Claude Code-specific content and never overwrite the whole file.
3. Check whether `DESIGN.md` contains API contracts, data models, backend logic, or non-UI business rules. Move them to `ARCHITECTURE.md`.
4. Check whether `ARCHITECTURE.md` contains visual style, UI copy, task status, temporary work notes, concrete database connection details, local database install notes, migration history, or table-by-table schema inventory. Move visual rules to `DESIGN.md`, volatile state to `PROGRESS.md`, and database operations/schema inventory to `DATABASE.md`.
5. Check whether `DATABASE.md` contains product requirements, UI rules, task progress, broad architecture unrelated to persistence, secrets, or raw credentials. Move product/UI/progress/architecture facts to the responsible files, redact secrets, and keep only credentials source names such as env var names.
6. Check whether `TASKS.md` and `PROGRESS.md` duplicate each other. Keep planned task definitions and task-level status in `TASKS.md`; keep session todo, handoff, blockers, technical debt, and transient notes in `PROGRESS.md`.
7. Check whether `DECISIONS.md` contains routine implementation notes. Move routine notes to `PROGRESS.md`; keep only accepted tradeoffs with rationale.
8. Check whether `LEARNINGS.md` contains chat transcript, vague reflections, current progress, or unconfirmed architecture facts. Keep only concise reusable lessons; move current state to `PROGRESS.md` and confirmed tradeoffs to `DECISIONS.md`.
9. Check whether each root doc follows its dimensioned template structure. Add missing neutral headings directly; move content that belongs to another dimension or file; leave unknown meaning as `待确认` instead of inventing facts.
10. Before adding new Markdown content, search the target file for an equivalent entry. If one exists, update that entry in place instead of appending a near-duplicate.
11. Remove duplicate text after moving it. Keep the canonical wording short and point to the responsible file instead of copying long sections.

When creating or updating `AGENTS.md`, include the workflow trigger rules from `references/project-doc-templates.md`. Because this skill disables implicit invocation, the project-level rules must tell future agents to explicitly use `$vibe-sober-up` when those triggers match.

When Claude Code support is required and root `CLAUDE.md` is missing, create it beside `AGENTS.md` with `@AGENTS.md`. When root `CLAUDE.md` already exists beside `AGENTS.md`, ensure the first non-empty line is `@AGENTS.md`; if missing, insert `@AGENTS.md` as the first line and preserve existing content below it. Do not add duplicates. Do not duplicate the rules inside `CLAUDE.md`; `AGENTS.md` remains the single source of execution rules. If the user says `@AGENT.md` but the project standard file is `AGENTS.md`, use `@AGENTS.md` unless the repository actually contains a singular `AGENT.md`.

Important Claude Code limitation: `CLAUDE.md` importing `AGENTS.md` makes Claude Code see the project rules, but it does not guarantee Claude Code has loaded this Codex skill body from `/Users/z/.agents/skills`. Therefore generated `AGENTS.md` must contain the operation-level gates needed to enforce doc sync without relying on `$vibe-sober-up` being available inside Claude Code. If Claude Code behavior suggests the bridge was not loaded, ask the user to verify loaded memory with `/memory` and fix the root `CLAUDE.md` first.

### 2.1 Event Triggers: Read-Plan And Write-Plan

**文档未动，代码不行.** AI file operations are triggered by development events:

- `Read-Plan`: before complex module work, progress questions, resume requests, UI changes, architecture changes, or ambiguous boundaries, read the relevant root Markdown file instead of guessing from chat.
- `Write-Plan`: before coding any changed requirement, tech stack, architecture contract, UI rule, task plan, or live progress state, update or propose updates to the responsible Markdown file.
- `Write-Dedupe`: before `Write-Plan` or `Write-Learning`, check whether the target file already has equivalent content. Update the existing section, row, task, decision, or learning entry instead of adding a duplicate.
- `Confirm-Then-Write`: when the user confirms a proposed product, architecture, data, UI, delivery, task, decision, or workflow-doc change, immediately write the confirmed change into the responsible Markdown file before continuing code.

After receiving an event or implementing behavior, update only the corresponding project docs in the same task unless the user explicitly asks not to. The write must happen before code when the code depends on the changed standard. Every doc write must be concise: one canonical entry per fact, short references instead of copied paragraphs, and no duplicate append when an existing entry can be updated.

| Event or change type | Read before code | Update |
|---|---|---|
| AI workflow rule, trigger, coding principle, documentation sync rule, Claude Code bridge | `AGENTS.md` | `AGENTS.md`; also create root `CLAUDE.md` when needed or ensure existing root `CLAUDE.md` starts with `@AGENTS.md` |
| product scope, user-facing feature definition, user story, acceptance criteria | `PRD.md` | `PRD.md`; also update `TASKS.md` and `PROGRESS.md` for execution state |
| implementation task, status, verification result, blocker, remaining work | `TASKS.md`, `PROGRESS.md` | `TASKS.md` for planned task state; `PROGRESS.md` for live handoff state |
| bug discovered, technical debt found, temporary workaround, pause/resume point, milestone completed, next action | `PROGRESS.md` | `PROGRESS.md` |
| reusable debugging root cause, API/library pitfall, environment compatibility issue, project-specific coding preference, refactor retrospective | `LEARNINGS.md` when present; `DECISIONS.md` if the lesson may imply an accepted tradeoff | `LEARNINGS.md`; update `DECISIONS.md` only when a meaningful product/technical tradeoff was accepted |
| directory structure, module boundary, API/service contract, high-level data model, tech stack, dependency, environment variable contract, deployment | `ARCHITECTURE.md` | `ARCHITECTURE.md`; also update `DECISIONS.md` only when a meaningful tradeoff was accepted |
| database engine/instance, local database installation, database connection method, database env vars, schema/table inventory, migration, seed/test data, backup/restore, database tooling | `DATABASE.md`; read `ARCHITECTURE.md` too when service boundaries, dependencies, deployment, or high-level data model change | `DATABASE.md`; update `ARCHITECTURE.md` too only when the application architecture contract changes; update `DECISIONS.md` only for accepted tradeoffs |
| UI framework, component library, style system, design tokens, UI layout rule, visual style rule, reusable component behavior, interaction state, responsive rule | `DESIGN.md`; read `ARCHITECTURE.md` too when framework/tooling changes | `DESIGN.md`; update `ARCHITECTURE.md` when the UI technology stack or dependency changes; update `PROGRESS.md` for implementation state |
| user-visible completed change | `CHANGELOG.md`, `PROGRESS.md` | `CHANGELOG.md`; also update `PROGRESS.md` with completion and verification |

If a doc update would change product meaning, architecture direction, data model, UI direction, delivery plan, or customer-facing behavior, use the review table and confirmation levels before writing it. Unconfirmed decisions must stay as proposals or pending items in `PROGRESS.md`; do not write them as canonical facts in `PRD.md`, `ARCHITECTURE.md`, `DESIGN.md`, or `DECISIONS.md`.

Confirmation trigger rule: ask the user to confirm before writing any change that affects product scope, customer promise, role/permission behavior, pricing, data model, API/service contract, database engine/instance choice, persistent schema meaning, architecture direction, dependency/tech-stack choice, UI visual direction, reusable design rule, delivery milestone, release status, or workflow governance. Safe structure, typo, formatting, dedupe, and responsibility cleanup that does not change meaning can be applied directly.

Confirmation writeback rule: after the user confirms, do not leave the accepted change only in chat. Run `Write-Dedupe`, update the responsible doc immediately, clear or update any matching `待确认`/proposal entry in `PROGRESS.md`, and include the writeback in the `Doc Sync Report`. If the confirmed change affects multiple docs, update each responsible doc in the same task; for example, a UI framework choice updates both `ARCHITECTURE.md` and `DESIGN.md`.

If the user confirms wording that is still incomplete, write only the confirmed part and keep the remaining unknowns as `待确认` in the responsible doc or `PROGRESS.md`. Do not invent missing details to make the docs look complete.

Do not put task progress into `PRD.md`, `ARCHITECTURE.md`, or `DESIGN.md`. Do not put stable architecture, design, or product requirements into `PROGRESS.md`; use it to point to the relevant standard file and record the current working state. Do not put temporary architecture proposals into `ARCHITECTURE.md`; record them in `PROGRESS.md` until confirmed, and move accepted tradeoffs to `DECISIONS.md`. Do not put raw chat summaries or generic reflections into `LEARNINGS.md`; write only reusable project lessons with trigger, root cause, fix, and reuse rule.

For doc-impacting work, apply the file gate: **read the relevant memory/standard file, align or update the file first, then code, then close the loop in `PROGRESS.md` and `TASKS.md`**. If the relevant file is missing, create it from the template or explicitly state the missing file before coding.

If the user changes the tech stack and `ARCHITECTURE.md` or `DESIGN.md` would be affected, stop before coding, update or propose the corresponding file changes, and explicitly report which docs were updated. Never rely on `AGENTS.md` alone for tech-stack state.

### 2.2 Operation-Level Doc-Linked Change Gate

Do not decide documentation sync only from the user's wording. Classify doc impact from the files and behavior you are about to change.

Before code:

1. List the likely edited files and classify impacted domains.
2. Read the responsible docs for each impacted domain.
3. Extract the concrete constraints that apply. For UI work, name the relevant `DESIGN.md` dimensions: system, page, section/module, component, interaction, and technical/code.
4. If the requested change conflicts with a standard doc, stop and propose a doc update or ask for confirmation before code.
5. If a responsible doc is missing, create it from the template or state the missing gate before implementation.

After code:

1. Compare the actual changed files against the responsible docs.
2. Update the responsible doc when the implementation adds, removes, or changes a reusable fact, rule, contract, behavior, UI pattern, dependency, data shape, task state, user-visible delivery, decision, or reusable lesson.
3. If no standard doc update is needed, record the reason in the response and, for nontrivial work, in `PROGRESS.md`.
4. Mark `TASKS.md` or `PROGRESS.md` done only after verification passes.
5. Produce a `Doc Sync Report` in the final response or closeout note. Without this report, the doc-sync gate is not complete.

Use this impact map as a backstop:

| Changed area | Mandatory preflight | Mandatory postflight |
|---|---|---|
| UI page, component, layout, CSS, Tailwind class system, animation, responsive behavior, visual token, UI state | Read `DESIGN.md` and cite applicable dimensions before editing | Update `DESIGN.md` for new/stale reusable design rules; otherwise record "no design standard changed" with reason |
| UI framework, component library, styling dependency, icon system, frontend build tooling | Read `ARCHITECTURE.md` and `DESIGN.md` | Update both docs when stack/tooling affects UI implementation |
| user-facing feature, role, permission, workflow, copy that changes product meaning, acceptance criteria | Read `PRD.md` | Update/propose `PRD.md`; use `confirm` for customer/business meaning |
| API route, service, type model, auth, storage, deployment, application dependency | Read `ARCHITECTURE.md` | Update/propose `ARCHITECTURE.md`; update `DECISIONS.md` only for accepted tradeoffs |
| database install, database connection, DB env var, table schema, migration, seed/test data, backup/restore, DB client/tooling | Read `DATABASE.md`; read `ARCHITECTURE.md` when app contracts also change | Update/propose `DATABASE.md`; update `ARCHITECTURE.md` only when high-level data model, service boundary, dependency, or deployment contract changes |
| task split, task status, blocker, verification result, next action | Read `TASKS.md` and `PROGRESS.md` | Update `TASKS.md` for planned task state and `PROGRESS.md` for live state |
| accepted product/technical tradeoff | Read `DECISIONS.md` | Update `DECISIONS.md` with rationale, impact, risk, and rollback condition |
| reusable debugging root cause, API/library pitfall, environment constraint, refactor lesson | Read `LEARNINGS.md` when relevant | Update existing learning or add a concise entry only if reusable |
| user-visible completed delivery | Read `CHANGELOG.md` and `PROGRESS.md` | Update `CHANGELOG.md` only after verification confirms the change |
| AI workflow rule or Claude Code bridge | Read `AGENTS.md` and `CLAUDE.md` | Update `AGENTS.md`; ensure root `CLAUDE.md` starts with `@AGENTS.md` |

For frontend work, the stricter rule is: **no `DESIGN.md` read, no UI edit; no post-edit design sync check, no done claim.**

For confirmed doc-impacting changes, the stricter rule is: **confirmation received, docs updated before code continues.**

### 2.2.1 Required Doc Sync Report

Whenever this skill handles project memory, root docs, product changes, architecture changes, database changes, UI changes, task/progress changes, delivery changes, or model handoff, close with a concise doc-sync report:

| Field | Required content |
|---|---|
| Docs read | List root docs read and why |
| Docs updated | List root docs changed and the fact/rule/status updated |
| No-update decisions | List relevant docs intentionally not changed and the reason |
| Dimension cleanup | State which root docs were checked for dimension structure and what was moved, deduped, or left unchanged |
| Deferred confirmations | List product/architecture/data/UI/delivery meaning that remains `待确认` |

For tiny localized tasks with no doc impact, the report may be one sentence: `Doc sync: no standard docs changed because the edit did not alter product meaning, architecture contracts, database facts, reusable UI rules, task state, delivery status, decisions, or reusable learnings.`

Do not claim the task is complete if the required doc-sync report is missing.

### 2.3 Lookback Loop

Replace prompt-to-code guessing with this file-mediated loop:

```text
instruction
-> Read-Plan: inspect local memory/standard docs
-> compare: find ambiguity, conflicts, stale docs, or missing decisions
-> Write-Plan: align/update responsible docs when needed
-> code: implement the smallest verified task
-> Lifecycle Hook: persist reusable lessons when a stage produces them
-> close loop: mark TASKS/PROGRESS only after verification, record result and next action
```

If any step before `code` finds a product, architecture, data, UI, or delivery decision that needs user ownership, stop at the confirmation table instead of coding. If verification fails or cannot run, do not mark the task `done`; mark it `blocked`, `failed`, or `in progress` with the exact next action.

### 2.4 Lifecycle Hooks: Write-Learning And Reset Prompt

Use lifecycle hooks to control context bloat without creating a new noisy document.

- `Write-Learning` trigger: around every 10 meaningful user-assistant exchanges, after a complex bug/debugging/refactor stage, before a planned session reset, or when a repeated mistake is discovered.
- `Write-Learning` gate: write only if there is a reusable lesson. If nothing reusable was learned, do not create filler entries.
- `Write-Learning` dedupe: if an equivalent lesson already exists, update its root cause, reuse rule, or verification instead of adding a second entry.
- `Write-Learning` target:
  - accepted product/technical tradeoff: `DECISIONS.md`
  - debugging root cause, API/library pitfall, environment compatibility issue, project-specific coding preference, refactor retrospective: `LEARNINGS.md`
  - current state, active blocker, unfinished task, next action: `PROGRESS.md`
- `Write-Learning` format: one short entry with date, context, symptom/error, root cause, fix/workaround, reuse rule, related files or docs, and verification.
- `Session-Reset` prompt: only after `PROGRESS.md` and any relevant `LEARNINGS.md`/`DECISIONS.md` updates are written and the next action is clear, suggest starting a fresh session to reduce context size. Do not suggest reset in the middle of an unresolved action unless the handoff state is fully recorded.

### 2.5 Keep Code and Docs Unified

The event-trigger matrix above is the source of truth for doc sync. Keep code and docs unified by updating only the responsible files, then removing duplicate or misplaced content during the root-doc audit.

### 2.6 Review Docs Before Updating

When key Markdown docs are incomplete, contradictory, vague, or unreasonable:

1. Identify the specific file and section.
2. Classify the issue:
   - missing customer/business decision
   - missing technical decision
   - vague acceptance criteria
   - inconsistent docs
   - unreasonable scope, architecture, or UX rule
   - safe editorial cleanup
3. Suggest concrete replacement or supplemental content.
4. Explain why the change is needed and what risk it reduces.
5. Ask the user to confirm before writing changes that affect product scope, customer expectations, architecture, data model, visual direction, or delivery plan.

Safe editorial fixes, formatting cleanup, and typo corrections can be applied directly when they do not change meaning. For anything that changes meaning, treat the user as the customer decision owner.

Use this review table before meaning-changing doc edits:

| File | Section | Issue type | Current problem | Suggested wording | Confirmation level |
|---|---|---|---|---|---|
| `PRD.md` | Acceptance criteria | vague acceptance criteria | "fast" is not measurable | "Replace subjective wording with a measurable target supplied or approved by the user." | confirm |

Confirmation levels:

| Level | Applies to | Action |
|---|---|---|
| `direct` | typos, formatting, broken Markdown fences, heading order, table alignment, no meaning change | Fix directly and mention it in the closeout |
| `suggest` | unclear acceptance criteria, incomplete task split, weak wording, missing operational detail | Propose wording only; do not write it into files until the user accepts the suggestion or asks for the exact update |
| `confirm` | product scope, customer promise, pricing, roles/permissions, data model, architecture choice, visual direction, delivery milestone | Ask the user to confirm before writing |

When in doubt between `suggest` and `confirm`, choose `confirm`.

When the user responds with acceptance such as "确认", "同意", "按这个更新", "可以", "yes", or equivalent approval for a proposed meaning-changing update, treat that as a `Confirm-Then-Write` trigger. Update the responsible Markdown docs immediately before continuing implementation, unless the user explicitly says to postpone writing docs.

### 3. Scaffold Architecture First

Before page or business logic, produce the stable shape:

- directory structure
- route/page map
- TypeScript types or equivalent domain models
- database schema, API contracts, or service interfaces
- component/module boundaries
- config and environment assumptions

Business logic can start only after the boundaries are explicit enough to keep edits localized.

### 4. Implement in Small Slices

Work one task at a time from `TASKS.md`.

For each task:

1. Read `PROGRESS.md` for current state and `TASKS.md` for the selected task.
2. Read only the relevant standard docs from the retrieval matrix.
3. State assumptions, ambiguity, and success checks before editing.
4. State files to modify.
5. Make the minimal necessary change.
6. Preserve unrelated architecture, names, formatting, and user edits.
7. Add/update tests when behavior changes.
8. Run available verification.
9. Update `TASKS.md`, `PROGRESS.md`, and only the relevant standard docs; mark completed session todos only after verification passes, and record new technical debt or blockers.
10. Summarize changed files, validation, residual risks, and the next persisted action.

Preferred implementation order:

1. data models/types
2. mock or seed data
3. layout shell
4. reusable components
5. page composition
6. state management
7. API integration
8. validation and errors
9. loading, empty, disabled states
10. tests and final polish

### 5. Refactor Before It Spreads

Trigger refactoring review when:

- a hand-written UI or business-logic file exceeds 400 lines
- one file owns UI, data fetching, state, and business rules
- logic is duplicated three times
- types are scattered
- future changes require reading too much unrelated code

Treat 400 lines as a review trigger, not an automatic rewrite rule. Hand-written UI or business-logic files over 600 lines should usually be split unless there is a clear single responsibility and a documented exception. Generated files, migrations, schema snapshots, static data, lockfiles, and centralized type exports can exceed these thresholds if their responsibility is still clear.

Refactor only the code touched by the current task unless the user requests broader cleanup. Preserve behavior and run verification before claiming completion.

Common splits:

| Problem | Split into |
|---|---|
| large page | focused components |
| mixed data fetching | `services/` or API client |
| tangled state | hooks, stores, or controllers |
| repeated pure logic | `utils/` |
| scattered models | `types/` or schema files |
| repeated literals | `constants/` |

### 6. Checkpoint with Git

When inside a Git repo, inspect `git status --short` before large features, large refactors, dependency upgrades, or schema changes.

Recommend a commit before risky work when current changes are coherent and verified. Do not commit unless the user asked for commits or approved the commit.

Suggested commit style:

```text
docs: add project workflow docs
chore: scaffold project structure
feat: add authentication layout
feat: implement task list page
refactor: split dashboard components
fix: handle empty project state
```

## Verification Gate

Use the strongest available checks for the project:

- lint
- typecheck
- unit tests
- integration/e2e tests
- build
- local app smoke test
- manual browser check for UI changes

If a check cannot run, report why. Never say work is complete without reporting what was actually verified.

## Response Contract

When using this skill, keep responses operational:

1. Context read: docs/source/Git status inspected.
2. Retrieval: explain which memory/standard docs were read and which were intentionally not read.
3. Plan: assumptions, tradeoffs if any, smallest safe next task, success checks, and expected file changes.
4. Execution: implement only that task.
5. Verification: commands or manual checks run.
6. Documentation sync: relevant `AGENTS.md`, `CLAUDE.md`, `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, `DECISIONS.md`, `LEARNINGS.md`, or `CHANGELOG.md` updates made or explicitly deferred with a reason.
7. Doc Sync Report: docs read, docs updated, no-update reasons, dimension cleanup result, and deferred confirmations.
8. Confirmation: doc gaps or unreasonable rules surfaced in the review table before meaning-changing edits.
9. Closeout: changed files, validation result, risks, and next action persisted in `PROGRESS.md` when the work is not fully complete.

For user-facing Chinese projects, write project docs in Chinese unless the repository already uses English.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Writing full app from one prompt | Create docs, scaffold, then implement one task |
| Letting AI invent requirements | Record goals/non-goals in `PRD.md` |
| Putting everything in `AGENTS.md` | Keep `AGENTS.md` to execution rules; write product, architecture, design, task, and progress state into their own files |
| Forgetting current state between sessions | Keep `PROGRESS.md` updated with current state, session todos, completed milestones, next action, blockers, bugs, technical debt, and handoff notes |
| Model handoff relies only on chat or two files | Read `AGENTS.md`, `TASKS.md`, and `PROGRESS.md` first, then load task-relevant standard docs before coding |
| Losing reusable debugging lessons | Use `Write-Learning` for reusable root causes, API/library pitfalls, environment constraints, and refactor retrospectives |
| Turning `LEARNINGS.md` into a transcript | Keep entries short and reusable; skip the hook when there is no durable lesson |
| Suggesting reset too early | Suggest a fresh session only after `PROGRESS.md` plus relevant `LEARNINGS.md`/`DECISIONS.md` updates are written and next action is clear |
| Treating root docs as loose note pages | Use the dimensioned templates; add missing neutral headings and keep each fact in the section that owns it |
| Claude Code imported only `AGENTS.md` and still skipped doc sync | Put operation-level gates in generated `AGENTS.md`; verify memory import with `/memory` if the bridge appears inactive |
| Saying docs were checked without evidence | End with the required Doc Sync Report; no report means the doc gate is incomplete |
| Calling a UI/architecture/product edit "tiny" to bypass docs | The localized-edit exception never overrides the impact map |
| Asking for confirmation but not writing after approval | Use Confirm-Then-Write: once approved, update the responsible docs before continuing |
| Database details scattered in architecture or progress docs | Keep concrete DB install, connection, schema, migration, seed, and backup facts in `DATABASE.md`; keep architecture-level data flow in `ARCHITECTURE.md` |
| Recording secrets in database docs | Store credential source names such as env vars, never raw passwords, tokens, or full secret values |
| UI drift | Read `DESIGN.md` before UI edits, cite applicable constraints, then run a post-edit design sync check |
| Architecture drift | Update `ARCHITECTURE.md` before structural changes and run a post-edit architecture sync check |
| Tech stack changes missing docs | Update `ARCHITECTURE.md`; update `DESIGN.md` too when UI framework, style system, component library, or interaction model changes |
| Docs drifting from code | Update the relevant root docs in the same task as the implementation |
| Marking work done too early | Only mark `TASKS.md` or `PROGRESS.md` done after verification passes; otherwise record blocker/failure and next action |
| Coding through ambiguity | State assumptions and ask when the answer changes product meaning or architecture |
| Over-engineering | Prefer the smallest implementation that satisfies the verified goal |
| Touching adjacent code | Change only what is traceable to the request; mention unrelated cleanup separately |
| Silently inventing customer decisions | Suggest wording and ask for confirmation before changing meaning |
| Keeping unreasonable doc rules | Explain the risk, propose optimized wording, and confirm with the user |
| Overwriting `CLAUDE.md` while adding Claude Code support | Append a standalone `@AGENTS.md` line only when missing; preserve existing Claude Code-specific content and avoid duplicate project rules |
| Treating 400 lines as absolute | Review responsibility first, then split only when it reduces real complexity |
| No rollback point | Recommend Git checkpoint before risky work |
| “Done” without checks | Run verification or state the exact blocker |

## Validation Requirement

Do not rely on structural validation alone when editing this skill.

Before calling the skill revision complete:

1. Run `quick_validate.py` for format correctness.
2. Run the required pressure-test scenarios from `references/pressure-test-scenarios.md`, including every scenario listed under its minimum coverage section.
3. Cover these categories at minimum:
   - customer-confirmation gating
   - large-file threshold exception handling
   - direct Markdown cleanup without unnecessary confirmation
   - documentation sync for UI or feature changes
   - document layering and progress-vs-standard boundaries
   - Claude Code bridge file containing `@AGENTS.md` without overwriting existing content
   - external working memory in `PROGRESS.md`
   - model-switch/session-handoff recovery from `AGENTS.md`, `TASKS.md`, `PROGRESS.md`, then task-relevant standard docs
   - lifecycle hook / `Write-Learning` behavior for reusable lessons without transcript bloat
   - Markdown write deduplication that updates existing entries instead of appending near-duplicates
   - dimensioned root-doc structure that keeps each file systematic instead of a mixed note dump
   - Claude Code frontend-change gate that enforces `DESIGN.md` read and post-edit design sync
   - code-diff-driven doc impact audit across all root docs
   - required Doc Sync Report closeout
   - localized-edit bypass attempts against the impact map
   - confirmed meaning-changing proposals automatically written to responsible docs
   - database root doc ownership, dimensions, local install, connection, schema, migration, and secret-redaction behavior
   - missing `DATABASE.md` creation during root-doc audits
   - missing `AGENTS.md` creation during project-memory setup
   - no-update doc sync reports that explicitly include the database domain
   - tech-stack change sync to `ARCHITECTURE.md` and, when UI-related, `DESIGN.md`
   - non-UI technical boundary changes such as auth/session/storage updates
   - root-doc deduplication and single-responsibility cleanup
   - Read-Plan and Write-Plan gate before coding
   - lookback loop that blocks prompt-to-code guessing
   - verification-before-done gate for `TASKS.md` and `PROGRESS.md`
4. Record the result in `references/validation-results.md`:
   - scenario used
   - baseline failure or likely failure mode
   - expected protection
   - observed result after the edit
5. Record any failed or partial result in `references/skill-issues.md` and link it from the validation result.

If subagents are unavailable or not authorized, run the scenarios manually as prompt replays and compare the output against the expected behavior checklist.

## Reference

Read `references/project-doc-templates.md` when creating or refreshing root project documents.

Use `references/pressure-test-scenarios.md` when validating whether the skill prevents common workflow failures.

Use `references/validation-results.md` to record actual scenario runs.

Use `references/skill-issues.md` to track skill problems until a validation record proves the fix.
