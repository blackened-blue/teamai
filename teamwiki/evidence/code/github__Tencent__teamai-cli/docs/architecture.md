# teamai-cli 技术架构总览

## 项目概述

teamai-cli（npm 包 `teamai-cli`）是一个 CLI，用来管理团队在 git 仓库中的 AI 编码资源，包括技能（skills）、规则（rules）、agent 定义、学习记录、模型、MCP 配置和工作流，并把这些资源同步到 Claude Code、Codex、CodeBuddy、OpenCode、Cursor、Copilot 等 AI 编码工具中。`teamai pull` 按 teamai 默认层、团队根目录、命名空间的顺序解析每个资源，再交付给成员使用的每个工具，并通过可撤销的交付账本支持 `uninstall`。AI 工作以工作流（workflow）的形式运行，由驱动器（driver）负责启动 AI 工具；工作流定义和评分器（scorer）都可以被团队同名文件替换。此外，项目还提供代码知识抽取（AST）与 wiki 构建、agent hook 观测、本地 Web 面板，以及用于验证的沙箱环境（verify world）和 lint 门禁。

## 架构图

箭头表示调用方向，`▼` 为上层调用下层。

```
[入口层]
  teamai CLI (src/cli.ts)   Hook 进程 (hook-dispatch)   teamai dashboard (src/dashboard/)   teamai skill (skill-data/)
        │                          │                             │
        ▼                          ▼                             ▼
[编排层]  src/workflow/
  runShortcut → engine.ts → parse.ts / expression.ts
     │  drivers/ (local 等) ──spawn──▶ AI 工具 CLI
     │  步骤: answer / prompt（唯一的 AI 调用路径）· workflow:（嵌套运行）
     │  判定: teamai-score → scorers/<name>.md
     │  默认工作流 workflows/，默认评分器 scorers/（团队同名文件覆盖）
        ▼
[资源与交付层]
  pull.ts → namespace-resolver.ts（默认层 → 团队根 → 命名空间）
  tools.ts（TOOLS 表）· delivery-ledger.ts（交付账本）· hook-dispatch.ts
        │                                   │
        ▼                                   ▼
[工具适配层 packages/]                 [仓库访问层 src/providers/]
  Claude · Codex · Cursor · Copilot       git · github · gitlab · cnb
  · CodeBuddy · OpenCode                  · gitcode · tgit
  runtime-tools（工作流工具步骤）          模式: git / http / self
        │ 写文件                            │ git / HTTP API
        ▼                                   ▼
[存储]
  工具配置目录（~/.claude 等）· ~/.teamai · 团队仓库（git）· 缓存索引（含 GC）· 工作流运行记录

[知识层]  src/wiki-engine/ · codebase-extract.ts（AST）→ 搜索索引 / wiki
[工程侧]  scripts/（verify world、上下文与等待预算、文档检查）· oxlint-plugin-teamai（lint 门禁，检查 src/ 与 packages/）
```

## 组件关系矩阵

| 组件 A | 组件 B | 关系类型 | 通信方式 |
|--------|--------|----------|----------|
| CLI（`src/cli.ts`） | pull 交付（`src/pull.ts`） | 调用 | 进程内函数调用 |
| CLI 功能命令 | 工作流引擎（`src/workflow/`） | 启动 | `runShortcut` 函数调用，使用 `workflows.driver` 指定的驱动器 |
| 工作流引擎 | 驱动器（`drivers/`） | 委托 | 驱动器接口；只有驱动器能启动 AI 工具 |
| 驱动器 | AI 工具 CLI | 启动 | 子进程（spawn） |
| 工作流 `workflow:` 步骤 | 另一个工作流 | 组合 | 嵌套运行，通过输入与输出传递数据 |
| `answer` / `prompt` 步骤 | 评分器（`scorers/`） | 判定 | `teamai-score` 运行评分器，不直接调用 AI |
| pull | 命名空间解析（`namespace-resolver.ts`） | 依赖 | 函数调用，按默认层、团队根、命名空间合并同名资源 |
| pull | 仓库访问层（`src/providers/`） | 依赖 | git 命令或 HTTP API，按 git / http / self 模式读取团队仓库 |
| pull | 工具适配层（`packages/`） | 调用 | 适配接口，按各工具格式生成文件 |
| 工具适配层 | 工具配置目录 | 写入 | 文件系统写入，user 或 workspace 作用域 |
| pull | 交付账本（`delivery-ledger.ts`） | 写入 | 账本文件，供后续 pull 与 `uninstall` 反向删除 |
| Hook 事件 | hook 分发（`hook-dispatch.ts`） | 触发 | 工具调用 hook 命令，经 stdin/stdout 交换数据；慢路径在 hook 返回后执行 |
| hook 分发 | 观测存储（`agent-observation.ts`、`session-collector.ts`） | 写入 | 文件系统写入 |
| Web 面板（`src/dashboard/`） | 数据采集（`dashboard-collector.ts`） | 读取 | 进程内函数调用，经 HTTP 返回给页面 |
| 代码知识抽取（`codebase-extract.ts`） | wiki 引擎（`src/wiki-engine/`） | 生成 | 文件写入，结果为搜索索引与 wiki |
| `runtime-tools` | 工作流步骤 | 被调用 | 工作流执行时的函数调用 |
| `scripts/` verify world | CLI 与 packages | 验证 | 在沙箱中启动 CLI，检查是否泄漏到真实 HOME 或当前检出目录 |
| `scripts/` 预算工具 | hook 与 pull 的等待进程 | 度量 | 统计进程数，输出预算报告 |
| `oxlint-plugin-teamai` | `src/`、`packages/` | 静态检查 | oxlint 插件规则，在 lint 阶段拦截问题（如 `teamai/launch-through-workflows`） |

## 核心链路

### 链路 1：`teamai pull` 资源交付

1. **入口**：`teamai pull`（`src/cli.ts` → `src/pull.ts`）。
2. **读取团队仓库**：仓库访问层按 git、http 或 self 模式取得团队仓库的 checkout（`src/providers/`、`src/clone.ts`）。
3. **分层解析**：`namespace-resolver.ts` 对每个资源按 teamai 默认层、团队根、命名空间的顺序解析，后者覆盖前者（`src/resource-namespaces.ts`）。
4. **工具适配**：`tools.ts` 中的 `TOOLS` 表与 `packages/<tool>` 按各工具的格式约定，把资源生成为该工具需要的文件。
5. **落盘与记账**：写入工具配置目录，并在 `delivery-ledger.ts` 中记录每一份交付文件。后续 pull 与 `teamai uninstall` 都依据账本删除，不做无记录的删除。
6. **后置处理**：`post-pull.ts` 与 git exclude 等步骤在 pull 结束后执行，不阻塞 agent 的后续工作。

### 链路 2：功能命令 → 工作流 → 驱动器 → AI → 评分

1. **入口**：功能命令（如 `teamai codebase`、`teamai import-from-mr`、评分相关命令）经 `workflow-commands.ts` 调用 `runShortcut`。命令只是快捷方式，实际工作由工作流完成。
2. **选择工作流**：团队的 `workflows/<name>` 替换 `default-workflows.ts` 中同名的默认工作流。`parse.ts` 用 zod 校验 YAML，`expression.ts` 负责求值。
3. **逐步执行**：`engine.ts` 顺序执行步骤。`workflow:` 步骤嵌套运行另一个工作流，并通过输入与输出传递数据。
4. **启动 AI**：`answer` 或 `prompt` 步骤交给驱动器（`workflows.driver`，未设置时为 local），由驱动器启动 AI 工具。lint 规则 `teamai/launch-through-workflows` 禁止在 `src/workflow/` 之外导入启动器。
5. **判定**：需要判断 AI 产出质量时，`teamai-score` 运行 `scorers/<name>.md`，而不是直接调用 AI。
6. **记录**：运行结果由 `records.ts` 写入工作流运行记录，并按需写入 wiki、索引或 PR。

### 链路 3：Agent hook 观测

1. **入口**：工具在事件发生时调用 hook 命令。hook 配置由 pull 写入各工具的配置目录。
2. **快速分发**：`hook-command.ts` 与 `hook-dispatch.ts` 接收事件，`hook-fast-path.ts` 只处理必须同步完成的部分，保证 agent 等待时间最短。
3. **后台处理**：会话采集与观测（`session-collector.ts`、`agent-observation.ts`）在 hook 返回后执行，结果写入 `~/.teamai` 下的观测存储。
4. **展示**：`src/dashboard/` 的数据采集读取这些存储，通过本地 HTTP 页面展示。

## 技术栈

| 维度 | 技术 | 说明 |
|------|------|------|
| 语言与运行时 | TypeScript、Node.js 20+ | `npm run lint` 需要 Node ^20.19 或 >=22.12 |
| 构建与发布 | tsup（ESM）、npm 包 `teamai-cli` | `npm run build` 产出 CLI 包 |
| 单元测试 | Vitest | `npx vitest run`；Windows 使用 `vitest.windows.config.ts` 运行子集 |
| 端到端测试 | `npm run test:e2e` | 在真实 CLI 下运行 |
| 运行验证 | verify world（`npm run verify:world`） | 沙箱环境，隔离真实 HOME 与当前检出目录 |
| 输入校验 | zod | 在边界解析输入（工作流 YAML、外部格式等） |
| 静态检查 | oxlint、`oxlint-plugin-teamai` | 自定义 anti-slop 规则与 lint 门禁 |
| 代码解析 | web-tree-sitter | AST 代码知识抽取（`codebase-extract.ts`） |
| 工作流定义 | YAML（`workflows/<name>.yaml` 或 `WORKFLOW.yaml`） | 团队可通过同名文件替换默认工作流 |
| 仓库接入 | git 命令、GitHub、GitLab、CNB、GitCode、TGit 适配器 | 团队仓库支持 git、http、self 三种模式 |
| AI 工具适配 | `packages/` 中各工具的独立实现 | Claude Code、Codex、CodeBuddy、OpenCode、Cursor、Copilot 等 |
| Web 面板 | `src/dashboard/` | 由 `teamai dashboard` 启动的本地页面 |
| 文档生成 | `scripts/check-docs.mjs` | 命令参考、工具支持页由源码生成，并检查中英文一致性 |
| 工程度量 | `scripts/`（agent 上下文预算、agent 等待预算） | 在 CI 中与 main 比较，输出预算报告 |