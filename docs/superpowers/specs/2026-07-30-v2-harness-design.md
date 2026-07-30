# Vibe Sober Up V2 Harness Design

## 1. Goal

Evolve the skill from a long documentation-governance prompt into a lightweight, executable project-memory harness.

The project memory is a **hierarchical external memory map**, not a flat collection of Markdown files. It uses a tree-shaped entry path with graph-shaped cross-links and one canonical owner per fact. This provides navigation from stable global context to task-specific facts and implementation evidence without forcing a model to load or remember the whole project.

Success means:

- common localized edits do not become slower;
- complex or high-risk changes gain stronger specification, traceability, and evidence;
- rules that can be checked mechanically are moved out of model instructions;
- `SKILL.md` becomes a concise navigation and decision layer;
- existing root Markdown files and Claude Code compatibility remain supported.

## 2. Hierarchical External Memory

The retrieval tree is:

```text
AGENTS.md                         # root: rules and navigation
├── PRD.md                        # product branch
│   └── specs/<feature>/spec.md   # feature intent and acceptance
├── ARCHITECTURE.md               # technical map branch
│   └── specs/<feature>/plan.md   # feature implementation boundaries
├── DATABASE.md                   # persistence branch
├── DESIGN.md                     # UI/interaction branch
├── TASKS.md                      # planned-work index
│   └── specs/<feature>/tasks.md  # complex feature task leaves
├── PROGRESS.md                   # current resume/handoff pointer
├── DECISIONS.md                  # accepted rationale branch
├── LEARNINGS.md                  # reusable experience branch
└── CHANGELOG.md                  # verified delivery branch
```

Navigation rules:

1. Start at the smallest stable entry point: `AGENTS.md`, then `TASKS.md` and `PROGRESS.md` when recovering active work.
2. Follow only links and branches implicated by the current task.
3. A parent node stores summaries, ownership, and child links; detailed facts live in the lowest responsible node.
4. One fact has one canonical node. Other nodes reference its stable ID or path instead of copying its text.
5. Every active leaf must remain reachable from a root index; orphaned specs, tasks, evidence, and decisions fail the audit.
6. `PROGRESS.md` is a cursor into the tree, not a second copy of the tree. It records current position, verified state, blocker, and next action.
7. Compaction preserves the navigation path and stable IDs, allowing another model to reload the same branch after a session reset.

This hierarchy is logical rather than a requirement to move every standard file into subdirectories. Core governance files stay in the project root; optional feature leaves are created only for complex work.

Real project knowledge is not a strict tree. Cross-domain relationships use stable IDs and links, forming a directed graph beneath the tree-shaped entry path. Navigation answers where to start; canonical ownership answers which fact wins; links answer how related facts are reached.

## 3. Non-Goals

- Do not require every task to create a feature-spec directory.
- Do not add another mandatory root Markdown file.
- Do not make automatic Git commits.
- Do not treat every implementation detail as a product specification.
- Do not require full-repository tests or all project docs for localized work.
- Do not replace the repository's coding, security, review, or CI policies.

## 4. Execution Modes

The skill selects the cheapest mode that safely handles the task.

| Mode | Trigger | Required behavior |
|---|---|---|
| Fast | Local, reversible change with no stable product, architecture, database, design, delivery, or handoff impact | Read `AGENTS.md` and targeted source only; run focused verification; emit a one-line doc-sync decision |
| Governed | Feature or change affecting one or more stable project contracts | Read responsible docs; classify risk; align confirmed facts; implement; verify; sync affected docs |
| Spec | Cross-module, high-risk, ambiguous, or multi-session feature | Create a bounded feature spec with stable IDs and evidence; execute one verified task at a time |
| Bootstrap/Audit | New project, missing memory system, explicit doc review, or detected drift | Create or repair the standard project-memory set and run mechanical checks |
| Handoff/Compact | Model switch, session reset, pause, or context degradation | Persist exact current state, evidence, blockers, and next action; reload by progressive disclosure |

Fast mode is the default when impact classification proves that no stable project contract changes.

## 5. Compact State Machine

```text
RECEIVED
-> CONTEXT_LOADED
-> IMPACT_CLASSIFIED
-> [SPEC_ALIGNED]
-> IMPLEMENTING
-> VERIFYING
-> DOC_SYNCED
-> DONE | BLOCKED
```

Rules:

- `SPEC_ALIGNED` is optional only in Fast mode.
- A meaning-changing high-risk decision cannot leave `IMPACT_CLASSIFIED` without confirmation.
- `DONE` requires verification evidence and the doc-sync decision.
- Failed verification returns to `IMPLEMENTING`; two attempts against the same unchanged hypothesis require re-diagnosis.
- `BLOCKED` must contain the blocker, evidence, and exact next action.

## 6. Risk and Confirmation

| Level | Examples | Confirmation |
|---|---|---|
| L1 | Local bug fix, typo, isolated style correction, dedupe, reversible refactor | Apply directly and report |
| L2 | Cross-module behavior, public API adjustment, new ordinary dependency, reusable UI rule | State assumptions and impact; continue with the lowest-risk compatible interpretation unless product meaning is ambiguous |
| L3 | Product scope, permissions, persistent schema meaning, auth model, destructive migration, production/security settings, pricing, irreversible action | Require user confirmation before canonical docs or code change |

Risk is based on behavior and blast radius, not file count.

## 7. Specification and Traceability

The root files remain stable project maps and standards. Complex features may use:

```text
specs/<feature-id>-<slug>/
├── spec.md
├── plan.md
├── tasks.md
└── evidence.md
```

This directory is optional and must not be created for Fast mode.

Stable IDs are required only in Spec mode:

- `REQ-<FEATURE>-NNN`: requirement or acceptance criterion
- `TASK-<FEATURE>-NNN`: implementation task
- `VER-<FEATURE>-NNN`: verification evidence
- existing decision IDs may be reused from `DECISIONS.md`

The minimum trace is:

```text
requirement -> task -> changed files/tests -> verification evidence
```

## 8. Sources of Truth

The skill uses a flow-back model with explicit authority:

| Fact | Canonical source |
|---|---|
| Product intent and acceptance | Confirmed `PRD.md` or feature `spec.md` |
| Stable technical boundaries | `ARCHITECTURE.md` |
| Runtime database structure | Migration/schema files; `DATABASE.md` is the human-readable verified projection |
| Reusable UI rules | `DESIGN.md` |
| Current execution state | `TASKS.md` and `PROGRESS.md` |
| Accepted rationale | `DECISIONS.md` |
| Actual behavior | Verified code and tests; conflicts must be surfaced rather than silently rewriting intent |

Canonical docs may not be updated from unverified experiments. Exploratory findings remain in `PROGRESS.md` until accepted or verified.

## 9. Mechanical Doctor

Add a dependency-free `vibe_doctor.py` with cheap, deterministic checks:

- required file presence for explicit Bootstrap/Audit mode;
- `CLAUDE.md` bridge correctness without overwriting content;
- duplicate top-level headings and obvious duplicate task IDs;
- unresolved placeholders in documents claimed complete;
- completed tasks without verification references;
- orphaned feature specs, task leaves, decisions, or evidence that are not reachable from a root index;
- broken internal Markdown links and duplicate canonical IDs;
- optional Git-diff impact hints for UI, architecture, and database changes;
- secret-pattern checks in project memory docs;
- concise machine-readable and human-readable output.
- canonical memory validity metadata and document line budgets;
- freshness between the current change digest and impacted canonical docs.

The doctor reports evidence and exit codes. It does not invent project facts or automatically rewrite meaning.

For Claude Code support, the doctor installer copies itself to `.vibe/vibe_doctor.py`, preserves `CLAUDE.md`, and idempotently merges lightweight edit tracking plus a command-based `Stop` hook into `.claude/settings.json`. The hook blocks deterministic errors without using another model call.

File impact cannot prove semantic change, so the freshness gate accepts exactly two outcomes: update the responsible canonical doc, or record a concise no-update acknowledgement bound to the current content digest. Any later edit invalidates that acknowledgement. Successful checks write `.vibe/last-check.json` with document hashes, changed files, digest, and check time.

## 10. Context and Performance Controls

- Keep `SKILL.md` as the decision kernel and map; move detailed matrices and examples to references.
- Retrieve context top-down through the memory tree and stop at the lowest node that contains enough evidence.
- Load one referenced section only when its mode or domain is active.
- Never load all root docs by default.
- Replace the Turn-10 hook with semantic triggers: repeated failure, reusable root cause, task close, handoff, reset, or context compaction.
- Set a read budget before exploration and stop when enough evidence exists for the selected mode.
- Do not run full tests, full builds, repository-wide audits, or multiple agents unless risk or the user requires them.
- Give canonical facts `proposed`, `accepted`, `verified`, or `deprecated` validity plus owner and last verified revision; related facts may inherit section/document metadata.
- Trigger memory garbage collection when docs exceed their budget or contain duplicates, stale progress, broken links, or orphaned specs.

## 11. Validation Strategy

Before implementation, record baseline failures for:

1. a tiny edit incorrectly escalated into full governance;
2. a complex feature implemented without traceability;
3. a completed task without evidence;
4. a repeated failed hypothesis retried without re-diagnosis;
5. an exploratory result written as canonical architecture;
6. a UI/database diff that bypasses document-impact detection.
7. a model that loads every branch instead of following the task-specific path.
8. an orphaned feature spec or evidence record that cannot be reached from a root index.

After implementation:

- run structural validation;
- run doctor unit tests;
- replay adversarial scenarios with the compact skill;
- compare compliance and response overhead with the current skill;
- reject the revision if Fast mode becomes materially more verbose or less reliable.

## 12. Compatibility

- Keep all existing root document names and responsibilities.
- Preserve the rule that root `CLAUDE.md`, when present, begins with `@AGENTS.md`.
- Keep `quick_validate.py` as the package-level structural check.
- Preserve existing validation and issue history.
- Update `README.md` to explain modes, authority, and the optional feature-spec layout.

## 13. Expected Trade-Off

V2 adds stronger behavior for complex work but reduces default prompt load. The extra state, IDs, feature specs, and evidence are conditional rather than universal. For a localized edit, V2 should perform fewer reads and produce less documentation than V1; for risky work, it intentionally spends more time to reduce rework and silent drift.
