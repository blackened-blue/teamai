# packages 模块组件设计文档

## 🤖 AI 快速理解要点

| 项目 | 要点 |
|---|---|
| 核心职责 | 各 AI 工具的适配定义、工具启动、步骤运行时与协议 |
| 架构层级 | 基础库层（被 `src/` CLI 与 `scripts/` 依赖） |
| 上游组件 | `src/`（CLI、工作流引擎、launch-registry、tools.ts） |
| 下游组件 | `@teamai/shared`（公共工具函数） |
| 代码入口 | `packages/tool-definitions/src/registry.ts`、`packages/runtime-tools/src/index.ts`、`packages/tool-core/src/family.ts` |
| 核心机制 | 按工具分包的 `ToolFamily` 声明式注册表，加 StepRuntime 协议 |
| 数据流向 | 工作流 prompt 步骤 → StepRuntime → 工具启动 → 结果文件/会话 |
| 技术栈 | TypeScript（ESM）、zod、npm workspaces（`packages/*`）、Vitest |

## 架构设计

`packages/` 是 npm workspace（根 `package.json` 的 `workspaces: ["packages/*"]`），包名统一为 `@teamai/<name>`。它不是一个可独立发布的产物：多数包标注为 *bundled into teamai-cli*，测试支撑包（`tool-testing`、`runtime-testing`）只在测试中使用。

```
                       ┌──────────────────────── src/ (teamai-cli) ────────────────────────┐
                       │  tools.ts (TOOL_IDS)   launch-registry.ts   workflow/ 驱动      │
                       └───────┬───────────────────────┬────────────────────────┬─────────┘
                               │ BUILT_IN_TOOLS        │ LAUNCH_ADAPTERS        │ toolsStepRuntime()
                               ▼                       ▼                        ▼
 ┌─────────────────────────────────────────┐  ┌───────────────────┐  ┌──────────────────────────────┐
 │ tool-definitions  (BUILT_IN_TOOLS,      │  │ tool-launch       │  │ runtime-tools                │
 │                    SIGN_INS, stepLaunchOf)│ │ run-step / call / │◄─┤ (StepRuntime: init/open/     │
 └───────────────┬─────────────────────────┘  │ confined launch   │  │  prompt/exec/cancel/...)     │
                 │ family 聚合               └─────────┬─────────┘  └──────────────┬───────────────┘
                 ▼                                     │ 结果/用量解析              │
 ┌─────────────────────────────────────────┐           ▼                           ▼
 │ tool-<vendor> × 18（claude, codex, ...）│   ┌───────────────────┐   ┌──────────────────────────┐
 │ family = { tools, launch, platforms,    │──►│ tool-core         │   │ runtime-protocol         │
 │            tokens, detect }             │   │ ToolFamily 契约、  │   │ 协议 1 类型与 zod schema  │
 └─────────────────────────────────────────┘   │ registry、stdout  │   └──────────────────────────┘
                                               └───────────────────┘
 ┌──────────────────────────┐   ┌────────────────────────────────────────────────────────────┐
 │ provider-core            │   │ runtime-kit（每个 runtime 子进程的请求循环与 op 账本，   │
 │ 源码托管 provider 注册表    │   │ 不被 teamai-cli 导入）  + runtime-paseo/t3/sandbox      │
 └──────────────────────────┘   └────────────────────────────────────────────────────────────┘
 ┌──────────────────────────┐   ┌────────────────────────────────────────────────────────────┐
 │ shared（进程、JSON、文件、 │   │ 测试支撑：tool-testing（conformance）、runtime-testing     │
 │ 脱敏、日志等通用helper）  │   │ （不打包进 CLI）                                          │
 └──────────────────────────┘   └────────────────────────────────────────────────────────────┘
```

### 核心子模块

| 子模块 | 职责 | 关键导出 |
|---|---|---|
| `tool-core` | 工具契约：`ToolDescriptor`（home、skills、rules、blocks、agents、mcp、hooks 等交付形态）、`ToolFamily`、registry、启动契约、stdout/token 解析、版本探测 | `ToolFamily`、`makeToolRegistry`、`ToolInstance`、`StepLaunch`/`CallLaunch`、`toolStdout`、`tokenMeter` |
| `tool-<vendor>`（18 个） | 每个厂商（或变体）的声明：`definitions.ts`（descriptor）、`launch.ts`（启动档案）、`sessions.ts`（会话平台）、`detect.ts`（版本探测）、`facts.ts`（只含数据的入口） | 各包 `index.ts` 导出 `family` |
| `tool-definitions` | 聚合全部内置 family，是应用读取工具的唯一入口 | `BUILT_IN_TOOLS`、`SIGN_INS`、`stepLaunchOf(id)`、`BUILT_IN_FACTS` |
| `tool-launch` | 按 launch 档案启动工具：限额（timeout/idle/budget/max_turns）、结果文件、stdout 报告；只通过调用方给的端口启动进程，自己不 spawn | `run-step-launch`、`call-launch`、`confined-launch` |
| `runtime-protocol` | 协议 1：stdio JSON 行格式、zod schema、`StepRuntime` 接口、runtime 状态目录 | `StepRuntime`、`RuntimeRequestSchema`、`RUNTIME_PROTOCOL` |
| `runtime-tools` | 进程内的 `tools` 运行时：prompt 步骤在本机、成员自己的 home 中启动工具 | `toolsStepRuntime(deps)`、子路径 `./answer`、`./confined`、`./headless` |
| `runtime-kit` | 外部 runtime 子进程的请求循环、每个 op 只结束一次的账本 | `serve`、`ledger`、`journal`、`repository` |
| `runtime-paseo` / `-t3` / `-sandbox` | 各自独立的可执行 runtime，通过协议 1 接入 | 各自 `src/` 入口，不被 CLI 导入 |
| `provider-core` | 源码托管 provider（github/gitlab/git）的契约与注册表 | `makeProviderRegistry` |
| `shared` | 与具体领域无关的 helper：脱敏、JSON/YAML、进程组、可执行文件查找、受限文件读取 | 被 `src/` 引用约 966 次 |
| `tool-testing` / `runtime-testing` | 每个 family 都要跑的一致性测试套件、录制回放；runtime 的测试连接 | `describeFamily`、`fixtureText` |

## 接口设计

| 接口名 | 方法 / 形式 | 路径（导入） | 说明 |
|---|---|---|---|
| `ToolFamily` | 对象契约 `{ tools, launch, platforms, tokens, detect }` | `@teamai/tool-core/family` | 每个厂商包须以 `as const satisfies ToolFamily` 导出 `family` |
| `BUILT_IN_TOOLS` | 常量表（键为 family 名） | `@teamai/tool-definitions` | 应用读取内置工具的唯一入口 |
| `stepLaunchOf` | `(id: string) => StepLaunch \| undefined` | `@teamai/tool-definitions` | 按启动适配器 id 取步骤档案，供不读应用注册表的 runtime 使用 |
| `makeToolRegistry` | `(tools, instances?, hostsInstances?) => ToolRegistry` | `@teamai/tool-core/registry` | 提供 `toolOf`、`sessionPlatformsOf`、`sessionPlatformOwner` 等查询 |
| `toolsStepRuntime` | `(deps: ToolsRuntimeDeps) => ToolsStepRuntime` | `@teamai/runtime-tools` | 进程内 `tools` 运行时，实现 `StepRuntime` |
| `StepRuntime.init` | `init({ options, mode, credentials, instances, homeEnv, checkout })` | `@teamai/runtime-protocol/step-runtime` | 校验选项，返回 `can`；带未知选项则失败 `bad_option` |
| `StepRuntime.open` | `open(request, onAccepted)` | 同上 | 开启 attempt 的位置，先回调 handle 以便持久化 |
| `StepRuntime.prompt` | `prompt(request, events)` | 同上 | 运行 prompt 步骤；`tools` 运行时拒绝 answer 租约 |
| `StepRuntime.exec` | `exec(request, events, kind)` | 同上 | `tools` 运行时不执行命令，返回 `exec_unsupported` |
| `cancel` / `reattach` / `close` / `collect` / `dispose` | 由 `toolsStepRuntime` 实现 | `@teamai/runtime-tools` | 取消运行中的 op；按 handle 查询 `alive` 或 `gone`；关闭并清理记录 |
| `StepLauncher` | `run` / `runInteractive` | `@teamai/runtime-tools`（`step.js`） | 启动一次工具步骤，可由测试替换 |
| `serve` | 按行读取请求，分派给各 handler | `@teamai/runtime-kit` | 外部 runtime 子进程的入口循环 |
| `describeFamily` | `(name, family, recordings)` | `@teamai/tool-testing/conformance` | 对每个 family 运行一致性测试 |

## 核心流程

以下以"工作流的 prompt 步骤在 `tools` 运行时中执行"为主线，说明请求如何穿过各包。

1. **组装运行时**：`src/` 在启动时调用 `toolsStepRuntime({ can, launch, launcher? })`。若未传入 `launcher`，则用 `stepLauncher(deps.launch)` 生成默认启动器。
2. **初始化（`init`）**：`src/` 发送 `init`。运行时检查 `options` 为空，否则返回 `bad_option`；返回 `{ ok: true, can, launchesAgents: true }`。`can` 只包含引擎为本次运行找到的工具。
3. **打开位置（`open`）**：以 `run/attempt` 为键生成 handle（`tools-<run>-<attempt>`），先调用 `onAccepted(handle)` 让调用方持久化，再返回 `{ kind: 'ready', handle }`。
4. **提交 prompt（`prompt`）**：
   1. 若 `ended` 或 `running` 中已有该 op，直接返回已保留的结果（幂等）。
   2. 若租约带 `answer`，返回 `runtime_protocol` 失败，因为应答由宿主命令槽完成。
   3. 创建 `AbortController`，由 `leaseRun` 合并环境变量：`process.env` ← `request.env` ← `request.credentials`，并删除 `request.unset` 中的名字。
   4. 调用 `launcher.runInteractive` 或 `launcher.run`。启动抛出异常时，结果变为 `tool_failed`，而不是悬挂在 `running` 中。
   5. 登记到 `running`，回调 `onAccepted`，等待结果。
5. **映射结果（`promptEnd`）**：
   - 已被取消 → `cancelled`。
   - 进程未启动 → `failed`，沿用启动失败原因。
   - 退出码非 0 且未被限额停止 → `failed`。
   - 没有会话 id → `failed`。
   - 其他情况 → `finished`，携带会话、结果、用量、模型和费用；若被 `budget` 或 `timeout` 停止，则记录 `stopped`。
6. **结束与保留**：完成后从 `running` 移入 `ended`。进程存活期间保留结果，因此重启后的 teamai 会对所有旧 handle 得到 `gone`。
7. **取消（`cancel`）**：对 `running` 中的 op 调用 `abort()` 并等待其结束。
8. **查询（`reattach`）**：handle 属于本进程时返回 `alive` 及其 op 状态列表，否则返回 `gone`。
9. **关闭（`close`）**：删除该 handle 对应的 `handles` 与 `ended` 记录。
10. **启动细节（`tool-launch`）**：`run-step-launch` 按 `StepLaunch` 档案拼装参数与限额，读取结果文件；若工具没写结果文件，则从 `tool-core/stdout` 的 `toolStdout` 解析输出，并用 `tokenMeter` 计算 token 用量。
11. **tool 的声明在哪里被消费**：每个 `tool-<vendor>` 的 `family` 经 `tool-definitions` 汇总为 `BUILT_IN_TOOLS`。`src/launch-registry.ts` 的 `LAUNCH_ADAPTERS` 从中取出各启动适配器；`src/tools.ts` 的 `TOOL_IDS` 列出全部工具。新增一个工具须同时更新这三处，类型检查会列出其他未决定的表。
12. **协议 1 的外部 runtime**：`runtime-kit` 的 `serve` 逐行读取请求，分派给各 handler。handler 抛错时，只对该请求回写失败；`ledger` 保证每个 op 只有一次结束。
13. **一致性验证**：每个 `tool-<vendor>` 的 `conformance.test.ts` 调用 `tool-testing` 的 `describeFamily`，用录制的 stdout 与版本输出回放，验证 descriptor、launch 与 token 解析。

## 参考

- `docs/dev/tool-launch.md`：启动工具的维护者说明（launch 只允许在 workflow 驱动中调用，由 `teamai/launch-through-workflows` 规则保证）。
- `docs/dev/workflow-engine.md`：工作流引擎与 StepRuntime 的关系。
- `oxlint-plugin-teamai/README.md`：`teamai/tool-facts` 与 `teamai/launch-through-workflows` 规则说明。