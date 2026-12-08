# scripts 模块组件设计文档

## 🤖 AI 快速理解要点

| 维度 | 内容 |
|---|---|
| 核心职责 | 度量上下文与等待预算、校验生成文档、观测 verify 沙箱泄漏 |
| 架构层级 | 仓库工具层，不随 CLI 发布 |
| 上游组件 | src 的命令表与 TOOLS、packages/runtime-sandbox、packages/shared |
| 下游组件 | src（提取图显示 src 依赖本模块） |
| 代码入口 | scripts/verify.mjs、check-docs.mjs、agent-*-budget.mjs |
| 核心机制 | 从源码渲染产物并比对；计数进程与文件；沙箱环境比对只记名字 |
| 数据流向 | 源码与运行记录 → 度量或渲染 → JSON / Markdown / 文档文件 |
| 技术栈 | TypeScript（自定义 loader）、zod、Vitest、Node 20 |

## 架构设计

```
                       npm scripts / CI
                              │
  ┌───────────────────────────┼─────────────────────────────┐
  │                           │                             │
文档子系统                  预算子系统                    verify 子系统
check-docs ──► doc-checks/*  agent-context-budget         verify.mjs ─► verify/verify.ts
  │                          agent-wait-budget               ├ world / doctor / member / origin
  ├ commands-reference       │  (preload.cjs, trace2)        ├ ledger / cleanup / reap
  ├ tool-support             │                               └ observer（沙箱环境观测）
  ├ glossary-avoid           ▼                                       │
  └ command-table        verify/world（createWorld / runInWorld）◄───┘
  │                           │
  ▼                           ▼
src/ 命令表、TOOLS、默认资源    packages/runtime-sandbox、shared（journal、secrets、yaml）

model-prices（独立）：update-model-prices ─► LiteLLM 价格表 ─► src/token-usage/model-prices.json
```

### 核心子模块

**1. 文档子系统**
- `check-docs.ts`：入口。`CHECKS` 列出十项检查；`--write` 重新生成产物，`--only=<check>` 只跑一项。
- `doc-check.ts`：`check()` 包装每项检查。失败时打印检查名并把退出码置为 1。
- `doc-checks/`：各项检查的实现，如 `glossary-terms`、`anchors`、`readme-matrix`。
- `command-table.ts`：设置 `TEAMAI_COMMAND_TABLE_ONLY=1` 后导入 `src/index.js`，取得 commander 的 `program`，不执行命令动作。
- `commands-reference.ts`、`tool-support.ts`：分别由命令表和 `TOOLS`（`src/tools.ts`）渲染生成页。工具支持页有中英两份。
- `glossary-avoid.ts`：读取 `docs/dev/glossary.md` 中 `_Avoid_:` 行的引号词，作为禁用词表。

**2. 预算子系统**
- `agent-context-budget.ts`：按注入时机分三组统计字节数：常驻上下文、渐进披露、hook 事件。只报告，不失败。CI 输出相对 main 的变化。
- `agent-wait-budget.ts`：在 verify world 中统计 hook 与 pull 的进程数和写入文件数，分第一次与第二次运行。`waitedMs` 只展示，不比较。不变量被破坏时退出码为 1。
- `agent-wait-preload.cjs`：经 `NODE_OPTIONS=--require` 注入每个被测 Node 进程，记录进程、子进程与文件系统调用，并标记 hook 返回后才运行的部分。git 进程由 trace2 统计。

**3. verify 子系统**
- `verify.mjs` 先注册 `typescript-loader.mjs`，再导入 `verify/verify.ts`。动词包括 `world`、`doctor`、`origin`、`member`、`teamai`/`sh`、`ledger`、`cleanup`、`reap`、`dir`、`help`。
- `observer.ts`：在 world 的 HOME 内沙箱打开或关闭时加载。`OBSERVER_READS` 表决定观测哪些 provider：docker、podman、sbx、bwrap 观测；seatbelt 与 vercel 不观测。
- 观测时读取每个沙箱进程的环境，交给 `judgeSandboxEnv` 与 canary、secrets 比对。值只留在内存中，`observed.jsonl` 只写名字。
- 无法读取的沙箱标为 NOT OBSERVED，不会被剔除。
- `world.ts`：定义 `World` 类型与 `createWorld`、`runInWorld`、`worldHomes` 等，是预算与观测的共同基础。

**4. 模型价格**
- `model-prices.ts`：`catalogFromLiteLlm` 转换、`parseCatalog` 解析、`formatCatalog` 格式化、`describeCatalogChange` 描述变化。
- `update-model-prices.ts`：可选读取环境变量 `GITHUB_TOKEN`，刷新 `src/token-usage/model-prices.json`。

**设计约束**
- 产物只由源码生成，不手写。`check-docs --write` 是唯一的重写入口。
- 预算以计数为准，不以耗时为准。同一 hook 在不同机器上耗时不同，计数一致即视为未变。
- 观测只记名字。环境变量的值不落盘。

## 接口设计

| 接口名 | 方法 | 路径 | 说明 |
|---|---|---|---|
| check-docs | `node scripts/check-docs.mjs [--write] [--only=<check>]` | `scripts/check-docs.ts` | 校验文档一致性，`--write` 重新生成命令参考与工具支持页 |
| agent-context-budget | `node scripts/agent-context-budget.mjs [--compare <base.json>]` | `scripts/agent-context-budget.ts` | 输出上下文预算 JSON；带 `--compare` 时输出 Markdown 报告 |
| agent-wait-budget | `node scripts/agent-wait-budget.mjs [--compare <main.json> [<head.json>]] [--keep]` | `scripts/agent-wait-budget.ts` | 输出等待预算；不变量被破坏时退出码为 1；`--keep` 保留 world |
| verify | `npm run -s verify -- <verb>` | `scripts/verify/verify.ts` | 动词：world、doctor、origin、member、teamai、sh、ledger、cleanup、reap、dir、help |
| verify:world | `npm run verify:world` | `scripts/verify/world.ts` | 在隔离的 world 中运行真实 CLI |
| measureAgentContext | `measureAgentContext()` | `scripts/agent-context-budget.ts` | 返回三组字节数 |
| compareAgentContext | `compareAgentContext(head, base)` | `scripts/agent-context-budget.ts` | 返回 Markdown 报告；常驻文本增长时给出警告 |
| measureAgentWait | `measureAgentWait({ keep })` | `scripts/agent-wait-budget.ts` | 在 world 中测量两次运行的计数 |
| compareAgentWait | `compareAgentWait(head, base)` | `scripts/agent-wait-budget.ts` | 返回与 main 的比较报告 |
| startObserver | `startObserver(world, { pass, label, listed })` | `scripts/verify/observer.ts` | 开始观测命令期间的沙箱环境 |
| attemptsObserved | `attemptsObserved(world)` | `scripts/verify/observer.ts` | 返回已读取环境的 attempt 集合，或不可读原因 |
| observerReads | `observerReads(provider)` | `scripts/verify/observer.ts` | 判断观测器是否读取某 provider 的沙箱 |
| loadCommandTable | `loadCommandTable()` | `scripts/command-table.ts` | 加载真实 CLI 的命令表，不执行命令 |
| renderCommandsReference | `renderCommandsReference()` | `scripts/commands-reference.ts` | 由命令表渲染命令参考 |
| renderToolSupportPage | `renderToolSupportPage()` | `scripts/tool-support.ts` | 由 TOOLS 渲染工具支持页 |
| avoidSpellings | `avoidSpellings(root)` | `scripts/glossary-avoid.ts` | 返回 glossary 中的禁用词 |
| parseCatalog / formatCatalog | `parseCatalog()`、`formatCatalog()` | `scripts/model-prices.ts` | 解析与格式化模型价格目录 |
| describeCatalogChange | `describeCatalogChange()` | `scripts/model-prices.ts` | 描述价格目录的变化 |

## 核心流程

**流程一：文档一致性检查（check-docs）**
1. 解析参数：`--write` 决定写回还是只比对，`--only` 决定跑哪一项。
2. 调用 `loadCommandTable()` 取得真实命令表；读取 `TOOLS` 与 glossary。
3. 渲染命令参考与两份工具支持页（中英各一）。
4. `--write` 时写回文件；否则与磁盘内容比对，不一致即失败。
5. 依次执行 `CHECKS`，每项经 `check()` 包装。某项失败时打印检查名，退出码置为 1，其余检查继续执行。

**流程二：Agent 上下文预算**
1. `measureAgentContext()` 从源码读取默认规则、技能、智能体与 hook 文本的字节数。
2. 分三组输出：常驻、渐进披露、hook 事件。
3. 带 `--compare <base.json>` 时，`compareAgentContext` 生成与 main 的对比报告。
4. 常驻文本增长时，报告给出警告。CI 只展示结果，不因此失败。

**流程三：Agent 等待预算**
1. `createWorld()` 创建隔离 world，`runInWorld()` 执行 hook 或 pull，第一次运行。
2. preload 与 trace2 记录 Node 进程、git 进程、gh 调用、其他进程与文件写入，按 `waited` 与 `after` 分类。
3. 在同一 world 中执行第二次运行，同样记录。
4. 汇总两次计数，校验不变量。不变量被破坏时退出码为 1。
5. `--compare <main.json>` 输出与 main 的比较。`waitedMs` 只展示，不参与比较。

**流程四：沙箱环境观测（verify world）**
1. `target.ts` 在 world 的 HOME 中有沙箱打开或关闭时，加载 `startObserver`。
2. 观测器轮询 docker、podman、sbx、bwrap 等 provider，发现属于该 world 的沙箱。
3. 对每个沙箱执行读取命令，取得每个进程的环境变量。
4. `judgeSandboxEnv` 用 canary 与 secrets 比对环境，只把泄漏的变量名写入 `observed.jsonl` 与 `[verify] observed` 输出。
5. 无法读取的沙箱标为 NOT OBSERVED。`attemptsObserved` 读取记录，ledger 的 (f) 节据此报告哪些 attempt 未被观测。

**流程五：模型价格刷新**
1. `update-model-prices.ts` 读取 LiteLLM 价格表。可选使用环境变量 `GITHUB_TOKEN`。
2. `catalogFromLiteLlm` 转换为 teamai 的价格结构，`parseCatalog` 校验。
3. `describeCatalogChange` 输出与现有目录的差异。
4. `formatCatalog` 写入 `src/token-usage/model-prices.json`。