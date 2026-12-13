---
title: github__Tencent__teamai-cli overview
domain: code-knowledge
---

# github__Tencent__teamai-cli

**3157 facts** extracted from 220 files.
Graph: 1145 nodes, 1207 edges.

## Module Structure

| Module | Facts | Components | Interfaces |
|--------|-------|------------|------------|
| src | 1004 | 716 | 230 |
| oxlint-plugin-teamai | 140 | 125 | 9 |
| scripts | 35 | 28 | 5 |
| packages | 28 | 22 | 2 |

## Dependencies

- **scripts** → src, packages
- **src** → oxlint-plugin-teamai, tsup.config.ts, vitest.config.ts, vitest.e2e.config.ts, vitest.windows.config.ts, packages, scripts
- **packages** → oxlint-plugin-teamai
- **vitest.windows.config.ts** → vitest.config.ts

## Interfaces

Types: MQ(2)

## Key Dependency Paths

- HookHandler (src/hook-dispatch.ts): HookHandler → defineRule → importedName
- HandlerRegistration (src/hook-dispatch.ts): HandlerRegistration → defineRule → importedName
- observerReads (scripts/verify/observer.ts): observerReads
- attemptsObserved (scripts/verify/observer.ts): attemptsObserved
- Listed (scripts/verify/observer.ts): Listed

---

## AI Architecture Narrative

# Codebase 概览

## 项目概述

TeamAI（npm 包 `teamai-cli`，当前版本 0.22.0）是一个 CLI，用来在 git 仓库里统一管理团队的 skills、rules、agents、learnings、models、MCP 等 AI 编程工具资源，并把它们同步到每位成员使用的 AI 工具（Claude Code、Codex、CodeBuddy、OpenCode 等）中。团队资源放在团队仓库里，`teamai pull` 按默认层、团队根、namespace 三层解析后分发到各工具；AI 相关的批量工作则以工作流（workflow）的形式在 driver 上运行。

核心能力：
- 🔄 **资源同步**：`teamai pull` 把团队资源按层解析并投递到每个成员使用的工具
- 📤 **分享推送**：`teamai push` 生成分支与 PR，经评审合并后全员生效
- ⚙️ **工作流引擎**：用 `workflows/*.yaml` 或 `workflows/<name>/WORKFLOW.yaml` 定义 AI 工作流，团队可用同名文件替换默认流程
- 🧑‍⚖️ **评分器**：`scorers/*.md` 定义评分标准，由 `teamai-score` 工作流判定 AI 产出
- 🧠 **Team Context（beta）**：`teamai recall` 搜索团队经验，`teamai import --from-repo` 构建代码知识图谱
- 📊 **Team Improvement（beta）**：`teamai dashboard` 本地看板、`teamai digest` 周报、会话摘要与分享
- 🛡️ **沙箱运行**：工作流步骤可在 docker、podman、bwrap、seatbelt、vercel 等沙箱中执行

## 技术栈

| 维度 | 技术 |
|------|------|
| 语言 | **TypeScript**（devDependency `typescript ^7.0.2`） |
| 运行时 | **Node.js 20+**（`npm run lint` 需要 ^20.19 或 >=22.12） |
| 包结构 | **npm workspaces**（`packages/*`），模块为 ESM（`"type": "module"`） |
| 构建 | **tsup ^8.3.0**，输出 `dist/`，入口为 `dist/index.js` |
| 测试 | **Vitest ^4.1.12**，覆盖率 `@vitest/coverage-v8 ^4.1.12`，属性测试 `fast-check ^4.10.2` |
| 代码检查 | **oxlint 1.85.0**（type-aware），仓库自研规则 `oxlint-plugin-teamai/`，文档检查 `scripts/check-docs.mjs` |
| CLI 框架 | **commander ^12.1.0** |
| 参数校验 | **zod ^4.6.7**，在边界解析输入 |
| Git 操作 | **simple-git ^4.0.2**、cross-spawn ^7.0.6 |
| 配置与格式 | yaml ^2.6.0、smol-toml ^1.9.1、json5 ^2.2.3、jsonc-parser ^3.3.1、gray-matter ^4.0.3 |
| 代码解析 | web-tree-sitter 0.25.10、tree-sitter-wasms 0.1.13 |
| 沙箱 | @vercel/sandbox ^3.9.1 |
| 终端输出 | chalk ^5.3.0、ora ^8.1.0、listr2 ^9.0.5 |
| 其他 | fs-extra ^11.2.0、fflate ^0.8.3、semver ^7.8.5、zod |

## 目录结构与模块职责

```
teamai-cli/
├── src/
│   ├── index.ts                    # CLI 入口，注册所有命令
│   ├── cli.ts / bin.ts             # 命令装配与可执行入口
│   ├── global-options.ts           # 全局选项定义
│   │
│   ├── ┌─ 同步与分发（pull / push）──────────────────────┐
│   ├── │ pull.ts                   # 拉取并投递团队资源
│   ├── │ push.ts / push-file.ts    # 生成分支与 PR 推送资源
│   ├── │ namespace-resolver.ts     # namespace 解析
│   ├── │ manifest-schema.ts        # teamai.yaml 清单结构
│   ├── │ delivered-copies / git-exclude*.ts  # 已投递文件记录与 git 排除
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 工具适配（tool-*）─────────────────────────────┐
│   ├── │ tools.ts                  # TOOLS 表：每个工具的单一事实来源
│   ├── │ tool-registry.ts          # 工具注册与查询
│   ├── │ tool-home.ts / tool-instances.ts  # 工具目录定位
│   ├── │ *-hooks.ts                # 各工具的 hook 写入（claude、codex、opencode 等）
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 工作流引擎（workflow/）─────────────────────────┐
│   ├── │ engine.ts / parse.ts      # 工作流解析与执行
│   ├── │ steps/ / expression.ts   # 步骤类型与表达式
│   ├── │ drivers/ / runtimes/     # 驱动器与运行时（唯一启动 AI 工具的地方）
│   ├── │ conformance/             # 运行时协议一致性测试
│   ├── │ limits.ts / leases       # 并发、用量限制与租约
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 评分器（score）────────────────────────────────┐
│   ├── │ score-commands.ts / score-verbs.ts   # teamai-score 的入口
│   ├── │ score-drain.ts / default-scorers.ts # 评分队列与默认评分契约
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 团队知识（Team Context）─────────────────────────┐
│   ├── │ recall.ts / recall-*.ts   # 经验检索、开关、质量与采纳统计
│   ├── │ codebase*.ts / wiki-engine/  # 代码知识图谱与 teamwiki
│   ├── │ import*.ts               # 从 repo、MR、iwiki、规则导入
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 会话与学习 ────────────────────────────────────┐
│   ├── │ session-*.ts / save-session.ts  # 会话摘要与迁移
│   ├── │ contribute.ts / votes.ts       # 学习提交与投票
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 看板与统计 ────────────────────────────────────┐
│   ├── │ dashboard.ts / dashboard/    # 本地看板服务与 Web UI
│   ├── │ digest.ts / stats.ts / usage-tracker.ts / viz*.ts
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 成员、角色、项目 ──────────────────────────────┐
│   ├── │ members.ts / roles.ts / projects.ts / role-assignments.ts
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ MCP / 模型 / 环境变量 ─────────────────────────┐
│   ├── │ mcp-cmd.ts / mcp-reconcile.ts / models/ / models-cmd.ts
│   ├── │ env-*.ts / secret-store.ts
│   ├── └─────────────────────────────────────────────────┘
│   │
│   ├── ┌─ 诊断与维护 ────────────────────────────────────┐
│   ├── │ doctor*.ts / status.ts / maintenance/
│   ├── │ uninstall.ts / remove.ts / migrate.ts
│   ├── └─────────────────────────────────────────────────┘
│   │
│   └── __tests__/                  # 单元与 E2E 测试（含隔离 HOME 的 setupFiles）
│
├── packages/                       # npm workspace：tool-*、runtime-*、provider-core、shared 等
├── oxlint-plugin-teamai/           # 仓库自研 lint 规则（见其 README）
├── scripts/                        # 文档检查、verify 世界、上下文与等待预算
├── website/                        # 独立的公开站点（自有包与构建）
├── skills/teamai/                  # 唯一随包发布的 skill
├── skill-data/                     # 智能体运行时按需读取的资料
├── workflows/                      # 默认工作流（团队可按同名替换）
├── scorers/                        # 默认评分标准
├── drivers/ runtimes/ sandboxes/   # 驱动器、运行时、沙箱的 YAML 定义
├── agents/ rules/ hooks/           # 默认层的 agent、规则与 hook 资源
└── docs/                           # dev/（架构决策）、guide/（成员指南，含中英文）
```

## 数据与配置

**团队仓库（由团队维护）**

```
<team-repo>/
├── teamai.yaml          # 清单，含 packages（团队包）
├── culture.md           # 团队文化
├── skills/<name>/SKILL.md
├── rules/*.md
├── claudemd/*.md 或 agentsmd/*.md   # 共享指令
├── agents/<name>.yaml
├── env/env.yaml
├── hooks/hooks.yaml
├── mcp/mcp.yaml
├── models/models.yaml
├── docs/ learnings/ teamwiki/
└── <namespace>/         # 只发给声明了该 namespace 的角色和项目
```

**成员本机（运行时数据）**

- `~/.teamai/`：用户级安装数据，`teamai init` 与 `pull` 会写入这里
- 各工具自己的配置目录（如 `CLAUDE_CONFIG_DIR`、`CODEX_HOME` 所指向的目录）：pull 投递的 skills、rules、hooks、MCP 等写在这里
- `<repo>/.teamai/`：旧版工作区数据，`init`、`pull`、`push` 首次运行时会迁移到新分区
- `<repo>/.teamai/workflow-worktrees/`：工作流运行所用的 git worktree

**默认层的工作流与运行时定义**

- `workflows/`：默认工作流（单文件或文件夹形式）
- `drivers/`：驱动器（claude、codex、opencode、local、sandbox、paseo、t3）
- `runtimes/`：运行时（sandbox、paseo、t3）
- `sandboxes/`：沙箱（default、docker、podman、bwrap、seatbelt、sbx、vercel）

## 核心数据流

### 1. 资源同步（`teamai pull`）

```
触发点（SessionStart hook 或用户执行 teamai pull）
    │
    ├─ 1. 读取团队仓库清单（teamai.yaml）与 team repo 模式（git / http / self）
    │   └─ 按 scope（user / workspace）、角色、项目筛选资源
    ├─ 2. 三层解析每个资源：teamai 默认 → 团队根同名替换 → 生效的 namespace
    │   └─ 同名资源以更靠后的层为准 → 结果
    ├─ 3. 按 TOOLS 表把资源写入每个成员使用的工具（tool-* 适配器）
    │   └─ 同时写入投递记录，供后续 pull 与 uninstall 清理
    └─ ✅ 完成（输出在 pull 结束时报告）
```

### 2. 分享推送（`teamai push`）

```
触发点（用户执行 teamai push）
    │
    ├─ 1. 收集本地改动的资源文件
    │   └─ 按 namespace 归位（push-namespaces.ts）
    ├─ 2. 创建分支并提交 → 推送到 origin
    │   └─ 远端为 Tencent/teamai-cli 之外的团队仓库 → 生成 PR 链接
    ├─ 3. 评审、合并 → 团队仓库 main 更新
    │   └─ 每位成员下次 SessionStart 的 pull 生效 → ✅ 完成
```

### 3. 工作流运行（`teamai <功能命令>` 或 `teamai start/next/report`）

```
触发点（用户执行功能命令，或在工作流中执行 start）
    │
    ├─ 1. 解析工作流：团队同名文件优先，否则使用默认 workflows/<name>
    │   └─ 功能命令通过 runShortcut 启动默认工作流，driver 取自 workflows.driver（未设置则 local）
    ├─ 2. 按步骤执行
    │   ├─ command 步骤 → 本地执行命令
    │   ├─ prompt / answer 步骤 → 由 driver 启动 AI 工具（唯一允许启动 AI 的路径）
    │   ├─ workflow 步骤 → 运行另一个工作流（可组合）
    │   └─ parallel / loop / for_each → 并发与循环控制
    ├─ 3. 评判需要判断的产出 → 调用 teamai-score，按 scorers/<name>.md 评分
    └─ ✅ 完成，或 ❌ 失败/超时/取消时按 ends 语义收尾（未完成步骤被取消）
```

### 4. 评分与学习回流（`teamai-score`、`teamai self-improvement`）

```
触发点（工作流步骤产出，或 teamai self-improvement run）
    │
    ├─ 1. 由 teamai-score 工作流读取产出与对应评分器
    │   └─ 团队的同名评分器替换默认评分器
    ├─ 2. 记录结果；反复失败的模式可生成改进 PR（改 harness、加回归任务）
    └─ ✅ 完成
```

## 关键接口与抽象

以下签名取自已读取的源码片段。其余接口只列出位置，未在本次上下文中展开。

**工具路径配置（`src/types.ts`，zod schema）**

```typescript
export const ToolPathsSchema = z.object({
  skills: z.string().optional(),
  rules: z.string().optional(),
  settings: z.string().optional(),
  hooks: z.string().optional(),      // 不把 hook 存进 settings 的工具使用独立文件
  claudemd: z.string().optional(),
  agents: z.string().optional(),     // 不支持 subagent 的工具省略，agents 同步跳过它
  mcp: z.string().optional(),        // 用户级 MCP 配置，省略表示不支持 MCP
  mcpProject: z.string().optional(), // 项目级 MCP 配置，从不继承 mcp 的值
  // 用户级路径覆盖（如 OpenCode 的用户配置位于 ~/.config/...）
});
```

- **`TOOLS`（`src/tools.ts`）**：每个工具的单一事实来源。新增工具或改变写入位置，须更新其条目。
- **工具注册（`src/tool-registry.ts`）**：提供 `toolOf`、`descriptorOf`、`channelsOf`、`toolRootsKeyOf` 等查询。
- **工作流步骤与驱动（`src/workflow/`）**：步骤类型为 command、prompt、answer、workflow，外加 parallel、loop、for_each。AI 只能经驱动器启动。
- **运行时协议（`docs/guide/runtime-protocol.md`）**：在自定义运行时上执行步骤所需的协议。
- **评分契约（`src/default-scorers.ts`）**：默认评分器提供的变量，以及 pull 拒绝接受的内容。
- **lint 规则（`oxlint-plugin-teamai/`）**：例如 `teamai/launch-through-workflows`（禁止在 `src/workflow/` 之外导入启动器）、`teamai/tool-facts`（工具列表只能在 `TOOLS` 中出现）、`teamai/remove-delivered`（pull 中禁止裸删除）。

## 配置系统

**优先级（层）**

1. teamai 默认层：仓库内置的 agents、rules、skills、workflows、scorers
2. 团队根：团队仓库中的同名资源替换默认层
3. 生效的 namespace：只投递给声明了该 namespace 的角色或项目

团队替换按资源名进行。`<namespace>/` 子目录下的资源只发给声明它的角色和项目。

**scope 检测**

- `user`：投递到成员的用户级工具目录（`~/.teamai` 及各工具的用户配置目录）
- `workspace`：投递到当前项目或工作区内
- 具体的 scope 选择逻辑由 `src/scope-selection.ts` 与 `src/global-options.ts` 决定（⚠️ 仅依据文件名推断，未读取其实现）

**关键环境变量**

- `CLAUDE_CONFIG_DIR`、`CODEX_HOME`、`CURSOR_DATA_DIR`、`CURSOR_CONFIG_DIR`：改变工具根目录，测试环境会清除它们
- `TEAMAI_*`：teamai 自身的运行变量。在沙箱外运行 CLI 时，它们可能指向真实 HOME

**配置示例（`teamai.yaml` 的 `packages` 字段）**

团队包通过 `teamai.yaml` 的 `packages` 声明。其余配置文件的字段结构未在本次上下文中读取。

## 性能与可靠性

| 机制 | 作用 | 依据 |
|------|------|------|
| Agent 等待预算 | 统计 hook 与 pull 让智能体等待的进程数（首次与二次运行分别统计），CI 与 main 对比 | `scripts/agent-wait-budget.ts`（✅ AGENTS.md） |
| 上下文预算 | 统计默认层注入智能体上下文的文本大小（常驻、渐进披露、hook 事件），CI 与 main 对比 | `scripts/agent-context-budget.mjs`（✅ AGENTS.md） |
| 后置处理 | hook 返回后再做智能体不需要立刻得到的工作，减少等待 | 编码规则（✅ AGENTS.md）；`src/post-pull.ts`（⚠️ 文件名推断） |
| Hook 快速路径 | hook 调度走快速路径，减少进程启动 | `src/hook-fast-path.ts`、`src/hook-dispatch.ts`（⚠️ 文件名推断） |
| 工作流并发 | parallel 步骤与 fan-out 并发执行 | `src/workflow/fan-out.ts`（✅ 文档提及 parallel；⚠️ 实现推断） |
| 用量与并发限制 | 限制工作流的 AI 用量和并发 | `src/workflow/limits.ts`、`usage-limits.ts`（⚠️ 文件名推断） |
| 租约 | 防止多个运行争用同一资源 | `src/workflow/lease-wire.ts`（⚠️ 文件名推断） |
| 缓存 | 工作流与代码图谱缓存，可用 `--cache-status` 查看 | `src/cache-cmd.ts`、`src/workflow/cache.ts`（⚠️ 文件名推断） |
| 投递记录与清理 | pull 记录投递文件，后续 pull 和 `teamai uninstall` 按记录清理 | `delivered-copies`、`remove-delivered` 规则（✅ AGENTS.md） |
| 沙箱隔离 | 工作流步骤在容器或系统沙箱中执行 | `sandboxes/*.yaml`、`docs/guide/runtime-sandbox.md`（✅） |
| 超时 | 未在本次上下文中确认各步骤的默认超时值 | 未确认 |

## 架构决策与权衡

- **为什么工作流优先，而不是把功能写进代码：** 团队需要替换步骤、顺序、提示词和阈值，这些只能靠 YAML 和同名替换完成。代码只保留团队不能改的不变量，功能命令只是启动默认工作流的快捷方式。
- **为什么只允许驱动器启动 AI，而不是功能代码直接调用：** 所有 AI 调用都经过 driver 与步骤，才能统一做沙箱、超时、审计与失败处理，并由 `teamai/launch-through-workflows` 在 lint 阶段强制。
- **为什么判断交给 scorer，而不是直接调用 AI：** 评分标准是团队资产，应可替换、可版本化；`teamai-score` 统一判定，代码只约束变量与拒绝条件。
- **为什么复杂度放在 `TOOLS` 表，而不是散落各处：** 每个工具的路径、hook 与能力只写在一个条目中，共享代码保持与工具无关，`teamai/tool-facts` 阻止在其他位置复制工具列表。
- **为什么 hook 与 pull 要控制等待：** 智能体会等待每个 hook 与 pull 返回，因此用等待预算度量增长，并把后置工作移到 hook 返回之后，而不是只看耗时。
- **为什么在边界用 zod 解析输入：** 团队仓库的 YAML、各工具的外部配置格式都不可信，在入口解析后内部使用推断类型，避免 `any` 在模块间扩散。

## 已知限制与演进方向

- **工具与运行环境覆盖不完整：** 本地只能跑 Claude Code 的完整验证。Codex、CodeBuddy、OpenCode 及 `gitlab`、`github` 等 Git 平台主要依赖 CI。这些验证需要在 CI 中补齐。（✅ AGENTS.md 的测试矩阵说明）
- **Windows 路径覆盖有限：** Windows CI 只运行部分测试。最近的修复（portable Git Bash 用于导入）说明跨平台路径仍是高风险区。（✅ AGENTS.md 与最近提交；⚠️ 覆盖范围推断）
- **Team Context 与 Team Improvement 仍为 beta：** recall、代码图谱、dashboard 的行为可能继续变化。（✅ product-overview）
- **设计文档待落地或待确认状态：** `docs/designs/` 下有 model-profiles、tool-packages、workflow-step-roles、gitcode-provider、workspace-children 五份设计，实现状态未在本次上下文中确认。（⚠️）
- **工作流步骤间的组合成本：** 团队需要靠 `workflow:` 步骤复用已有工作流，但嵌套调用的可观测性与失败传播是否完整，未在本次上下文中核实。（⚠️）

## 测试覆盖

| 层级 | 规模 | 说明 |
|------|------|------|
| 单元测试（Vitest，`npx vitest run`） | `src/` 下 **1135** 个 `*.test.ts`；全仓 `*.test.ts` 共 **1319** 个（含 `oxlint-plugin-teamai` 等） | 数量为本地 `find` 统计，未统计 `it` 用例数 |
| E2E 测试（`npm run test:e2e`，先 build） | 文件数未统计（⚠️） | 配置包含 `src/__tests__/e2e/**`、`src/__tests__/*-e2e.test.ts`、`validation/*.test.ts`；每个用例在隔离 HOME 与清空的会话环境变量中运行 |
| Lint 规则测试 | 每条规则配 fixture，使用 `ruleHarness` | `oxlint-plugin-teamai/`（✅ AGENTS.md） |
| 类型检查（`npm run typecheck`） | 全仓 | `tsc --noEmit` 与插件的 `tsc -p` |
| 真实 CLI 验证（`npm run verify:world`） | 运行时代码的 PR 必须提供至少一次记录 | 每次运行时变更须在 PR 中贴出实际通过的记录（✅ AGENTS.md） |
| 覆盖率 | **未提供数据**，本次未运行 | 可运行 `npm run test:coverage` 获取 |

## 备注

- ✅ 有文档或配置佐证的信息：版本号与依赖（`package.json`）、Node 版本要求、测试与构建命令、lint 规则名、团队仓库结构（`docs/product-overview.md`）、scope 与层级规则、等待预算与上下文预算、工具矩阵限制（`AGENTS.md`）、`ToolPathsSchema` 片段（`src/types.ts`）、`src/index.ts` 的入口说明、`vitest.e2e.config.ts` 的 E2E 范围。
- ⚠️ 基于代码结构或文件名推断的信息：目录树中各文件的功能描述（未逐一读取实现）、性能机制的具体实现、scope 检测的具体逻辑、工作流引擎的步骤语义细节、设计文档的落地状态、E2E 文件数量、超时默认值、覆盖率数字。
- 本次未运行测试套件，也未运行 `verify:world`，因此文档中不含任何测试通过的结论。