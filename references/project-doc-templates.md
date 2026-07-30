# Project Document Templates

Use these templates when creating project memory docs. Replace all example wording and generic guidance with concrete project-specific content before committing docs.

## Root Document Dimension System

Use the table below to decide where each fact belongs. A root doc should keep its own dimension structure even when some sections are temporarily empty; write `待确认` for missing meaning instead of inventing project facts.

Every canonical fact document starts with one compact validity line. Related facts inherit this status unless an item explicitly overrides it:

```markdown
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=<domain> -->
```

Allowed status values are `proposed`, `accepted`, `verified`, and `deprecated`. Update validity when facts are confirmed, verified, superseded, or invalidated. Generated hashes and current change digests belong in `.vibe/last-check.json`, not in Markdown.

| File | Dimension structure |
|---|---|
| `AGENTS.md` | identity and scope; mandatory startup; coding principles; workflow triggers; read/write gates; doc ownership; dedupe and structure audit; verification and delivery gates |
| `CLAUDE.md` | first-line bridge; optional Claude Code quick notes only; no duplicated governance |
| `PRD.md` | product context; users and scenarios; scope and non-goals; feature definitions; roles/business rules; acceptance metrics; release boundaries; risks and pending decisions |
| `ARCHITECTURE.md` | runtime and stack; directory and module topology; high-level data model; API/service contracts; global data flow; security/error/logging; deployment/env contracts; engineering standards; decision references |
| `DATABASE.md` | database engine/instance; local install state; connection method; credential source; schema/table inventory; migrations; seed/test data; backup/restore; DB tooling; access checks |
| `DESIGN.md` | global/system; page; section/module; component; interaction/dynamic behavior; technical/code |
| `TASKS.md` | stage goal; task inventory; priority/dependencies; task scope; acceptance checks; status/verification; blockers/risks; affected files |
| `PROGRESS.md` | current state; session context; live todo; milestones; blockers/bugs; technical debt; temporary decisions; verification records; handoff/reset readiness |
| `LEARNINGS.md` | trigger/context; symptom/error; root cause; fix/workaround; reuse rule; scope/version; related files; verification; expiry condition |
| `DECISIONS.md` | background; options; decision; rationale; impact; tradeoffs/risks; scope; follow-up; rollback condition |
| `CHANGELOG.md` | date/version; user-visible additions; changes; fixes; removals; impact; verification; related tasks |

## CLAUDE.md

~~~markdown
@AGENTS.md
~~~

`CLAUDE.md` must live in the same project root as `AGENTS.md`. For a new file, this single line is enough. If root `CLAUDE.md` already exists beside root `AGENTS.md`, ensure the first non-empty line is `@AGENTS.md`; if missing, insert it as the first line and preserve existing Claude Code-specific content below it. Do not add duplicates and do not edit nested `CLAUDE.md` files during a root audit.

## AGENTS.md

Use `references/root-agents-template.md` as the current compact source of truth. It is self-contained for Codex and Claude Code and includes Fast/Governed/Spec modes plus the executable Vibe Doctor gate.

Do not copy the historical checklist below into new projects. It remains only for migration comparison with older generated projects.

## Legacy AGENTS.md Checklist (Migration Reference Only)

~~~markdown
# AGENTS.md

## 工作规则

1. 每次修改前先读取 `AGENTS.md`、`PROGRESS.md` 和 `TASKS.md`；再按任务类型读取 `PRD.md`、`ARCHITECTURE.md`、`DATABASE.md`、`DESIGN.md`、`DECISIONS.md`、`LEARNINGS.md` 或 `CHANGELOG.md`。
2. 模型切换、会话恢复或其他模型接手时，`TASKS.md` 和 `PROGRESS.md` 只是恢复入口；必须先读 `AGENTS.md`、`TASKS.md`、`PROGRESS.md`，再按当前任务读取相关标准文档，不得只凭聊天历史继续编码。
3. 遵循最小必要变更原则，只修改和当前任务直接相关的代码。
4. 保持既有架构、命名规范、排版格式和技术栈不变。
5. 手写 UI 或业务逻辑文件超过 400 行时先审查职责；超过 600 行通常应拆分为组件、hooks、utils、services 或 types。
6. 大功能、高风险重构、依赖升级前先检查 `git status`，并建议先 commit。
7. 修改完成后运行可用的验证命令，并说明验证结果。
8. 不确定需求时先提出假设和风险，不要擅自扩大范围。
9. 关键 Markdown 文档内容缺失、矛盾或不合理时，先给出建议补充内容和确认级别，再进行会改变含义的修改。
10. `direct` 仅用于错别字、格式、Markdown 围栏、标题顺序、表格对齐等不改变含义的修改。
11. `suggest` 只提出建议文本，不直接落盘；用户接受后再写入文件。
12. `confirm` 用于产品范围、客户承诺、权限、数据模型、架构选型、视觉方向、交付里程碑等会改变含义的修改，必须先确认。
13. 生成文件、迁移、schema 快照、静态数据、lockfile 可超过行数阈值，但前提是职责单一且来源清晰。
14. 不删除用户已有改动，除非用户明确要求。
15. `AGENTS.md` 只保存 AI 执行规则、触发条件、编码原则和文档同步规则；不要把产品需求、技术栈、架构、设计规则、任务状态或开发进度写进 `AGENTS.md`。
16. 执行根文档审查时，如果根目录 `CLAUDE.md` 与 `AGENTS.md` 同时存在，必须确认 `CLAUDE.md` 第一条非空行是 `@AGENTS.md`；缺失时插入为第一行，不覆盖原内容、不重复追加、不递归修改子目录。
17. 影响文档的开发事件必须先读/对齐对应 Markdown 文件，再编码，最后把完成项、验证、阻塞和下一步写回 `PROGRESS.md` 和 `TASKS.md`。
18. 执行 `vibe-sober-up` 后必须审查根 Markdown 是否职责混杂或重复；发现冗余内容时移到唯一负责的文件，并删除重复表述。
19. 遵循“文档未动，代码不行”：复杂模块、进度查询、恢复上下文或边界不清时先执行 `Read-Plan`；需求、技术栈、架构、UI、任务或进度变化时先执行 `Write-Plan`。
20. 遵循回看闭环：收到指令 → 检索本地记忆/规范文档 → 评估冲突和缺口 → 对齐/更新文档 → 编码 → 勾选 `TASKS.md`/`PROGRESS.md` 并记录验证。
21. 未确认的产品、架构、数据模型、UI 方向、交付计划或客户可见行为只能作为提案或待确认项，不得写成规范事实。
22. 验证未通过或未运行时，不能把任务标记为完成；必须记录为阻塞、失败或进行中，并写明下一步。
23. 对话约 10 轮、复杂 Bug/重构阶段结束、发现重复踩坑或准备重置会话时，触发 `Write-Learning` 检查；只有存在可复用经验才写入，禁止凑数。
24. `LEARNINGS.md` 只记录可复用经验：错误根因、API/库踩坑、环境兼容性、项目特殊规约、重构复盘；不要写聊天摘要、当前进度或泛泛感想。
25. 阶段性经验和 `PROGRESS.md` 已沉淀、下一步清晰后，可以提示用户新建/重置会话以降低上下文体积；未记录阻塞或下一步前不要提示重置。
26. 写入任何 Markdown 前，先检查目标文件是否已有等价内容；已有则更新原条目、原表格行或原章节，不新增重复条目。
27. 根规范文档必须按各自维度结构维护：缺少中性标题可直接补齐；缺少产品、架构、设计或交付含义时先列为 `待确认` 或提出确认，不得编造事实。
28. 文档同步不能只看用户说法，必须按即将修改的代码区域判断影响：改 UI 前读 `DESIGN.md`，改 API/service/类型/依赖/部署前读 `ARCHITECTURE.md`，改数据库安装/连接/DB 环境变量/schema/迁移前读 `DATABASE.md`，改产品行为前读 `PRD.md`，改完后执行对应文档同步检查。
29. Claude Code 通过 `CLAUDE.md` 导入本文档时，不能假设 Codex 的 `$vibe-sober-up` skill 主体已加载；只要触发条件命中，就必须直接按本文档的门禁执行。
30. 局部小改例外不能覆盖影响域映射：只要触及 UI 规则、架构合同、数据库事实、产品含义、任务/进度状态、交付记录、决策或可复用经验，就必须执行对应文档门禁。
31. 触发文档门禁的任务收尾时必须输出 `Doc Sync Report`；没有报告不得宣称完成。
32. 用户确认会改变规范事实或规则的提案后，必须立刻写回对应规范文档；不得只在聊天里记录确认结果。
33. 执行项目记忆初始化、根文档创建、根文档审查或文档同步时，软件项目缺少标准根文档必须按模板补齐；`DATABASE.md` 是默认根文档，即使暂无数据库连接也要创建并写明 `待确认`，只有项目已确认不使用数据库时才写 `未使用数据库`，不得因为当前没有连接信息而跳过。
34. 如果 `AGENTS.md` 缺失，必须先从模板创建 `AGENTS.md` 作为治理入口，再继续创建或整理其他根文档；如果根目录已有 `CLAUDE.md` 或用户要求 Claude Code 支持，同时确保其第一条非空行是 `@AGENTS.md`。

## Vibe Sober Up 触发条件

以下情况必须应用 `vibe-sober-up` 的流程：

命中以下任一情况时，先显式使用 `$vibe-sober-up`，再执行任务；如果当前环境是 Claude Code 且无法使用该 skill，也必须直接执行本文件中的同等门禁：

1. 新建项目、项目初始化、目录结构或架构骨架设计。
2. 创建或审查 `AGENTS.md`、`CLAUDE.md`、`PRD.md`、`ARCHITECTURE.md`、`DATABASE.md`、`DESIGN.md`、`TASKS.md`、`PROGRESS.md`、`DECISIONS.md`、`LEARNINGS.md` 等根规范文档。
3. 新增需求、功能范围、验收标准、用户流程或交付计划。
4. 调整技术栈、模块边界、API/service 合同、数据模型、数据库结构、数据库连接、本地数据库安装、环境变量或部署方式。
5. 修改 UI 页面、视觉风格、布局、组件行为、交互状态或响应式规则。
6. 大功能、跨模块改动、架构重构、高风险重构、依赖升级、schema 变更或高风险修改。
7. 发现关键 Markdown 文档缺失、矛盾、不合理或与代码实现不一致。
8. 用户询问当前进度、下一步、阻塞、未解决 Bug、恢复上下文、模型切换、接手上一模型任务或要求中断/继续会话。
9. 完成复杂 Bug 调试、跨模块重构、依赖/API 兼容性处理，或发现可复用的项目级踩坑经验。

## 编码核心原则

1. 编码前思考：先说明假设、歧义和取舍；不确定就问；有更简单方案就提出。
2. 简洁优先：只做当前要求；不加未要求功能、抽象、配置或假想扩展。
3. 精准修改：只改请求相关行；匹配现有风格；只清理自己造成的孤儿代码。
4. 目标驱动执行：先定义可验证目标；实现后循环验证到通过或说明阻塞。

## 文档同步规则

0. `Read-Plan`：复杂模块、进度查询、恢复上下文、UI 改动、架构改动或边界不清时，先读取对应根 Markdown 文件，不从聊天记忆猜测。
0. `Write-Plan`：需求、技术栈、架构合同、UI 规则、任务计划或实时进度变化时，先更新或提出对应 Markdown 修改，再写代码。
0. `Write-Dedupe`：执行 `Write-Plan` 或 `Write-Learning` 前，检查目标文件是否已有等价内容；已有则原地更新，不重复追加。
0. `Confirm-Then-Write`：用户确认产品、架构、数据、UI、交付、任务、决策或治理规则提案后，立即执行 `Write-Dedupe` 并写回对应规范文档，再继续编码。
0. `Write-Learning`：对话约 10 轮、复杂 Bug/重构阶段结束、重复踩坑或准备重置会话时，检查是否有可复用经验；有则写入 `LEARNINGS.md` 或 `DECISIONS.md`，无则跳过。
0. 未确认门禁：会改变产品含义、架构方向、数据模型、UI 方向、交付计划或客户承诺的内容，先写建议和确认级别，用户确认后才能写入规范文件。
0. 完成门禁：只有验证通过的任务才能在 `TASKS.md` 或 `PROGRESS.md` 标记完成；验证失败或未运行时记录阻塞和下一步。
1. 新需求、功能范围、用户流程、验收标准变化后，更新 `PRD.md` 和 `TASKS.md`。
2. AI 执行规则、触发条件、编码原则或文档同步规则变化后，更新 `AGENTS.md`；如果根目录 `CLAUDE.md` 与 `AGENTS.md` 同时存在，确认 `CLAUDE.md` 第一条非空行是 `@AGENTS.md`，缺失时插入为第一行，不覆盖已有内容。
3. 目录结构、模块边界、API/service 合同、高层数据模型、技术栈、依赖、环境变量合同或部署方式变化后，先更新 `ARCHITECTURE.md`，再写相关代码。
4. 数据库引擎/实例、本地安装状态、连接方式、DB 环境变量、表结构、迁移、种子数据、备份恢复或数据库工具变化后，先更新 `DATABASE.md`；如果影响服务边界、依赖、部署或高层数据模型，同时更新 `ARCHITECTURE.md`。
5. UI 框架、组件库、样式体系、设计 token、页面、视觉风格、布局、组件行为、交互状态或响应式规则变化前先读取 `DESIGN.md`；实现必须符合其要求；新增设计规则后同步更新 `DESIGN.md`。
6. 任务状态、验证结果、剩余工作变化后，更新 `TASKS.md`。
7. 当前开发状态、本轮 Todo、已完成里程碑、下一步、阻塞、未解决 Bug、技术债、临时决策、暂停/恢复上下文变化后，更新 `PROGRESS.md`。
8. 重要产品或技术决策经用户确认后，更新 `DECISIONS.md`。
9. 调试根因、API/库踩坑、环境兼容性、项目特殊规约或重构复盘具有复用价值后，更新 `LEARNINGS.md`。
10. 用户可见功能完成后，更新 `CHANGELOG.md`。
11. 技术栈变化如果影响 UI 框架、组件库、样式体系或交互模型，必须同时更新 `ARCHITECTURE.md` 和 `DESIGN.md`。
12. 如果文档更新会改变产品含义、客户承诺、架构方向或交付计划，先给出建议文本并等待确认。
13. 用户确认后，不能继续只写代码或只回复“已确认”；必须先把确认内容更新到相应规范文档，并在 `Doc Sync Report` 中列出。
14. 软件项目执行根文档初始化或审查时，如果 `DATABASE.md` 缺失，必须从模板创建；没有数据库事实时写 `待确认`，只有确认无数据库时写 `未使用数据库`，不要把数据库状态留在聊天里。

## 操作级文档联动门禁

不要只根据用户怎么描述任务来判断是否同步文档，必须根据“准备修改的文件和行为”判断影响范围。

### 改动前

1. 列出预计修改文件，并判断影响域。
2. 按影响域读取对应规范文档。
3. 提取本次必须遵守的具体约束。
4. 如果请求与规范冲突，先提出文档更新建议或确认问题，不得直接编码。
5. 如果负责文档缺失，先从模板创建或说明缺失门禁。
6. 如果改动会改变产品范围、客户承诺、权限、数据模型、API/service 合同、架构方向、技术栈、UI 视觉方向、可复用设计规则、交付里程碑、发布状态或治理规则，先询问用户确认。

### 改动后

1. 对照实际修改文件重新检查影响域。
2. 如果新增、删除或改变了可复用事实、规则、合同、行为、UI 模式、依赖、数据结构、任务状态、交付记录、决策或经验，必须更新对应文档。
3. 如果无需更新规范文档，必须说明原因；非轻量任务还要写入 `PROGRESS.md`。
4. 验证未通过时，不能把 `TASKS.md` 或 `PROGRESS.md` 标记为完成。
5. 收尾必须输出 `Doc Sync Report`，列出读取、更新、无需更新、维度整理和待确认项。
6. 如果本轮获得用户确认，必须先写回对应规范文档，再进入实现或收尾。

### 影响域映射

| 改动区域 | 改动前必须读 | 改动后必须检查/更新 |
|---|---|---|
| UI 页面、组件、布局、CSS、Tailwind class、动效、响应式、视觉 token、UI 状态 | `DESIGN.md`，并说明命中的系统级、页面级、区域模块、组件、交互或技术实现规范 | 新增或改变可复用设计规则时更新 `DESIGN.md`；无需更新时说明原因 |
| UI 框架、组件库、样式依赖、图标系统、前端构建工具 | `ARCHITECTURE.md` 和 `DESIGN.md` | 技术栈和 UI 实现规则变化时同步更新两个文件 |
| 用户可见功能、角色、权限、业务流程、会改变产品含义的文案、验收标准 | `PRD.md` | 更新或提出 `PRD.md` 修改；业务含义变化用 `confirm` |
| API、service、类型模型、鉴权、存储、部署、应用依赖 | `ARCHITECTURE.md` | 更新或提出 `ARCHITECTURE.md` 修改；重大取舍确认后写 `DECISIONS.md` |
| 数据库安装、数据库连接、DB 环境变量、表结构、迁移、种子/测试数据、备份恢复、DB 客户端/工具 | `DATABASE.md`；影响应用边界时同时读 `ARCHITECTURE.md` | 更新或提出 `DATABASE.md` 修改；只有高层数据模型、服务边界、依赖或部署合同变化时才更新 `ARCHITECTURE.md` |
| 任务拆分、任务状态、阻塞、验证结果、下一步 | `TASKS.md` 和 `PROGRESS.md` | `TASKS.md` 记录计划任务状态，`PROGRESS.md` 记录实时状态 |
| 已确认的重要产品/技术取舍 | `DECISIONS.md` | 写入原因、影响、风险、适用范围和回滚条件 |
| 可复用调试根因、API/库踩坑、环境规约、重构复盘 | `LEARNINGS.md` | 有复用价值才更新；已有等价条目则原地更新 |
| 用户可见完成项 | `CHANGELOG.md` 和 `PROGRESS.md` | 验证通过后更新 `CHANGELOG.md` |
| AI 执行规则或 Claude Code 桥接 | `AGENTS.md` 和 `CLAUDE.md` | 更新 `AGENTS.md`；确认根 `CLAUDE.md` 首行是 `@AGENTS.md` |

前端改动的硬门禁：**没有读取 `DESIGN.md`，不得修改 UI；没有执行改动后设计同步检查，不得宣称完成。**

确认后的硬门禁：**用户已确认，规范文档未写回，不得继续编码或宣称完成。**

### Doc Sync Report 格式

触发文档门禁后，最终回复或交接记录必须包含：

| 字段 | 内容 |
|---|---|
| Docs read | 读取了哪些根文档，为什么读取 |
| Docs updated | 更新了哪些根文档，更新了什么事实/规则/状态 |
| No-update decisions | 哪些相关文档未更新，原因是什么 |
| Dimension cleanup | 检查了哪些根文档的维度结构，移动/去重/保留了什么 |
| Deferred confirmations | 哪些产品、架构、数据、UI 或交付含义仍为 `待确认` |

极小且无文档影响的局部任务可以简写为：`Doc sync: no standard docs changed because the edit did not alter product meaning, architecture contracts, database facts, reusable UI rules, task state, delivery status, decisions, or reusable learnings.`

## 文档去冗余规则

1. `AGENTS.md` 发现产品、架构、设计、任务、进度或历史内容时，移到对应文件，只保留路由入口、优先级、读取预算、触发条件、门禁和检查命令。
2. 根目录 `CLAUDE.md` 缺少首行 `@AGENTS.md` 时插入为第一行；发现重复项目规则时，只在明确文档清理任务中删除重复规则，保留 Claude Code 专用内容，禁止整体覆盖文件。
3. `ARCHITECTURE.md` 发现视觉样式、UI 文案、任务进度、临时会话记录、具体数据库连接、本地数据库安装、迁移历史或表结构清单时，分别移到 `DESIGN.md`、`PROGRESS.md`、`TASKS.md` 或 `DATABASE.md`。
4. `DATABASE.md` 发现产品需求、UI 规则、任务进度、无关架构规则、明文密码/token/secret 时，移到负责文件或删除/脱敏；只保留 env var 名称或凭据来源，不写真实密钥。
5. `DESIGN.md` 发现 API 合同、数据模型、后端逻辑或非 UI 业务规则时，移到 `ARCHITECTURE.md`；具体数据库连接和表结构移到 `DATABASE.md`。
6. `TASKS.md` 和 `PROGRESS.md` 重复时，`TASKS.md` 保留计划任务和任务级状态，`PROGRESS.md` 保留本轮 Todo、阻塞、技术债和交接备注。
7. `DECISIONS.md` 只保留已确认的重要取舍；日常实现笔记放入 `PROGRESS.md`。
8. `LEARNINGS.md` 只保留可复用经验；聊天摘要、当前进度、泛泛感想移出或删除，当前状态放入 `PROGRESS.md`，已确认重大取舍放入 `DECISIONS.md`。
9. 新增内容前先查重；已有等价内容时更新原条目，不新增近似重复条目。
10. 各根文档按固定维度组织，不能写成杂乱流水账；发现内容在错误栏目时移到正确栏目或正确文件。
11. 移动内容后删除原位置重复文字，用一句短引用指向负责文件即可。

## 文档分层规则

1. `AGENTS.md` 是路由层：只写文档入口、冲突优先级、读取预算、触发条件、门禁和检查命令，不写任何项目事实、状态或历史。
2. `CLAUDE.md` 是 Claude Code 桥接文件：第一条非空行必须是 `@AGENTS.md`；不要复制项目规则、功能进度或项目说明；已有 Claude Code 专用内容保留，除非用户要求清理。
3. `PRD.md` 是产品规范：只写产品目标、用户、范围、功能定义、验收标准，不写实现步骤和任务状态。
4. `ARCHITECTURE.md` 是地图层：写技术栈、目录拓扑、全局数据流、模块边界、API/service 合同、高层数据模型、环境变量合同、第三方技术库和核心业务逻辑边界，不写 UI 视觉规则、开发进度、具体数据库连接或迁移表清单。
5. `DATABASE.md` 是数据库运行层：写数据库引擎/实例、本地安装状态、连接方式、凭据来源、表结构、迁移、种子数据、备份恢复和 DB 工具，不写明文 secret、产品需求、UI 规则或任务进度。
6. `DESIGN.md` 是 UI 蓝图层：写视觉规则、布局规则、UI 组件行为、交互状态、响应式规则、UI 框架/组件库使用方式，不写 API 合同、数据模型或后端业务逻辑。
7. `TASKS.md` 是任务计划文档：写任务拆分、状态、验收标准和任务级验证结果，不写长期产品、架构原则或实时会话状态。
8. `PROGRESS.md` 是实时工作记忆：写当前状态、本轮 Todo、已完成里程碑、下一步、阻塞、未解决 Bug、技术债、临时决策和交接备注，不写长期规范。
9. `LEARNINGS.md` 是经验沉淀层：写调试避坑、API/库踩坑、环境兼容性问题、项目特殊规约、编码偏好和阶段性复盘，不写当前进度或聊天记录。
10. `DECISIONS.md` 是决策记录：写重要产品或技术取舍及原因，不写日常小改动。
11. `CHANGELOG.md` 是交付记录：写用户可见完成项，不写内部实现细节。

## 根文档维度结构

1. `AGENTS.md`：外置记忆入口、冲突优先级、模式和影响路由、读取预算、读写门禁、检查命令；不承载领域事实。
2. `CLAUDE.md`：首行 `@AGENTS.md` 桥接、Claude Code 专用快查；不复制治理规则。
3. `PRD.md`：产品背景、用户场景、范围边界、功能定义、业务规则、验收指标、版本边界、风险待确认。
4. `ARCHITECTURE.md`：运行环境、技术栈、目录模块、高层数据模型、API/service、数据流、安全错误日志、部署环境、工程规范、决策引用。
5. `DATABASE.md`：数据库引擎实例、本地安装、连接方式、凭据来源、表结构、迁移、种子测试数据、备份恢复、工具命令、连通性验证。
6. `DESIGN.md`：系统级基础、页面级、区域模块、基础组件、交互动态、技术实现。
7. `TASKS.md`：阶段目标、任务清单、优先级依赖、任务范围、验收检查、状态验证、阻塞风险、影响文件。
8. `PROGRESS.md`：当前状态、本轮上下文、实时 Todo、里程碑、阻塞 Bug、技术债、临时决策、验证记录、交接与重置准备。
9. `LEARNINGS.md`：触发场景、症状报错、根因、处理方式、复用规则、适用范围、相关文件、验证、失效条件。
10. `DECISIONS.md`：背景、选项、决策、原因、影响、权衡风险、适用范围、后续观察、回滚条件。
11. `CHANGELOG.md`：日期版本、新增、修改、修复、移除、影响范围、验证、关联任务。
~~~

## PRD.md

~~~markdown
# PRD.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=product -->

## 文档定位

本文件是产品规范，记录产品目标、用户、范围、功能定义和验收标准。不记录实现步骤、任务状态或开发日志。

## 1. 产品背景与目标

- 背景：
- 要解决的问题：
- 产品目标：
- 成功结果：

## 2. 用户与核心场景

| 用户类型 | 核心痛点 | 使用场景 | 成功状态 |
|---|---|---|---|
| 待确认 | 待确认 | 待确认 | 待确认 |

## 3. 范围与非目标

- 当前范围：
- 非目标范围：
- 暂不支持的平台、角色或集成：

## 4. 功能定义与优先级

| 优先级 | 功能 | 用户价值 | 验收标准 |
|---|---|---|---|
| P0 | 待确认 | 待确认 | 待确认 |

## 5. 角色、权限与业务规则

- 角色定义：
- 权限边界：
- 关键业务规则：
- 待确认规则：

## 6. 验收指标

- 核心流程验收：
- 错误、空状态、加载状态验收：
- 性能或可用性指标：
- 项目可启动、可构建、关键检查通过：

## 7. 版本边界与里程碑

| 版本/阶段 | 范围 | 验收 | 不包含 |
|---|---|---|---|
| 当前阶段 | 待确认 | 待确认 | 待确认 |

## 8. 风险与待确认

| 类型 | 问题 | 影响 | 需要谁确认 |
|---|---|---|---|
| 产品/业务 | 待确认 | 待确认 | 用户 |
~~~

## ARCHITECTURE.md

~~~markdown
# ARCHITECTURE.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=architecture -->

## 文档定位

本文件是地图层，记录技术栈、目录拓扑、全局数据流、模块边界、API/service 合同、高层数据模型、环境变量合同、第三方技术库和核心业务逻辑边界。不记录 UI 视觉规则、任务进度、临时任务记录、未确认方案、具体数据库连接、本地数据库安装状态、迁移历史或表结构清单。

## 1. 运行环境与技术栈

- 前端：
- 后端：
- 数据库/持久化依赖：仅记录架构选型与应用依赖；具体实例、连接、表结构和迁移见 `DATABASE.md`。
- 样式：
- 测试：
- 部署：
- 包管理器：
- Node/运行时版本：

## 2. 目录拓扑与模块边界

```text
.
├── src/
├── tests/
└── docs/
```

| 模块 | 职责 | 不负责 |
|---|---|---|
| 示例模块 | 说明职责 | 说明边界 |

## 3. 高层数据模型与类型定义

### TypeScript 类型

```typescript
export interface ExampleEntity {
  id: string;
  name: string;
  createdAt: string;
}
```

### 高层实体关系

表结构明细、索引、迁移状态和种子数据记录在 `DATABASE.md`，本节只写应用层实体和跨模块数据含义。

| 实体 | 关键字段 | 关系/含义 |
|---|---|---|
| ExampleEntity | id, name, createdAt | 示例业务实体 |

## 4. API / Service 合同

| 方法 | 输入 | 输出 | 说明 |
|---|---|---|---|
| listExamples | query | ExampleEntity[] | 获取列表 |

## 5. 全局数据流与状态管理

- 页面到服务层：
- 服务层到 API/数据库：
- 状态管理：
- 缓存策略：
- 错误回传：

## 6. 核心业务逻辑边界

| 业务能力 | 所在模块 | 输入 | 输出 | 不负责 |
|---|---|---|---|---|
| 示例能力 | services/example | 输入说明 | 输出说明 | 不负责说明 |

## 7. 安全、权限、错误与日志

- 鉴权：
- 权限：
- 错误处理：
- 日志：
- 隐私/敏感数据：

## 8. 部署、环境变量合同与第三方依赖

本节记录非数据库环境变量和部署合同。数据库连接变量、凭据来源、本地连接方式和实例状态记录在 `DATABASE.md`；如数据库变化影响部署边界或服务合同，再同步本文件。

| 项 | 用途 | 来源 | 是否敏感 |
|---|---|---|---|
| EXAMPLE_ENV | 示例用途 | 待确认 | 否 |

| 依赖 | 用途 | 约束 |
|---|---|---|
| 待确认 | 待确认 | 待确认 |

## 9. 工程规范与测试边界

- 组件只负责展示和局部交互。
- 数据请求放在 services/API 层。
- 复杂状态放在 hooks/store/controller。
- 类型集中维护，避免页面内散落定义。
- 手写文件超过 400 行时复审职责；超过 600 行通常应拆分，例外需说明原因。
- 架构、API、高层数据模型、技术栈、非数据库环境变量或部署合同变化后必须同步更新本文件。
- 数据库实例、连接、表结构、迁移、种子、备份或数据库工具变化后更新 `DATABASE.md`；只有影响高层数据模型、服务边界、依赖或部署合同时才同步本文件。
- 临时方案先记录在 `PROGRESS.md`；重要取舍确认后记录到 `DECISIONS.md`。

## 10. 架构决策引用

| 决策 | 来源 | 影响 |
|---|---|---|
| 待确认 | `DECISIONS.md` | 待确认 |
~~~

## DATABASE.md

~~~markdown
# DATABASE.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=database -->

## 文档定位

本文件是数据库运行层，记录数据库引擎/实例、本地安装状态、连接方式、凭据来源、schema/table 清单、迁移、种子/测试数据、备份恢复、数据库工具命令和连通性验证。不记录产品需求、UI 规则、任务进度、无关架构原则或任何明文密码/token/secret。

## 1. 数据库概览

- 数据库类型/版本：
- 部署形态：local / Docker / cloud / managed / 待确认
- 本地是否安装：
- 本地服务状态：
- 默认端口：
- 数据库名称：
- 主要用途：
- 最近更新时间：

## 2. 连接方式与凭据来源

禁止记录明文密码、token、完整连接串或真实 secret；只记录环境变量名、Secret Manager 名称、配置文件路径或凭据来源。

| 环境 | 连接方式 | Host/Port/DB | 凭据来源 | 是否可本地访问 | 验证命令 |
|---|---|---|---|---|---|
| local | 待确认 | 待确认 | `DATABASE_URL` / 待确认 | 待确认 | 待确认 |

## 3. 本地安装、启动与停止

| 方式 | 命令/入口 | 当前状态 | 备注 |
|---|---|---|---|
| Docker Compose | 待确认 | 待确认 | 待确认 |
| Native service | 待确认 | 待确认 | 待确认 |
| Cloud tunnel/proxy | 待确认 | 待确认 | 待确认 |

## 4. Schema 与表结构清单

| 表/集合 | 主键 | 重要字段 | 关系 | 索引/约束 | 说明 |
|---|---|---|---|---|---|
| 待确认 | 待确认 | 待确认 | 待确认 | 待确认 | 待确认 |

## 5. 迁移状态

| 迁移文件/版本 | 状态 | 影响表/集合 | 验证方式 | 备注 |
|---|---|---|---|---|
| 待确认 | 待确认 | 待确认 | 待确认 | 待确认 |

## 6. 种子数据与测试数据

| 数据集 | 用途 | 加载命令 | 可重置 | 注意事项 |
|---|---|---|---|---|
| 待确认 | 待确认 | 待确认 | 待确认 | 待确认 |

## 7. 备份、恢复与重置

| 操作 | 命令/流程 | 适用环境 | 风险 | 最近验证 |
|---|---|---|---|---|
| backup | 待确认 | 待确认 | 待确认 | 待确认 |
| restore | 待确认 | 待确认 | 待确认 | 待确认 |
| reset | 待确认 | 待确认 | 待确认 | 待确认 |

## 8. 工具命令与连通性检查

- CLI/客户端：
- ORM/迁移工具：
- Schema 查看命令：
- 连接检查命令：
- 常见故障排查：

## 9. 同步规则

- 数据库引擎/实例、本地安装、连接方式、DB 环境变量、表结构、迁移、种子/测试数据、备份恢复或数据库工具变化后，先更新本文件。
- 如果数据库变化影响服务边界、依赖、部署合同或高层数据模型，同时更新 `ARCHITECTURE.md`。
- 当前阻塞、临时连接问题和下一步写入 `PROGRESS.md`；已确认的重要数据库取舍写入 `DECISIONS.md`；可复用数据库踩坑写入 `LEARNINGS.md`。
- 本文件不得写真实密码、token、secret 或完整生产连接串；发现后必须脱敏，只保留凭据来源。
~~~

## DESIGN.md

~~~markdown
# DESIGN.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=design -->

## 文档定位

本文件是 UI 蓝图层，记录视觉规则、布局规则、UI 组件行为、交互状态、响应式规则、UI 框架和组件库使用方式。不记录 API 合同、数据模型、后端业务逻辑或页面开发进度。

## 1. 系统级基础规范（Global & System Level）

### 设计目标

- 产品气质：
- 信息密度：
- 可访问性目标：
- 响应式断点：

### 视觉 Token

- 色彩：
- 字体：
- 字号层级：
- 间距：
- 圆角：
- 阴影：
- 图标：

### UI 技术约束

- UI 框架：
- 组件库：
- 样式方案：
- 图标库：
- 动效方案：

## 2. 页面级规范（Page Level）

| 页面 | 目标 | 主要区域 |
|---|---|---|
| 首页 | 说明页面目标 | 导航、主内容、操作区 |

每个页面应记录：

- 页面目标：
- 信息层级：
- 首屏内容：
- 导航与操作入口：
- 空/加载/错误状态：
- 移动端适配：

## 3. 区域与模块标准（Section & Module Level）

| 区域/模块 | 职责 | 布局规则 | 状态 | 不负责 |
|---|---|---|---|---|
| 示例模块 | 展示核心信息 | 栅格/列表/表单 | loading/empty/error | API 逻辑 |

## 4. 基础组件规范（Component Level）

- 按钮：
- 表单：
- 表格：
- 卡片：
- 弹窗：
- 导航：
- 图标按钮：
- Toast/通知：

每类组件应记录：

- 使用场景：
- 变体：
- 禁用状态：
- 错误状态：
- 可访问性要求：

## 5. 交互与动态行为规范（Interaction & Dynamic Behavior）

- Loading：
- Empty：
- Error：
- Disabled：
- Success：
- 点击反馈：
- 表单校验：
- 页面跳转：
- 动效边界：
- 键盘操作：
- 焦点管理：
- 响应式行为：

## 6. 技术实现与工程规范（Technical & Code Level）

- 组件拆分：
- 样式组织：
- 设计 token 使用：
- 禁止事项：
- 浏览器/设备验证：
- 与 `ARCHITECTURE.md` 的边界：UI 技术栈或依赖变化同步更新 `ARCHITECTURE.md`，API/data/backend 规则不写入本文件。

## 同步规则

- 更改 UI 页面、视觉风格、布局、组件行为、交互状态或响应式规则前必须读取本文件，并明确本次命中的系统级、页面级、区域模块、组件、交互或技术实现规范。
- 实现必须符合本文件；如果请求与本文件冲突，先提出设计规范更新建议或确认问题，不得直接编码。
- UI 改动完成后必须执行设计同步检查：新增、删除或改变可复用视觉 token、页面规则、区域布局、组件变体、交互状态、响应式规则、UI 技术约束时，更新本文件。
- 如果无需更新本文件，必须说明原因；非轻量任务还要把“无需更新 DESIGN.md 的原因”写入 `PROGRESS.md`。
- 如果技术栈变化影响 UI 框架、组件库、样式方案、设计 token 或交互模型，必须同步更新本文件和 `ARCHITECTURE.md`。
~~~

## TASKS.md

~~~markdown
# TASKS.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=delivery -->

## 文档定位

本文件是任务计划文档，记录任务拆分、状态、验收标准和任务级验证结果。不记录长期产品原则、架构规范或临时会话记录。

## 1. 阶段目标

说明当前阶段目标。

## 2. 任务清单

| 状态 | 编号 | 任务 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| 未开始 | T-001 | 建立项目骨架 | P0 | 无 | 项目可启动，目录职责清晰 |

## 3. 优先级与依赖

- P0：
- P1：
- P2：
- 阻塞依赖：

## 4. 任务模板

### T-001 任务名称

**目标：** 说明这一步交付什么。

**范围：**
- 本任务要做的内容。

**非范围：**
- 本任务不做的内容。

**影响文件：**
- `path/to/file`

**验收标准：**
- 可执行、可验证的标准。

**状态与验证：**
- 当前状态：未开始/进行中/已完成/阻塞
- 最近验证：
- 下一步：

## 5. 阻塞与风险

| 任务 | 阻塞/风险 | 影响 | 下一步 |
|---|---|---|---|
| T-001 | 待确认 | 待确认 | 待确认 |
~~~

## PROGRESS.md

~~~markdown
# PROGRESS.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=delivery -->

## 文档定位

本文件是实时工作记忆，记录当前开发状态、本轮 Todo、已完成里程碑、下一步、阻塞、未解决 Bug、技术债、临时决策和交接备注。不记录长期产品、架构或设计规范。

## 当前状态

- 当前阶段：
- 正在处理：
- 最近完成：
- 当前阻塞：
- 下一个动作：

## 本轮上下文

- 用户最新目标：
- 已读取文档：
- 本轮影响范围：
- 不做范围：

## 本轮 Todo

| 状态 | 事项 | 验证方式 |
|---|---|---|
| todo/doing/done/blocked | 说明当前会话要完成的事项 | 说明如何确认完成 |

## 已完成里程碑

- YYYY-MM-DD：说明已完成的重要节点。

## 未解决问题

| 类型 | 问题 | 影响 | 下一步 |
|---|---|---|---|
| Bug/阻塞/待确认 | 说明问题 | 说明影响 | 说明处理动作 |

## 技术债

| 技术债 | 影响 | 建议处理时机 |
|---|---|---|
| 说明债务 | 说明风险 | 当前/后续阶段/暂缓 |

## 临时决策

| 日期 | 决策 | 原因 | 是否需要转入 DECISIONS.md |
|---|---|---|---|
| YYYY-MM-DD | 临时处理方式 | 原因 | 是/否 |

## 验证记录

| 时间 | 检查 | 结果 | 备注 |
|---|---|---|---|
| YYYY-MM-DD | lint/typecheck/test/build/manual | pass/fail/blocked | 说明 |

## 交接备注

- 恢复会话时先读本文件，再按任务读取 `TASKS.md` 和相关标准文档；涉及调试、环境、API 或依赖踩坑时读取 `LEARNINGS.md`。

## 重置会话准备

- 是否已更新 `TASKS.md`：
- 是否已更新 `LEARNINGS.md` 或 `DECISIONS.md`：
- 下一步是否清晰：
- 是否建议新建/重置会话：
~~~

## LEARNINGS.md

~~~markdown
# LEARNINGS.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=learning -->

## 文档定位

本文件是经验沉淀层，记录可跨会话复用的调试避坑、API/库踩坑、环境兼容性问题、项目特殊规约、编码偏好和阶段性复盘。不记录聊天流水、当前任务进度、泛泛感想或未确认的架构事实。

## 写入标准

只在经验未来可复用时写入：

- 错误与根因：遇到什么报错，根因是什么。
- API/库踩坑：某个版本、参数、调用顺序或兼容性限制。
- 环境规约：当前项目环境下的非标准操作要求。
- 编码偏好：已被项目反复采用或用户确认的实现偏好。
- 重构复盘：为什么放弃方案 A，采用方案 B。

## 经验条目

### YYYY-MM-DD 经验标题

- 触发场景：
- 症状/报错：
- 根因：
- 处理方式：
- 复用规则：
- 适用范围/版本：
- 相关文件/文档：
- 验证：
- 失效条件：
~~~

## DECISIONS.md

~~~markdown
# DECISIONS.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=decision -->

## 文档定位

本文件是决策记录，记录重要产品或技术取舍、原因和影响。不记录日常小改动或任务状态。

## YYYY-MM-DD 决策标题

- 背景：
- 选项：
- 决策：
- 原因：
- 影响：
- 权衡与风险：
- 适用范围：
- 后续观察：
- 回滚条件：
~~~

## CHANGELOG.md

~~~markdown
# CHANGELOG.md
<!-- vibe-memory: status=proposed; verified_at=待确认; verified_commit=待确认; owner=delivery -->

## 文档定位

本文件是交付记录，记录用户可见的完成项、修改和修复。不记录内部实现细节或临时开发过程。

## YYYY-MM-DD / 版本

- 新增：
- 修改：
- 修复：
- 移除：
- 影响范围：
- 验证：
- 关联任务：
~~~
