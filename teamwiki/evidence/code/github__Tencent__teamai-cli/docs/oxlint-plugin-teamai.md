# oxlint-plugin-teamai 组件设计文档

## 🤖 AI 快速理解要点

| 项目 | 内容 |
|---|---|
| 核心职责 | 提供仓库专属与通用的 oxlint 质量门禁规则 |
| 架构层级 | 工程质量门禁层（`npm run lint` 阶段） |
| 上游组件 | oxlint 与 `.oxlintrc.json`（jsPlugins 加载） |
| 下游组件 | 被检查的 `src/`、`packages/`、`scripts/` 源码 |
| 代码入口 | `oxlint-plugin-teamai/index.js` |
| 核心机制 | 规则注册表 + 共享的 import、路径、失败码工具 |
| 数据流向 | 源码 AST → 规则 `create(context)` → `context.report` |
| 技术栈 | JavaScript/TypeScript、oxlint 插件 API、@babel/parser、zod |

## 架构设计

```
 npm run lint（oxlint，读取 .oxlintrc.json 的 jsPlugins）
          │
          ▼
 ┌──────────────────────────────────────────────────────┐
 │ index.js  definePlugin({ rules })                    │
 │   注册 62 条规则 → teamai/<name>                     │
 │   ├─ rules/*.js            仓库专属规则 × 44         │
 │   └─ anti-slop/index.ts    通用规则 × 18             │
 │         （先 register() esbuild loader 再 import）   │
 └──────────────────────────────────────────────────────┘
          │ 规则依赖的共享层
          ▼
 ┌──────────────────────────────────────────────────────┐
 │ utils.js          路径/作用域/字面量/变量查找        │
 │ imports.js        importVisitors / importedName /    │
 │                   namesExport（import 语法统一入口） │
 │ failure-codes.js  失败码策略：解析源码字面量数组     │
 │ anti-slop/shared/ 类型别名解析、字典类型、作用域等   │
 └──────────────────────────────────────────────────────┘
          │ 检查
          ▼
 被检源码：src/、packages/、scripts/ 及其测试
```

### 核心子模块

- **入口与注册（`index.js`）**：把所有规则按 `teamai/<name>` 名字注册到 `definePlugin`。anti-slop 规则是 TypeScript，因此入口先挂载 `scripts/typescript-loader.mjs`，再动态 import `anti-slop/index.ts`。CI 的 Node 20 无法直接 import TypeScript，这一步不可省。
- **共享工具（`utils.js`）**：提供 `lintedPath`、`isOneOf`、`scopedFiles`、`sourcePath`、`stringLiteralValue`、`variableOf` 等，并导出 `FAMILY`、`PROCESS_STARTERS` 等常量。规则用它判断文件是否在作用范围内，以及识别变量定义。
- **import 语法层（`imports.js`）**：`importVisitors` 统一覆盖静态 import、`export … from`、`import x = require()`、`import()`、`require()` 和 `vi.mock`。`importedName` 解析导入名，`namesExport` 判断某个标识符或成员是否来自指定模块的指定导出。规则不各自重复实现这些语法判断。
- **失败码策略（`failure-codes.js`、`rules/workflow-failure-codes.js`）**：不 import 运行时代码，而是用 `@babel/parser` 解析 `src/workflow/failure-codes.ts` 等源文件中的字面量数组，生成 `KNOWN_FAILURE_CODES`。`PROTOCOL_STRING_CONSTANTS` 则从 `packages/runtime-protocol/src/protocol.ts` 读取字符串常量。源文件中的数组若不是字面量，规则直接抛错，让 lint 失败。
- **仓库专属规则（`rules/*.js`）**：每条规则约束一个具体的仓库不变量，例如 `home-env`（HOME 只能在指定文件读取）、`launch-through-workflows`（AI 工具只能经 workflow 启动）、`git-exit-code`、`worktree-removal`。每条规则有对应的 `*.test.ts`，用 `test/harness.ts` 的 `ruleHarness` 运行。
- **anti-slop 规则（`anti-slop/`）**：通用的类型与写法规则，例如 `no-unknown-parameters`、`no-reflect-apply`、`no-module-mocking`、`no-unsafe-dictionary-type`。`anti-slop/shared/` 放类型别名解析（`type-alias-resolution.ts`）、函数参数、作用域等共享逻辑。`dictionary-types.ts` 定义 `UnsafeDictionary`、`WideningTargetKind`、`WideningTarget` 等字典与宽化类型，供相关规则判定。`vendor/` 是上游引入的代码，`UPSTREAM.md` 记录来源。

## 接口设计

| 接口名 | 方法 | 路径 | 说明 |
|---|---|---|---|
| 插件入口 | `default export definePlugin({ meta, rules })` | `oxlint-plugin-teamai/index.js` | oxlint 通过 `.oxlintrc.json` 的 jsPlugins 加载，共 62 条规则 |
| 规则 | `create(context)` 返回访问器 | `teamai/<rule-name>` | 每条规则返回 AST 访问器；违规时 `context.report` |
| `importVisitors(visit, computed?)` | 返回各 import 语法的访问器 | `imports.js` | 统一的 import 语法入口；`computed` 处理模块名为计算值的情况 |
| `importedName(specifier)` | 返回导入名（`default` / `*` / 具名） | `imports.js` | 解析 import specifier |
| `namesExport(sourceCode, node, { modules, name })` | 返回 `boolean \| undefined` | `imports.js` | 判断节点是否指向某模块的某导出；无对应 import 时返回 `undefined` |
| `lintedPath(context)` | 返回 `/` 分隔的路径 | `utils.js` | 保证规则在 Windows 上也能做路径判断 |
| `isOneOf(context, files)` | 返回 `boolean` | `utils.js` | 判断当前文件是否为给定的仓库相对路径之一 |
| `scopedFiles` / `sourcePath` / `repositoryPath` | 返回路径 | `utils.js` | 计算规则作用范围与仓库内相对路径 |
| `variableOf(sourceCode, node, name)` | 返回变量定义 | `utils.js` | 查找标识符的定义，供 `namesExport` 等使用 |
| `FAMILY` / `PROCESS_STARTERS` | 常量（正则 / `Set`） | `utils.js` | 工具族目录模式；会启动进程的模块集合 |
| `KNOWN_FAILURE_CODES` | `Set<string>` | `failure-codes.js` | 由源码字面量数组解析得到的已知失败码 |
| `PROTOCOL_STRING_CONSTANTS` | `Map<string, string>` | `failure-codes.js` | runtime-protocol 导出的字符串常量名到值 |
| `antiSlopRules` | 规则对象 | `anti-slop/index.ts` | 18 条通用规则，以 `teamai/<name>` 注册 |
| `UnsafeDictionary` / `WideningTarget` 等类型 | TypeScript 类型 | `anti-slop/shared/dictionary-types.ts` | 字典与宽化判定的共享类型 |

> 说明：此前提取结果把 `LIMIT_FAILURES`、`JUDGE_FAILURES`、`CANCEL_FAILED` 归在 `failure-codes.js` 下。实际上它们定义在被解析的源文件中（`src/workflow/requirements.ts`、`src/scorers/label.ts`、`packages/runtime-protocol/src/protocol.ts`），本插件只读取它们，并不声明。

## 核心流程

以一次 `npm run lint` 为例：

1. **加载插件**：oxlint 读取 `.oxlintrc.json`，载入 `index.js`。入口先注册 TypeScript loader，再动态 import anti-slop 规则，最后返回 `definePlugin({ rules })`。
2. **读取失败码策略（仅规则加载时）**：`failure-codes.js` 用 Babel 解析 `src/workflow/failure-codes.ts` 和 `src/scorers/label.ts` 中的字面量数组，合并诊断码后得到 `KNOWN_FAILURE_CODES`。遇到非字面量条目会直接抛错，要求源文件保持字面量声明。
3. **逐文件分派**：oxlint 对每个被检文件调用各规则的 `create(context)`。
4. **作用范围判断**：规则先用 `lintedPath`、`sourcePath`、`scopedFiles` 判断文件是否在范围内。例如 `tool-registry` 只检查 `src/` 与 `scripts/` 下的非测试文件，其余文件直接返回空访问器 `{}`。
5. **import 语法归一**：需要关心依赖关系的规则调用 `importVisitors`，同一套语法覆盖各种 import 形式。需要判断某个标识符来自哪个模块时，调用 `namesExport`。它通过 `variableOf` 找到定义，只认 `ImportBinding`，找不到绑定时返回 `undefined`，由规则自行决定策略。
6. **类型判断（anti-slop）**：类型类规则通过 `type-alias-resolution.ts` 展开类型别名（含 `Record`、`Readonly`、`Partial` 等内置包装），再用 `dictionary-types.ts` 的分类判定是否为不安全的字典类型或宽化目标。
7. **报告**：违规时规则调用 `context.report`，oxlint 汇总输出，任一违规使 `npm run lint` 失败。
8. **验证规则本身**：每条规则的 `*.test.ts` 通过 `test/harness.ts` 的 `ruleHarness` 用正反例验证。`anti-slop.test.ts` 与 `import-cycles.test.ts` 检查规则集合和导入循环等整体约束。