# 核心业务场景序列图
<!-- search-anchor: 流程, 场景, 序列图, sequence, 业务流, 完整流程 -->

我对照源码核实了这 5 个场景都真实存在。调用链数据里的 `HookHandler`、`observerReads` 等条目是静态 import，不是业务流程，所以没有采用。

## 场景 1: 成员执行 `teamai pull`（资源解析与交付）

```mermaid
sequenceDiagram
    autonumber
    participant User as 成员
    participant CLI as src/index.ts pull
    participant Pull as src/pull.ts pull()
    participant Repo as src/providers 团队仓库
    participant NS as src/namespace-resolver.ts
    participant Ledger as src/resources/delivered-copies.ts
    participant Tool as packages/tool-* 工具适配
    participant Excl as src/git-exclude-delivered.ts
    participant Post as src/post-pull.ts

    User->>CLI: teamai pull
    CLI->>Pull: pull(options)
    Pull->>Repo: 拉取团队仓库（未变化时走快速路径）
    Repo-->>Pull: revision 与文件
    Pull->>NS: resolveDesiredSkills / Rules / Agents
    Note over NS: 默认层 → 团队根 → 活动命名空间
    NS-->>Pull: 每个资源的最终版本
    Pull->>Ledger: 读取上一次的交付账本
    Pull->>Tool: 按 TOOLS 表写入各工具目录
    Pull->>Ledger: 记录本次交付，移除不再交付的副本
    Pull->>Excl: syncDeliveredGitExclude
    Pull->>Post: runPostPull（scripts.postPull）
    Pull-->>CLI: PullOutcome
    CLI-->>User: 输出结果
```

层的优先顺序由 `namespace-resolver.ts` 固定，工具写入只经过 `TOOLS` 表。交付账本是之后 `pull` 和 `uninstall` 能撤销交付的唯一依据，所以每次写入都要同步记账。

## 场景 2: 功能命令启动工作流（shortcut → 本机驱动 → AI 步骤）

```mermaid
sequenceDiagram
    autonumber
    participant Cmd as 功能命令（如 teamai score）
    participant WC as src/workflow-commands.ts runShortcut
    participant Eng as src/workflow/engine.ts
    participant Store as src/workflow/store.ts
    participant Drv as src/workflow/drivers/local/local-driver.ts
    participant Step as src/workflow/steps/prompt.ts
    participant Launch as packages/runtime-tools 与 tool-*
    participant AI as AI 工具 CLI
    participant Rep as engine reportAttempt

    Cmd->>WC: runShortcut(workflow, inputs)
    WC->>WC: 拒绝嵌套启动，检查工作流是否就绪
    WC->>Eng: createRun / startRun
    Eng->>Store: 写入 run 状态（withRunLock）
    WC->>Drv: runLocalDriver(config, run, cwd)
    loop 直到 run 结束
        Drv->>Eng: leaseNext(runId, driver)
        Eng-->>Drv: 下一步的租约
        alt prompt 或 answer 步骤
            Drv->>Step: runPromptStep(lease)
            Step->>Launch: 选工具，载入 agent 与 model
            Launch->>AI: 启动 AI 工具 CLI
            AI-->>Launch: 输出与 transcript
            Launch-->>Step: 结果
            Step->>Rep: 提交 report
        else command 步骤
            Drv->>Drv: 执行命令
            Drv->>Rep: 提交 report
        end
        Rep->>Eng: 推进状态
    end
    Eng->>Store: finishRun 写结束状态
    WC-->>Cmd: envelope 或 exitCode
```

功能命令本身不调用 AI，只启动工作流；只有驱动器经 `steps/prompt.ts` 启动 AI 工具。这一条由 lint 规则 `teamai/launch-through-workflows` 守住。驱动器的 `leaseNext` 与 `reportAttempt` 是状态推进的唯一入口，中途失败或取消都会落到 run 的结束状态上。

## 场景 3: AI 工具触发 Hook 事件（前台与后台分发）

```mermaid
sequenceDiagram
    autonumber
    participant Tool as AI 工具（Claude Code 等）
    participant HDC as src/hook-dispatch-cli.ts hookDispatchCli
    participant D as src/hook-dispatch.ts createDispatcher
    participant H as src/hook-handlers.ts 各 handler
    participant BG as 分离的后台子进程
    participant Pull as src/pull.ts

    Tool->>HDC: hook-dispatch <event>，stdin 为 JSON
    HDC->>HDC: 读取 stdin，若由非 workflow 启动则直接退出
    HDC->>D: dispatch(event, matcher, stdin, tool, foreground)
    par 前台 handler
        D->>H: execute(stdin, tool, config)，带超时
        H-->>D: additionalContext 或 null
    end
    D-->>HDC: mergeHookOutputs
    HDC-->>Tool: stdout（Cursor 有 10000 字符上限）
    HDC->>BG: 派生后台 pass（bgOnly，如 session-capture）
    BG->>H: 后台 handler
    opt pull 处理器所在的事件
        H->>Pull: pull({ silent, prepareCheckout: once })
    end
```

Hook 进程只在 workflow 启动的会话里真正执行，其他会话直接返回，避免污染成员的会话。前台 handler 必须快速返回，因为 agent 会等待它；耗时工作（如 session-capture）放到后台子进程，这是 agent 等待预算的要求。

## 场景 4: 分享会话并评分（share-session → teamai-score 嵌套工作流）

```mermaid
sequenceDiagram
    autonumber
    participant Agent as AI 会话（/teamai-share-session）
    participant WF as workflows/teamai-share-session.yaml
    participant SS as src/session-share.ts
    participant Score as workflows/teamai-score.yaml（workflow 步骤）
    participant SV as src/score-verbs.ts
    participant Judge as prompt 步骤 judge
    participant Store as 标签存储 label 与 write

    Agent->>WF: 启动（invoke: ask）
    opt publish 为真
        WF->>SS: teamai session push --scrub
        SS-->>WF: 脱敏后已发布
    end
    WF->>Score: workflow teamai-score（subject, scorers, demand）
    Score->>SV: plan，按 scorer 分组
    SV-->>Score: groups
    loop 每个 group（for_each）
        Score->>SV: evidence，写入证据目录
        Score->>SV: stage check，ci，protected
        alt 确定性阶段未给出判定
            Score->>Judge: 读取 evidence 与 rubric 进行判定
            Judge-->>Score: 判定结果
        end
        Score->>SV: label 与 write
        SV->>Store: 写入标签，开启或关闭 mark
    end
    Score-->>WF: outputs（labels, written, evidence）
    Note over WF: continue_on_failure，超时 30m
```

评分不是直接调用 AI，而是通过 `teamai-score` 工作流的 `judge` 步骤完成；`share-session` 通过 `workflow:` 步骤嵌套复用它，符合“组合而非重复”的规则。确定性阶段（check、ci、protected）能先给出判定，只有它们未决时才会调用 judge，所以大部分分组不会真正触发 AI。

## 场景 5: `teamai uninstall`（交付的反向清理）

```mermaid
sequenceDiagram
    autonumber
    participant User as 成员
    participant UN as src/uninstall.ts uninstall()
    participant Cfg as autoDetectInit 配置读取
    participant Ledger as 交付账本 deliveredHashes
    participant Copies as src/resources/delivered-copies.ts
    participant Excl as src/git-exclude-delivered.ts
    participant Tool as 工具配置目录

    User->>UN: teamai uninstall [--force] [--agent]
    UN->>Cfg: 读取本机与团队配置
    alt 配置缺失或无效
        Cfg-->>UN: 无配置，只做残留清理
    end
    UN->>Ledger: 读取账本，列出 teamai 交付的副本
    loop 每个交付副本
        UN->>Copies: judgeRemoval，判断能否删除
        alt 能确认是 teamai 写入的副本
            Copies->>Tool: removeDelivered
        else 副本被改动或归属不明
            Copies-->>UN: reportKept，保留并报告
        end
    end
    UN->>Excl: 清除 exclude 中 teamai 的块
    UN->>Tool: 移除 teamai 的 hooks 与配置
    UN-->>User: 输出结果（含保留项）
```

卸载只能删除账本记录过的内容，无法确认归属的文件会保留并报告，而不是直接删除。这是“每个进入路径都要有出口”的规则在卸载路径上的体现：`pull` 写入的每一类内容，都要在这里有对应的删除逻辑。