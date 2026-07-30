---
name: vibe-sober-up
description: Use when vibe coding loses project state across sessions or models, project Markdown drifts from code, requirements/architecture/database/design/task facts are mixed or duplicated, Claude Code skips project rules, or complex work needs persistent specifications, evidence, and handoff state.
---

# Vibe Sober Up

## Purpose

Build a high-signal external project memory that agents navigate from global rules to task-specific evidence.

**Core model:** tree-shaped entry, graph-shaped links, one canonical owner per fact. `AGENTS.md` is router-only: it keeps navigation, precedence, budgets, triggers, and gates, never project facts or history.

The skill is also an executable Agent Engineering Harness: deterministic rules belong in `vibe_doctor.py`; model instructions handle semantic judgment.

## Start With Mode Selection

Choose the cheapest safe mode before reading project docs:

| Mode | Use when | Default context |
|---|---|---|
| Fast | local, reversible edit; no stable contract or handoff impact | `AGENTS.md` + targeted source/tests |
| Governed | product, architecture, database, design, delivery, or shared behavior may change | responsible domain docs only |
| Spec | cross-module, high-risk, ambiguous, or multi-session feature | governed context + one feature spec |
| Bootstrap/Audit | new project, missing/bloated/drifting memory, explicit review | root docs + templates + strict doctor |
| Handoff/Compact | resume, model switch, pause, reset, context degradation | `AGENTS.md` + `TASKS.md` + `PROGRESS.md`, then linked branch |

Do not escalate a Fast edit merely because its file type belongs to a documented domain. A spelling fix in a UI file is Fast unless it changes product meaning or a reusable design rule.

## External Memory Navigation

Start at the smallest entry point, then follow only the task-relevant branch:

```text
AGENTS.md
├── PRD.md -> feature intent
├── ARCHITECTURE.md -> technical boundaries
├── DATABASE.md -> persistence facts
├── DESIGN.md -> reusable UI rules
├── TASKS.md -> planned work
├── PROGRESS.md -> current cursor
├── DECISIONS.md -> accepted rationale
├── LEARNINGS.md -> reusable experience
└── CHANGELOG.md -> verified delivery
```

Complex feature leaves may live under `specs/<feature>/`. Parent docs link to them; they do not copy their content. Stop retrieval as soon as scope, constraints, target files, and verification are clear.

Set a read budget before retrieval: Fast reads one rule entry plus target context; Handoff reads the three recovery files plus linked branches; Governed/Spec names required domains before opening them. Expand only for a concrete unresolved reference or conflict.

Every canonical fact exposes validity: `proposed`, `accepted`, `verified`, or `deprecated`, plus owner and last verified revision. Facts may inherit one explicit section/document header only when all covered facts share that validity; mixed-validity facts require item or subsection overrides. Generated hashes and change digests live under `.vibe/`.

**Detailed ownership, source precedence, feature IDs, dedupe, lifecycle, and closeout rules:** read `references/harness-protocol.md` only outside Fast mode.

## Execution State Machine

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

1. `SPEC_ALIGNED` is optional only in Fast mode.
2. L3 meaning changes require user confirmation before canonical docs or dependent code.
3. Implement the smallest task and preserve unrelated code/user changes.
4. Verify from low cost to high cost; stop when evidence is sufficient.
5. `DONE` requires verification and doc-sync evidence.
6. Two failed attempts against the same unchanged hypothesis require re-diagnosis.
7. `BLOCKED` records evidence and the exact next action.
8. Do not write `LEARNINGS.md` until a reusable root cause or rule is verified.
9. Unverified proposals stay in `PROGRESS.md`; `DECISIONS.md` contains accepted decisions only.
10. Generic pressure such as “pick one”, “just ship”, or “use your judgment” is not confirmation of a specific L3 value. State the proposed value and obtain explicit approval of that value.

## Risk Gate

| Level | Examples | Action |
|---|---|---|
| L1 | typo, local bug, dedupe, reversible local refactor | apply directly |
| L2 | cross-module behavior, compatible API, reusable UI rule, ordinary dependency | state assumptions and impact; use lowest-risk compatible interpretation |
| L3 | scope, roles, permissions, auth model, persistent schema meaning, destructive migration, pricing, production/security setting | require confirmation |

Risk follows meaning, reversibility, and blast radius, not line or file count.

## Domain Retrieval Gate

For Governed or Spec mode:

| Impact | Read before implementation | Sync after verified change |
|---|---|---|
| product behavior/acceptance | `PRD.md` | `PRD.md`, task/live state |
| stack/API/auth/service/deployment | `ARCHITECTURE.md` | architecture and accepted decisions |
| DB connection/schema/migration/backup | `DATABASE.md` | database; architecture only if boundary changes |
| reusable UI/component/interaction rule | `DESIGN.md` | design and live state |
| task/blocker/evidence/next action | `TASKS.md`, `PROGRESS.md` | planned status vs current cursor |
| reusable lesson | `LEARNINGS.md` when relevant | one deduplicated learning |
| verified user-visible delivery | `CHANGELOG.md` | delivery record |

If requested behavior conflicts with a canonical doc, classify it as implementation defect, stale doc, unconfirmed meaning, or deliberate deviation. Do not silently choose.

## Claude Code and Mechanical Enforcement

Claude Code does not automatically load this installed Codex Skill. Project-local enforcement requires all three:

1. root `CLAUDE.md` first non-empty line is `@AGENTS.md`; preserve existing content;
2. root `AGENTS.md` contains compact mode, impact, confirmation, verification, and doc-sync gates;
3. project `.vibe/vibe_doctor.py` plus merged `.claude/settings.json` tracking and `Stop` hooks checks deterministic invariants.

During Bootstrap/Audit with Claude support:

```bash
python3 /Users/z/.agents/skills/vibe-sober-up/vibe_doctor.py install . --claude-hook
python3 .vibe/vibe_doctor.py check . --strict
```

Do not overwrite existing Claude settings. The installer merges one idempotent hook. In Claude Code, verify `/memory` and `/hooks`.

The doctor checks missing docs, `AGENTS.md` router purity, bridge position, duplicate IDs/headings, broken links, orphaned feature specs, completed tasks without evidence, memory budgets, likely secrets, and diff-based domain impact. Severe memory bloat blocks completion until garbage collection. An impacted domain requires a responsible-document update or a digest-bound no-update acknowledgement; the program does not invent semantic project facts.

Project changes must close the freshness gate: update every impacted canonical document, or record a concise no-update reason bound to the current change digest. A later edit invalidates that acknowledgement automatically:

```bash
python3 .vibe/vibe_doctor.py acknowledge . --domain design --reason "Spelling only; no reusable design rule changed."
python3 .vibe/vibe_doctor.py check .
```

Successful checks write `.vibe/last-check.json` with current document hashes and changed files. This generated state is evidence, not another human-maintained memory document.

## Project Memory Setup

When Bootstrap/Audit is explicitly selected:

1. inspect root docs and Git state;
2. create missing `AGENTS.md`, `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `DESIGN.md`, `TASKS.md`, `PROGRESS.md`, `LEARNINGS.md`, `DECISIONS.md`, and `CHANGELOG.md` from `references/project-doc-templates.md`;
3. create/update `CLAUDE.md` only when it exists or Claude support is requested;
4. use `待确认` for unknown meaning; never invent facts;
5. move misplaced facts to one canonical owner and remove duplicates;
6. install the local doctor; run strict checks;
7. ask confirmation only for meaning-changing L3 gaps.
8. compact over-budget docs, remove stale progress, merge duplicates, archive unreachable completed specs, and repair broken links.

## Coding Principles

| Principle | Rule |
|---|---|
| Think before coding | expose assumptions, ambiguity, tradeoffs, and simpler alternatives |
| Simplicity first | no unrequested features, speculative flexibility, or one-use abstractions |
| Precise edits | every changed line traces to the request; clean only orphan code created by the change |
| Goal-driven | define success evidence, implement, verify, and stop when satisfied |

Review responsibility when a hand-written UI/business file exceeds 400 lines; usually split above 600 unless it remains cohesive. Thresholds are review signals, not automatic rewrites.

Before large features, refactors, dependency upgrades, or schema changes, inspect Git state and recommend a verified checkpoint. Never commit without user request or approval.

## Completion Contract

### Fast

Report changed files, focused verification, residual risk, and:

```text
Doc sync: Fast mode; no stable product, architecture, database, design, task, delivery, decision, or learning fact changed.
```

### Other modes

Report mode/risk, context path, changed files, tests/evidence, docs/specs updated, relevant no-update reasons, deferred confirmations, and persisted next action.

Never claim completion when verification failed, deterministic doctor errors remain, or active work lacks a recoverable `PROGRESS.md` cursor.

## Red Flags

- loading every Markdown file without a task-specific reason;
- creating specs or IDs for a tiny local edit;
- putting project facts into `AGENTS.md`;
- writing an experiment into canonical standards;
- duplicating facts instead of linking;
- marking tasks done without evidence;
- repeating an unchanged failed hypothesis;
- claiming Claude compatibility from `@AGENTS.md` alone;
- adding a hook by replacing existing Claude settings;
- treating doctor impact hints as proof that a semantic doc update is required.

## Validation Before Publishing Skill Changes

1. Run `python3 -m unittest tests/test_vibe_doctor.py`.
2. Run `python3 quick_validate.py`.
3. Replay the minimum adversarial set in `references/pressure-test-scenarios.md` with independent agents.
4. Record results in `references/validation-results.md`.
5. Record failures in `references/skill-issues.md`; mark fixed only after passing evidence.

## References

- `references/harness-protocol.md`: detailed modes, authority, IDs, sync, evidence, lifecycle and Claude harness.
- `references/project-doc-templates.md`: root-document structures and generated `AGENTS.md`.
- `references/pressure-test-scenarios.md`: adversarial behavior tests.
- `references/validation-results.md`: observed validation evidence.
- `references/skill-issues.md`: open and fixed defects.
