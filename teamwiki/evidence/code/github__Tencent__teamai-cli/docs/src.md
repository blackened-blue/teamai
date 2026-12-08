# src 模块组件设计文档

## 🤖 AI 快速理解要点

| 项目 | 内容 |
|---|---|
| 核心职责 | 团队资源的解析、交付与同步；Hook 分发；仓库 provider 适配；知识索引与缓存管理 |
| 架构层级 | CLI 应用核心层，位于 `bin.ts`/`cli.ts` 之下，被 `scripts/` 调用 |
| 上游组件 | CLI 命令入口、各 AI 工具的 Hook 事件、Dashboard HTTP 请求 |
| 下游组件 | 各 provider（git/github/gitlab/cnb/gitcode/tgit）、workflow 引擎、wiki 引擎、本地文件系统 |
| 代码入口 | `src/hook-dispatch.ts`、`src/hook-handlers.ts`、`src/resources/index.ts`、`src/providers/registry.ts` |
| 核心机制 | 单次读 stdin 扇出 Handler；Promise.allSettled 隔离失败；缓存 GC 按 LRU |
| 数据流向 | 宿主 stdin → 分发器 → Handler → 合并输出 → 宿主 stdout；仓库 → 解析层 → 交付到各工具 |
| 技术栈 | TypeScript、Node 20+、zod、fs-extra、tsup（ESM）、Vitest |

## 架构设计

```
 AI 工具宿主 (Claude Code / Codex / CodeBuddy / OpenCode / Cursor / Hermes …)
        │ hook 事件 (stdin JSON)                      ▲ 合并后的 stdout / 上下文
        ▼                                            │
 ┌──────────────────────────────────────────────────────────────────┐
 │ Hook 分发层  hook-dispatch.ts / hook-handlers.ts                 │
 │   · 注册表 buildHandlerRegistry()  · 过滤 filterHandlersForConfig │
 │   · 前台并发（4.5s 超时）  · 后台脱离进程  · 输出合并与上下文限额 │
 └───────┬──────────────────────────────────────┬───────────────────┘
         │ 调用                                 │ 按 cwd 解析
         ▼                                      ▼
 ┌──────────────────────────┐        ┌────────────────────────────┐
 │ 资源层 resources/        │        │ 配置层 config.ts           │
 │ getHandler(type)         │        │ loadTeamConfig / 角色 /    │
 │ skills · rules · agents  │        │ 工具列表 / 语言            │
 │ hooks · mcp · env · docs │        └────────────────────────────┘
 │ workflows · wiki · …     │
 └───────┬──────────────────┘
         │ 三层解析：默认 → 团队根 → 命名空间
         ▼
 ┌──────────────────────────┐   ┌──────────────────────────────────┐
 │ 仓库 provider 层         │   │ 知识与索引层                     │
 │ providers/registry.ts    │   │ wiki-engine/ (AST · extractors · │
 │ git/github/gitlab/cnb/   │   │   code-graph · incremental)      │
 │ gitcode/tgit             │   │ utils/search-index.ts            │
 └───────┬──────────────────┘   │ utils/cache-index.ts (GC)        │
         │                      └──────────────────────────────────┘
         ▼
 ┌──────────────────────────┐   ┌──────────────────────────────────┐
 │ 工作流层 workflow/       │   │ 观测与面板 dashboard/            │
 │ 引擎 · drivers · runShortcut│ │ 只读 HTTP 视图，由 teamai dashboard │
 │ 唯一可调用 AI 工具的地方 │   │ 提供                             │
 └──────────────────────────┘   └──────────────────────────────────┘
```

### 核心子模块说明

| 子模块 | 文件 | 说明 |
|---|---|---|
| Hook 分发器 | `src/hook-dispatch.ts` | 定义 `HookHandler`、`HandlerRegistration`，`createDispatcher` 读一次 stdin 后扇出；`mergeHookOutputs` 合并兼容输出，并对 Cursor 的 10,000 字符上下文上限做让步处理 |
| Hook 处理器注册表 | `src/hook-handlers.ts` | 将 event+matcher 映射为具体 Handler，每个 Handler 是复用既有子命令的薄适配器；按 `gitOnly`（仅 git 源）与 `requiresConfig`（需要本地配置）过滤 |
| 超时预算 | `hook-handlers.ts` 内常量 | 前台统一 4.5s（`FOREGROUND_HOOK_TIMEOUT_MS`），因宿主约 10s 会杀掉 hook；后台 pull 为 120s（`PULL_TIMEOUT_MS`），投票推送 30s |
| 资源处理器 | `src/resources/` | 每种 `ResourceType` 一个 Handler（`SkillsHandler`、`RulesHandler`、`HooksHandler`、`McpHandler`、`WorkflowsHandler` 等）；其余类型由 `RepoResourceHandler` 承载；`getHandler` 保留具体类型 |
| 配置层 | `src/config.ts` | 读取团队配置与角色，处理旧版角色 `resolveLegacyRole`、工具列表 `teamToolIds`；损坏配置抛出 `UnreadableProjectConfigError` |
| 仓库 provider | `src/providers/` | `registry.ts` 按 URL 或远端名（`detectProvider`、`getProviderFromUrl`、`providerForRemote`）选择 provider；各 provider 各自抛出 `RepoNotFoundError` |
| 缓存索引 | `src/utils/cache-index.ts` | 持久化 `.cache-index.json`，提供 `loadCacheIndex`、`saveCacheIndex`、`touchCacheEntry`、`gcCache`、`getCacheStatus`；默认上限 5 GB，回收目标比例 0.8，过期 30 天 |
| 知识抽取 | `src/wiki-engine/code-knowledge/` | AST 与 extractors 抽取代码事实，`code-graph` 生成图，`code-incremental` 做增量；`TEAMAI_SKIP_AST` 可跳过 AST |
| Hermes 适配 | `src/hermes-config.ts` | 读写 Hermes 的 SOUL 规则、hook、allowlist 与插件开关，是 Hermes 宿主的专用配置桥 |
| 工作流层 | `src/workflow/` | 引擎与 drivers 是唯一启动 AI 工具的地方；功能命令通过 `runShortcut` 启动默认工作流 |

## 接口设计

| 接口名 | 方法 | 路径 | 说明 |
|---|---|---|---|
| Hook 分发入口 | CLI | `teamai hook-dispatch <event> [--matcher <m>]` | 宿主 hook 的统一入口，读一次 stdin 并扇出到注册的 Handler（`hook-dispatch.ts`） |
| `HookHandler.execute` | 函数 | `src/hook-dispatch.ts:38` | 入参 `(stdin, tool, config)`，返回输出、`null` 或 `{ outcome: 'skipped' }` |
| `HandlerRegistration` | 类型 | `src/hook-dispatch.ts:52`、`src/hook-handlers.ts:29` | 声明 event、matcher、超时、`background`、`gitOnly`、`requiresConfig`、`yieldsToContextLimit` |
| `buildHandlerRegistry` | 函数 | `src/hook-handlers.ts:1354` | 构建完整注册表 |
| `filterHandlersForConfig` | 函数 | `src/hook-handlers.ts:1472` | 按当前 config 与 repo 类型过滤 Handler |
| `mergeHookOutputs` | 函数 | `src/hook-dispatch.ts:136` | 合并多个 Handler 的输出，超限时丢弃可让步的上下文 |
| `getHandler` / `getAllHandlers` | 函数 | `src/resources/index.ts:36`、`:40` | 按资源类型取 Handler，或遍历全部 |
| `loadTeamConfig` | 函数 | `src/config.ts:309` | 加载团队配置，失败时抛 `TeamConfigNotFoundError` 等 |
| `teamToolIds` / `loadTeamAgentLanguage` | 函数 | `src/config.ts:335`、`:351` | 读取团队启用的工具与 Agent 语言 |
| `detectProvider` / `getProviderFromUrl` | 函数 | `src/providers/registry.ts:84`、`:220` | 解析仓库 URL 到 provider |
| `loadCacheIndex` / `saveCacheIndex` | 函数 | `src/utils/cache-index.ts:125`、`:157` | 读写缓存索引，未知字段保留写回 |
| `touchCacheEntry` | 函数 | `src/utils/cache-index.ts:250` | 更新条目的 `last_used` 与 `last_synced_sha` |
| `gcCache` / `getCacheStatus` | 函数 | `src/utils/cache-index.ts:303`、`:436` | 按 LRU 回收超限缓存；查询缓存状态 |
| Hermes 配置函数组 | 函数 | `src/hermes-config.ts:15` 起 | `upsertHermesHook`、`upsertSoulRules`、`enableHermesPlugin` 等，供 Hermes 适配器调用 |
| Dashboard | HTTP | `teamai dashboard` → `src/dashboard/http.ts` | 只读视图（运行、Token 成本、资源分布等） |

> 注：本模块以库函数为主，没有对外 REST 路由。"路径"列对 CLI 与 Dashboard 给出调用路径，对函数给出源码位置。

## 核心流程

### 流程一：Hook 事件处理（主要请求路径）

1. **接收事件**：宿主以 `teamai hook-dispatch <event> [--matcher <m>]` 调用，分发器一次性读取 stdin，并经 `HookStdinSchema` 解析为 JSON 对象（超大数字保留为可用值）。
2. **解析作用域**：由 `resolveHookCwd` 取得 hook 的工作目录，并据此解析 `LocalConfig`。若该目录未设置 teamai，或配置不可读，则 `config` 为 `null`。Handler 只从这里取作用域，不依赖进程 cwd。
3. **注册与过滤**：`buildHandlerRegistry()` 按 event+matcher 选出候选 Handler。`filterHandlersForConfig()` 去掉以下两类：`gitOnly` 且仓库为 HTTP 源的 Handler；`requiresConfig` 且 `config` 为 `null` 的 Handler。
4. **执行前台 Handler**：前台 Handler 并发运行，每个超时 4.5 秒（`TODOWRITE_HINT_TIMEOUT_MS` 为 2.5 秒）。`Promise.allSettled` 保证单个 Handler 崩溃或超时不影响其他 Handler。Handler 返回 `{ outcome: 'skipped' }` 时不产生宿主输出。
5. **处理 pull 类动作**：会话启动时的 pull 处理器先判断 config 是否存在。若没有 config 且 cwd 存在，则停止 pull，避免加载其他团队的配置（#784）。pull 的超时预算为 120 秒。
6. **分离后台 Handler**：标记 `background: true` 的 Handler（版本检查、投票同步、Dashboard 上报、本地 Agent 同步等）由 CLI 以脱离进程的方式运行，不被宿主等待。
7. **合并输出**：`mergeHookOutputs()` 合并兼容的结构化输出，保留并发提示。若合并结果超过宿主上下文上限（Cursor 为 10,000 字符），则先移除 `yieldsToContextLimit` 标记的上下文，再重新检查。
8. **返回宿主**：将合并结果写入 stdout，宿主将其注入会话。

### 流程二：资源交付（`teamai pull` 的资源侧）

1. `getAllHandlers()` 遍历每种资源类型的 Handler（skills、rules、agents、hooks、mcp、workflows、wiki 等）。
2. 每个 Handler 解析仓库中的资源，按三层合并：teamai 默认层 → 团队根目录层 → 当前命名空间层。
3. 通过 provider 层访问仓库（`getProviderFromUrl` 或 `providerForRemote` 选出对应 provider）。
4. 将解析后的资源交付到成员使用的每个工具中，各工具的差异由各自的 `TOOLS` 条目描述。
5. 更新缓存索引：`touchCacheEntry` 写入 `last_used` 与 `last_synced_sha`。

### 流程三：缓存回收（GC）

1. `loadCacheIndex()` 读取 `.cache-index.json`。文件超过 10 MB 或格式错误时，忽略损坏的条目，不抛出异常。
2. 访问缓存仓时，`touchCacheEntry()` 更新 `last_used`；容量大小由 `statDirSize()` 递归统计。
3. `gcCache()` 先回收超过 30 天未用的条目，再在总量超过上限（默认 5 GB，`TEAMAI_CACHE_MAX_BYTES` 可覆盖）时，按 `last_used` 从旧到新回收，直至降到上限的 0.8 倍。缓存根目录由 `TEAMAI_CACHE_DIR` 指定。
4. `saveCacheIndex()` 写回索引，保留未知字段。

### 流程四：工作流启动（功能命令的共同路径）

1. 功能命令调用 `runShortcut`，在 `workflows.driver` 指定的驱动上（未设置则为本地驱动）启动该功能的默认工作流 `workflows/<name>.yaml`。
2. 工作流中的 `answer` 或 `prompt` 步骤向 AI 工具提问。判断类工作交由 `scorers/<name>.md` 处理，由 `teamai-score` 执行。
3. 模块代码不直接调用 AI 工具。`teamai/launch-through-workflows` lint 规则会拒绝在 `src/workflow/` 之外导入启动器。