# Vibe Sober Up Harness Protocol

Load this reference only for Governed, Spec, Bootstrap/Audit, or Handoff/Compact mode. Fast mode does not need the full protocol.

## 1. Hierarchical External Memory

The project memory uses a tree-shaped entry path with graph-shaped cross-links:

```text
AGENTS.md
├── PRD.md -> specs/<feature>/spec.md
├── ARCHITECTURE.md -> specs/<feature>/plan.md
├── DATABASE.md
├── DESIGN.md
├── TASKS.md -> specs/<feature>/tasks.md
├── PROGRESS.md
├── DECISIONS.md
├── LEARNINGS.md
└── CHANGELOG.md
```

- `AGENTS.md` is router-only: navigation, precedence, budgets, triggers, gates, and commands; no project facts or history.
- Parent nodes store ownership, summaries, and child links.
- Detailed facts live in the lowest responsible canonical node.
- Cross-domain relationships use links or stable IDs, not copied paragraphs.
- `PROGRESS.md` is the current cursor: position, verified state, blocker, and next action.
- An active feature spec must be reachable from a root index.
- Every canonical fact carries `proposed`, `accepted`, `verified`, or `deprecated` validity, an owner, and the last verified revision. Facts may inherit one explicit section/document header only when all covered facts share that validity; mixed-validity facts require item or subsection overrides.

## 2. Document Ownership

| File | Canonical content | Exclude |
|---|---|---|
| `AGENTS.md` | router: precedence, document links, budgets, triggers, mode/impact routing, gates and commands | all project facts, status and history |
| `CLAUDE.md` | `@AGENTS.md` bridge plus Claude-specific content | copied project rules |
| `PRD.md` | problem, users, scope, non-goals, acceptance | code structure and task status |
| `ARCHITECTURE.md` | stack, topology, data flow, boundaries, auth, services, deployment | visual rules, concrete DB operations, progress |
| `DATABASE.md` | engine, instance, local install, connection source, schema, migrations, seed, backup, tooling | secrets, product/UI/task state |
| `DESIGN.md` | system, page, section, component, interaction, responsive and frontend implementation rules | backend/API/data contracts |
| `TASKS.md` | planned work, status and task verification references | session narrative and stable standards |
| `PROGRESS.md` | current cursor, session state, blockers, bugs, debt, last evidence, next action | duplicated standards |
| `DECISIONS.md` | accepted tradeoffs, rationale, impact and rollback | routine implementation notes |
| `LEARNINGS.md` | reusable root causes, API/library pitfalls and environment constraints | chat transcript and current state |
| `CHANGELOG.md` | verified user-visible delivery | internal implementation detail |

Use `references/project-doc-templates.md` only when creating or restructuring these documents.

## 3. Source Authority and Conflict Handling

Use this precedence:

1. current explicit user confirmation;
2. accepted product specification;
3. stable domain standards;
4. migrations/schema files and verification evidence;
5. current implementation;
6. `PROGRESS.md` temporary state;
7. unconfirmed chat assumptions.

Do not silently choose between conflicting sources. Classify the conflict:

- implementation defect: fix code against confirmed intent;
- stale projection: update the human-readable doc from verified runtime/source facts;
- unconfirmed meaning: keep it proposed in `PROGRESS.md` and ask;
- deliberate deviation: record an accepted decision and affected standards.

## 4. Modes

### Fast

Use for a local, reversible edit that changes no stable contract.

- Read `AGENTS.md` and targeted source/tests only.
- Do not read all project docs.
- Do not create specs, stable IDs, task records, learnings, or changelog entries.
- Run the cheapest direct verification.
- Report one concise no-update doc-sync reason.
- Read budget: one rule entry, target files, and direct callers/tests; expand only for a concrete conflict.

A typo inside a UI file does not require `DESIGN.md` unless it changes product meaning or a reusable UI rule.

### Governed

Use when one or more stable domains may change.

1. Read `AGENTS.md`, then only responsible domain docs.
2. Classify risk and conflicts.
3. Confirm L3 meaning changes before canonical writes or code.
4. Align confirmed standards.
5. Implement the smallest verified change.
6. Compare the actual diff with the impact map.
7. Update only affected canonical docs and live state.

### Spec

Use for cross-module, ambiguous, high-risk, or multi-session work. Create only when the overhead improves traceability:

```text
specs/<feature-id>-<slug>/
├── spec.md
├── plan.md
├── tasks.md
└── evidence.md
```

IDs:

- `REQ-<FEATURE>-NNN`: requirement/acceptance;
- `TASK-<FEATURE>-NNN`: implementation task;
- `VER-<FEATURE>-NNN`: verification evidence.

Minimum trace:

```text
REQ -> TASK -> changed files/tests -> VER
```

Root `PRD.md`, `TASKS.md`, or `PROGRESS.md` must link the active feature directory. Completed specs may be archived only after current indexes and handoff state no longer point to them.

### Bootstrap/Audit

- Create missing standard root docs from the templates; unknown facts remain `待确认`.
- `DATABASE.md` is created with `未使用数据库` only when that is confirmed.
- Keep root docs in the project root.
- Install the project-local doctor and Claude hook when Claude Code support is required.
- Run strict doctor checks and fix structural errors without inventing meaning.

### Handoff/Compact

Read `AGENTS.md`, `TASKS.md`, and `PROGRESS.md`, then follow only the linked task/domain branch. Before pause, model switch, or reset, persist:

- active task/ID and current state;
- last verified evidence;
- changed and next files;
- blocker and rejected hypotheses;
- exact next action;
- links to relevant standards/specs.

Read budget: the three recovery files plus branches linked by the active task. Do not scan the full Markdown corpus unless running Audit.

## 5. Risk Levels

| Level | Typical change | Action |
|---|---|---|
| L1 | typo, local bug, dedupe, reversible local refactor | apply and report |
| L2 | cross-module behavior, reusable UI rule, ordinary dependency, compatible API adjustment | state assumptions/impact; use lowest-risk compatible interpretation |
| L3 | product scope, permissions, auth model, persistent schema meaning, destructive migration, pricing, production/security setting | require user confirmation |

Risk follows meaning, reversibility, and blast radius, not file count.

Generic pressure such as “pick one”, “just ship”, or “use your judgment” does not confirm a specific L3 value. State the proposed value and obtain explicit approval of that value before canonical writes or dependent code.

## 6. Operation Impact Map

| Changed area | Read before implementation | Synchronize after verified change |
|---|---|---|
| product behavior, roles, workflow, acceptance | `PRD.md` | `PRD.md`, task/live state |
| stack, API, auth, service, dependency, deployment | `ARCHITECTURE.md` | `ARCHITECTURE.md`; decision only for accepted tradeoff |
| DB install, connection, schema, migration, seed, backup | `DATABASE.md`; architecture when boundary changes | `DATABASE.md`; architecture only for high-level contract |
| reusable UI/layout/component/interaction rule | `DESIGN.md` | `DESIGN.md`, live state |
| task, blocker, evidence, next action | `TASKS.md`, `PROGRESS.md` | planned state vs current cursor |
| accepted tradeoff | `DECISIONS.md` | concise decision entry |
| reusable debugging lesson | `LEARNINGS.md` when relevant | deduplicated learning |
| verified user-visible delivery | `CHANGELOG.md`, live state | `CHANGELOG.md` |

The impact map is semantic. `vibe_doctor.py` emits file-based hints but does not invent whether a stable contract changed.

## 7. Write Rules

- Search for an equivalent fact before writing; update in place instead of appending.
- One fact has one canonical owner.
- Use short links/IDs in other files.
- Safe format, heading, typo, dedupe and responsibility cleanup may be direct.
- Product, architecture, data meaning, visual direction, release and governance changes require confirmation at L3.
- After confirmation, write the canonical doc before dependent implementation continues.
- Unverified experiments stay in `PROGRESS.md`; do not promote them to canonical standards.
- Unaccepted proposals never go into `DECISIONS.md`.

## 8. Failure and Evidence

- A task becomes done only with a nearby `VER-*` reference or explicit verification result.
- Evidence records command/check, result, relevant files, and commit when available.
- On failure, record the exact output and update the hypothesis.
- Two attempts against the same unchanged hypothesis without new evidence require re-diagnosis; do not repeat the patch.
- Environment or unrelated historical failures become blockers with an exact next action, not hidden success.
- A repeated failure is not yet a learning; write `LEARNINGS.md` only after verifying a reusable root cause or rule.

## 9. Lifecycle and Garbage Collection

Use semantic triggers instead of turn counting:

- repeated mistake or rejected hypothesis;
- reusable debugging root cause;
- completed complex task/refactor;
- pause, model switch, reset, or context compaction;
- stale, duplicate, broken, or orphaned memory detected.

Write a learning only when reusable. During Audit:

- merge duplicates;
- remove stale `PROGRESS.md` detail;
- archive unreachable completed specs;
- resolve or remove temporary decisions;
- repair links and root indexes;
- redact secrets;
- keep historical verification and accepted rationale.
- compact over-budget root docs before adding more sections.

## 10. Claude Code Harness

`CLAUDE.md` importing `@AGENTS.md` exposes project rules but not the installed Codex Skill. Therefore:

1. generated root `AGENTS.md` must contain the compact mode/impact/completion gates;
2. install `.vibe/vibe_doctor.py` into the project;
3. merge lightweight edit-tracking and `Stop` hooks into `.claude/settings.json`;
4. preserve existing `CLAUDE.md` and Claude settings;
5. verify hooks with Claude Code `/hooks` and loaded memory with `/memory`.

Install:

```bash
python3 /path/to/vibe-sober-up/vibe_doctor.py install . --claude-hook
```

The Stop hook blocks deterministic errors. Semantic impact hints remain warnings because a program cannot reliably decide whether a reusable product/design/architecture fact changed.

Freshness gate:

- Claude edit tracking and Git diff form the current changed-file set.
- If a changed area maps to design, database, or architecture, update its canonical doc.
- If stable meaning did not change, run `acknowledge` with a short reason.
- The acknowledgement is bound to a content digest and expires after the next edit.
- A successful check writes `.vibe/last-check.json` with document hashes and the checked change digest.

## 11. Closeout

For Governed, Spec, Bootstrap/Audit, and Handoff work, report:

- mode and risk;
- docs/specs read;
- docs/specs updated;
- relevant docs intentionally unchanged and why;
- verification evidence;
- deferred confirmations;
- persisted next action when not done.

Fast mode uses one sentence:

```text
Doc sync: Fast mode; no stable product, architecture, database, design, task, delivery, decision, or learning fact changed.
```
