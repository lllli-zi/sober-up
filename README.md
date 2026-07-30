# Vibe Sober Up

`vibe-sober-up` 是一个面向 Vibe Coding 的外置项目记忆与 Agent Engineering Harness。它把容易遗失在对话上下文中的需求、架构、数据库、设计、任务、进度、决策和经验，持续写入职责明确的 Markdown 文件，并用可执行检查验证确定性规则。

项目记忆采用**树状入口、图状关联、单一权威节点**：模型从根规则和当前任务开始，沿任务相关分支逐层读取；跨领域事实通过稳定 ID 和链接关联，不复制长段内容。

`AGENTS.md` 只能是路由器，不保存项目事实或历史。每个稳定事实带有状态、责任域和最近验证版本；相同有效性的一组事实可继承显式章节状态，不同状态必须分别标记。程序生成的哈希、变更指纹和最新检查记录保存在 `.vibe/`，避免正文越写越长。

它不是单纯的项目文档生成器，也不替代代码测试、代码审查或项目自身的工程规范。它的核心价值是建立一个可恢复、可检索、可验证的外置工作记忆，让 Codex、Claude Code、不同模型或新会话能够先查项目事实，再继续开发。

## 核心作用

1. **建立外置工作记忆**：将任务状态、当前进度、阻塞、未决 Bug、临时决定和下一步持久化到本地文件。
2. **按需加载上下文**：根据任务只读取相关规范文件，避免每次把全部项目资料塞进上下文。
3. **防止代码与文档漂移**：通过读前检查、写前对齐和完成后同步，让需求、实现和项目文档保持一致。
4. **支持跨模型与跨会话恢复**：新模型先读取 `AGENTS.md`、`TASKS.md`、`PROGRESS.md`，再按任务读取相关标准文档。
5. **沉淀可复用经验**：将调试根因、库行为、环境限制和重构经验写入 `LEARNINGS.md`，避免重复踩坑。
6. **控制上下文与 Token 消耗**：把冗长对话压缩为精确、去重、按职责存放的项目事实。
7. **机械执行确定性规则**：检查桥接、断链、重复 ID、孤立规格、完成证据和疑似密钥，不依赖模型记忆。
8. **保证记忆新鲜度**：项目变化后必须更新责任文档，或为当前变更指纹记录简短的无需更新原因；下一次代码变化自动使旧确认失效。
9. **记忆垃圾回收**：发现重复、断链、孤立规格、过期进度或文档超出预算时，触发合并、压缩和归档。

## 执行模式

| 模式 | 适用场景 | 成本控制 |
|---|---|---|
| Fast | 局部、可逆且不改变稳定事实 | 只读规则、目标代码和相关测试 |
| Governed | 产品、架构、数据库、设计或交付事实可能变化 | 只读受影响领域文档 |
| Spec | 跨模块、高风险、歧义或跨会话功能 | 增加一个功能规格和追踪证据 |
| Bootstrap/Audit | 初始化、缺失、漂移或文档审查 | 全面建立/整理外置记忆 |
| Handoff/Compact | 恢复、模型切换、暂停或上下文压缩 | 从当前任务游标沿链接恢复 |

每种模式都有读取预算。找到足够确定范围、约束、目标文件和验证方式的信息后立即停止，不因“保险”读取全部 Markdown。

## 标准工作流

```text
收到指令
-> Read-Plan：读取任务所需的本地记忆与规范
-> 对齐检查：识别歧义、冲突、缺失事实和过期文档
-> Write-Plan：必要时先更新或提议更新责任文档
-> 最小实现：只完成当前可验证任务
-> 针对性验证：测试、类型检查、构建或人工检查
-> 文档同步：按实际改动更新对应文档
-> 状态闭环：验证通过后更新 TASKS/PROGRESS
-> Doc Sync Report：报告读取、更新、未更新和待确认项
```

涉及产品范围、角色权限、认证模型、持久化语义、破坏性迁移、价格、生产/安全设置等 L3 高风险变更，必须先获得用户确认，再写入规范文档并继续编码。L1 直接处理；L2 说明假设和影响后采用最低风险兼容解释。纯格式、错别字、去重和不改变含义的职责整理可以直接处理。

Fast 模式不创建规格、稳定 ID、学习或交付记录。复杂功能才使用：

```text
specs/<feature>/
├── spec.md
├── plan.md
├── tasks.md
└── evidence.md
```

## 项目根目录文档

以下文件默认放在项目根目录。例如项目目录是 `A/`，文件路径就是 `A/AGENTS.md`、`A/PRD.md` 等。

| 文件 | 单一职责 |
|---|---|
| `AGENTS.md` | AI 工作规则、编码原则、禁止事项和文档触发规则 |
| `CLAUDE.md` | Claude Code 桥接；存在时首个非空行应为 `@AGENTS.md`，不得覆盖原有专属内容 |
| `PRD.md` | 产品问题、目标用户、功能范围、明确不做项和验收标准 |
| `ARCHITECTURE.md` | 技术栈、目录结构、数据流、模块边界、权限模型、外部服务和部署方式 |
| `DATABASE.md` | 数据库实例、本地安装、连接方式、表结构、迁移、种子数据、备份恢复和工具 |
| `DESIGN.md` | UI 视觉、页面、模块、组件、交互、响应式和前端实现规范 |
| `TASKS.md` | 可执行任务拆分、任务状态和任务级验证条件 |
| `PROGRESS.md` | 当前开发状态、会话 Todo、阻塞、未决 Bug、下一步和交接信息 |
| `DECISIONS.md` | 已确认的重要产品或技术取舍、原因、影响和回退条件 |
| `LEARNINGS.md` | 可复用的调试根因、API/库踩坑、环境限制和阶段性经验 |
| `CHANGELOG.md` | 已验证的用户可见交付记录 |

Skill 会检查文件职责、结构、重复内容和相互冲突。相同事实只保留一个权威位置，其他文件使用简短引用，不复制长段内容。

## 与 Vibe Coding 开发约束的关系

结论：**核心理念高度契合，但不是完全等价的两套规则。**

- Vibe Coding 开发约束回答：怎样用最小、正确、可验证的修改安全完成编码任务。
- `vibe-sober-up` 回答：怎样把项目事实和开发状态存入外置记忆，并在代码变更前后保持文档同步。
- 两者组合后形成完整闭环：工程约束负责实现质量，Skill 负责上下文恢复、事实检索和文档一致性。

| 开发约束 | 当前 Skill 覆盖情况 |
|---|---|
| 理解目标与定位代码 | 已覆盖：Mandatory Start、Read-Plan、按需读取和歧义确认 |
| 按任务规模规划 | 已覆盖：Fast、Governed、Spec、Bootstrap/Audit 和 Handoff/Compact 分级 |
| 最小充分实现 | 已覆盖：简洁优先、精准修改、只做当前任务 |
| 分层验证 | 已覆盖：从低成本到高成本，证据充分后停止 |
| 失败处理 | 已覆盖：失败记录证据；同一假设连续两次无进展后重新诊断 |
| 控制资源消耗 | 已覆盖核心路径：按模式读取、渐进披露，避免默认全仓分析和全量验证 |
| 高风险操作 | 部分覆盖：包含风险分级、Git 检查点、数据库和秘密信息规则，但不替代生产安全规范 |
| 最终审查与停止 | 已覆盖：验证、文档同步、机械检查和可恢复状态共同构成完成门禁 |
| 如实报告 | 已覆盖：必须报告实际验证、阻塞、残余风险和文档同步结果 |

因此，不应只依赖本 Skill 取代项目的 `AGENTS.md` 编码约束。推荐将“最小、正确、可验证”的开发规则保留在 `AGENTS.md`，由本 Skill 负责触发读取、文档写回、去重和状态闭环。

## 适用场景

- 新建项目并建立根目录规范文档。
- 项目在长对话中出现需求、架构、设计或进度遗忘。
- 切换模型、新建会话或恢复中断任务。
- 修改产品范围、技术栈、数据库、API、UI 规范或部署方式。
- 需要整理职责混乱、重复或逐渐膨胀的根目录 Markdown 文件。
- 完成复杂调试或重构后需要沉淀可复用经验。

对于成熟项目中的纯局部代码修改，如果不影响产品、架构、数据库、设计、任务、交付、决策或经验记录，可不启动完整文档流程。

## 使用方式

在支持本地 Skill 的开发工具中明确调用：

```text
$vibe-sober-up
```

推荐提示：

```text
使用 $vibe-sober-up 检查项目根目录文档，恢复当前进度，
按实际代码和需求检查一致性，只对需要改变含义的内容向我确认。
```

Skill 默认安装路径：

```text
/Users/z/.agents/skills/vibe-sober-up/
```

## Git 行为

Skill 会在大型功能、重构、依赖升级或数据库结构变更前检查 Git 状态，并建议建立可回退的提交点。它**不会自动提交代码**，除非用户明确要求或确认提交。

## Claude Code

Claude Code 通过根目录 `CLAUDE.md` 的首行 `@AGENTS.md` 加载项目规则，但不会自动加载 Codex 安装目录中的 Skill。Bootstrap/Audit 模式应安装项目本地 Harness：

```bash
python3 /Users/z/.agents/skills/vibe-sober-up/vibe_doctor.py install . --claude-hook
python3 .vibe/vibe_doctor.py check . --strict
```

安装器会保留现有 `CLAUDE.md` 和 `.claude/settings.json` 内容，只增加一个幂等 `Stop` Hook。Claude Code 中可用 `/memory` 和 `/hooks` 检查加载状态。

Claude Code 编辑操作会被轻量记录。结束时若代码影响设计、数据库或架构，而责任文档未更新，Hook 会阻止结束。确定只是局部修改时，可绑定当前变更指纹记录简短原因：

```bash
python3 .vibe/vibe_doctor.py acknowledge . \
  --domain design \
  --reason "仅修正拼写，未改变可复用设计规则"
```

检查成功后 `.vibe/last-check.json` 自动保存最新文档哈希、变更文件和检查时间。

## 验证

结构快速检查：

```bash
rtk python3 -m unittest /Users/z/.agents/skills/vibe-sober-up/tests/test_vibe_doctor.py
rtk python3 /Users/z/.agents/skills/vibe-sober-up/quick_validate.py
```

行为验证场景位于：

```text
references/pressure-test-scenarios.md
```

验证记录和待修复问题分别位于：

```text
references/validation-results.md
references/skill-issues.md
```

## 文件结构

```text
vibe-sober-up/
├── README.md
├── SKILL.md
├── vibe_doctor.py
├── quick_validate.py
├── tests/
│   └── test_vibe_doctor.py
├── agents/
│   └── openai.yaml
├── docs/superpowers/specs/
│   └── 2026-07-30-v2-harness-design.md
└── references/
    ├── harness-protocol.md
    ├── project-doc-templates.md
    ├── root-agents-template.md
    ├── pressure-test-scenarios.md
    ├── validation-results.md
    └── skill-issues.md
```

`SKILL.md` 是执行规则的唯一来源；本文件用于说明作用、边界和使用方法。两者不应分别维护互相冲突的行为规则。
