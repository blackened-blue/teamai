# Tool Adapters Internal Design
<!-- search-anchor: tool adapters, tool adapter, C9, TOOLS, TOOL_IDS, ToolDescriptor, tool-core, AgentAdapter, session adapter, launch adapter, session platform, token format, tool family, tool instance, BUILT_IN_FACTS -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli (`packages/tool-*`, plus `src/tools.ts`, `src/tool-registry.ts`, `src/launch-registry.ts`, `src/token-usage/`) | Architecture layer: L3 Adapters and execution | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.9 Tool Adapters](./teamai-cli-Technical-Architecture.md#49-tool-adapters)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Describes each of the 25 shipped tool ids as data (home, skills, rules, MCP, hooks, sessions, launch, tokens) and supplies per-family adapters that read, copy and launch their sessions. |
| **Architecture layer** | L3 Adapters and execution → tool descriptors, session readers and writers, launch profiles, token readers. |
| **Upstream components** | CLI core C1 (CALL, `src/launch-registry.ts:2` imports `./tool-registry.js`); Resource sync C2 (CALL, `descriptorOf`, `src/resources/agents.ts:16`); Workflow engine C3 (CALL, prompt and step launch); Dashboard C4 (CALL, `/api/sessions`, `/api/tokens`); Hooks C5 (CALL); Codebase knowledge C7 (CALL, `src/import-local.ts`); Sessions and scoring C8 (CALL, `src/session-flow/captures.ts:21` imports `../tool-registry.js`); Runtimes C10 (CALL, 5 `runtime-*` packages import `tool-core`, `tool-launch` or `tool-definitions`, e.g. `packages/runtime-tools/src/confined.ts:9`); Dev and verification C13 (CALL) |
| **Downstream components** | Shared utilities C12 (CALL, 101 import edges, `@teamai/shared`; edge counts from the K1 matrix, not re-derived); CLI core C1 (CALL, `src/tools.ts:5` type-imports `./launch-registry.js`); Sessions and scoring C8 (CALL, `src/tool-registry.ts:7` imports `./session-flow/adapters/platform-facts.js`); Resource sync C2 (CALL, dynamic import of `./pull.js` in `src/launch-context.ts:197` and `:211`) |
| **Code entry** | `src/tools.ts:67` `TOOLS` (descriptor table) → `src/tool-registry.ts:16` `REGISTRY = makeToolRegistry(...)` → `src/tool-registry.ts:117` `descriptorOf()`; family adapter `packages/tool-claude/src/index.ts:9` `family`; registry core `packages/tool-core/src/registry.ts:45` `makeToolRegistry()` |
| **Core mechanisms** | (1) One descriptor per tool, type-checked against `ToolDescriptor` (`src/tools.ts:93`, `packages/tool-core/src/definition.ts:416`); (2) each family's data loads from `./facts` on every command while adapters load on first use (`packages/tool-definitions/src/facts.ts:24` vs `packages/tool-definitions/src/registry.ts:26`); (3) session writes are JSONL written to a temp file and renamed into place (`packages/tool-core/src/sessions/fs.ts:238`) |
| **Mutual exclusion** | Copying a session into a target is serialised by a lock file: `copy_busy` with `lockPath` (`src/session-flow/agent-session.ts:332`, retry interval `COPY_LOCK_RETRY_MS` at `:291`). No other lock in the tool packages (no `lock` in non-test `packages/tool-*/src` files). |
| **Data flow** | Tool id → `TOOLS` descriptor → home directory (`src/tool-home.ts:308`) → resource delivery (C2). Session store (`src/locate.ts:1665` `sessionStoreDir`) → `AgentAdapter.readSession` (`packages/tool-core/src/sessions/base.ts:101`) → IR `Session` → dashboard (`src/dashboard.ts:538`). Token format name → `FORMATS` (`src/token-usage/index.ts:12`) → `readTokenUsage` (`:32`). Launch: `launchAdapterOf` (`src/launch-registry.ts:54`) → `runStepLaunch` (`packages/tool-launch/src/run-step-launch.ts:295`) → tool process. |
| **Tech stack** | TypeScript workspace packages `@teamai/tool-*`; zod for parsing (`packages/tool-core/src/launch.ts:1`); Node `fs` for session files; a SQLite reader `packages/tool-core/src/sessions/sqlite.ts`, imported by the agy, codebuddy, cursor, hermes and opencode families and by `packages/tool-core/src/formats/codex.ts:48` |
| **Scheduled tasks** | None. No `setInterval` in non-test files under `packages/tool-*/src` (grep). |

## 📋 Project Overview
1. Declares the tool id table: 25 ids, from `claude` to `agy` (`src/tools.ts:17`, `TOOL_IDS`). `ToolId` is derived from it (`src/tools.ts:46`).
2. Holds one descriptor per id in `TOOLS` (`src/tools.ts:67`). A descriptor names every channel teamai touches for that tool: home, skill load, rules, blocks, agents, MCP, hooks, sessions, launch, tokens, auto-compact and features (`packages/tool-core/src/definition.ts:416-478`).
3. Groups tools into 17 families, each a package `packages/tool-<family>/` (`packages/tool-definitions/src/registry.ts:26`, `BUILT_IN_TOOLS`). The 21 `tool-*` packages are these 17 families plus 4 infrastructure packages: `tool-core`, `tool-definitions`, `tool-launch`, `tool-testing` (directory listing of `packages/`).
4. Lets a team or member add an instance of a shipped tool with a `tools/<name>.yaml` file that names `extends:` (`packages/tool-core/src/instance.ts:4-7`, `INSTANCE_KEYS` at `:22`).
5. Reads sessions from each tool's store and writes copies into another tool's store, so a session can be moved between tools (`src/session-flow/agent-session.ts:492` `copy`).
6. Launches tools headless for workflow steps and calls: 14 launch adapters (`src/launch-registry.ts:13`), 5 of which run steps (`STEP_LAUNCH_ADAPTERS`, `src/tools.ts:52`).
7. Reads token usage with 7 named formats (`src/token-usage/index.ts:12`).

## 🏗️ Architecture Design

```
            +--------------------------- teamai-cli (CLI core, C1; resource sync, C2; workflow, C3) ---------------------------+
            |                                                                                                                  |
            |   src/tools.ts:67 TOOLS  ──►  src/tool-registry.ts:16 REGISTRY (makeToolRegistry)  ──►  descriptorOf / toolOf      |
            |        ▲                              │                                                                           |
            |        │ satisfies ToolDescriptor     ├──► src/tool-home.ts:308   home directory of a tool                        |
            |        │                              ├──► src/locate.ts:1665     sessionStoreDir (session store path)            |
            |        │                              ├──► src/launch-registry.ts:54 launchAdapterOf (launch profile)             |
            |        │                              └──► src/token-usage/index.ts:32 readTokenUsage (token format)             |
            +────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────+
                     │ families (facts + adapters)
   +─────────────────┴──────────────────────────────────────────────────────────────────────────────────────────────────────+
   | packages/tool-definitions/src/facts.ts:24  BUILT_IN_FACTS    (always loaded: tools, platform facts, version detectors)   |
   | packages/tool-definitions/src/registry.ts:26 BUILT_IN_TOOLS  (loaded where first used: launch, sessions, tokens)         |
   |   packages/tool-<family>/src/index.ts  export const family = { tools, launch, platforms, tokens, detect }                |
   |   17 families: claude codex qoder joycode pi codebuddy kiro trae zcode openclaw hermes dsh muse copilot opencode agy cursor |
   +─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────+
   | packages/tool-core: AgentAdapter (sessions/base.ts:69), SessionStore (sessions/platform.ts:13), LaunchAdapter (launch.ts:161)
   |                     writeJsonl (sessions/fs.ts:238), makeToolRegistry (registry.ts:45), ToolInstance (instance.ts)        |
   | packages/tool-launch: runStepLaunch (run-step-launch.ts:295), callLaunch (call-launch.ts:110), confinedArgs (confined-launch.ts:39)
   | packages/tool-testing: conformance harness and fake agent (conformance.ts, fake-agent.ts)                                |
   +─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────+
```

Core sub-modules and signatures:
- `makeToolRegistry<TTools, TPlatform, TInstance>(tools, instances, hostsInstances): ToolRegistry` (`packages/tool-core/src/registry.ts:45`). Lookups: `isToolId`, `definitionOf`, `toolOf`, `sessionPlatformsOf`, `sessionPlatformOwner`, `instancePlatform` (`registry.ts:19-43`).
- `src/tool-registry.ts` wraps it with teamai's table and instance list: `toolInstancesFor(purpose)` (`:54`), `descriptorOf` (`:117`), `isToolId` (`:119`), `sessionPlatformsOf` (`:170`), `channelsOf(tool)` (`:220`), `hookFormatOf(tool)` (`:322`), `mcpFormatOf(tool)` (`:327`).
- `abstract class AgentAdapter` (`packages/tool-core/src/sessions/base.ts:69`): `listConversations` (`:93`), `readSession(ref): Promise<Session>` (`:101`), `existingSessionId(sessionId, projectPath?)` (`:110`), `writeSession(session, projectPath?): Promise<string>` (`:121`), `deleteSession(sessionId, projectPath?): Promise<boolean>` (`:130`). Subagent reads: `readSubagents` (`packages/tool-core/src/sessions/base.ts:116`, default answers `unread`).
- `interface LaunchAdapter` (`packages/tool-core/src/launch.ts:161`); `opencodeMajorOf(printed: string): number` (`:35`), `ASSUMED_OPENCODE_MAJOR = 2` (`:29`).
- `runStepLaunch({ tool, input, start, canReattach, limits, signal, interactive, host })` (`packages/tool-launch/src/run-step-launch.ts:295`); `toolLauncher(start)` (`:123`).
- `readTokenUsage(format: TokenFormatId, source: TokenSource): Promise<TokenReading>` (`src/token-usage/index.ts:32`).
- `TokenSource` (`packages/tool-core/src/tokens.ts:59`) holds `transcriptPath`, one transcript file, or `storeDir` for a format that reads a platform's session store, such as OpenCode's database, together with `sessionId` and `settled`. `readTokenUsage` dispatches on the format and returns the reading only.
- Pricing is separate. `priceTokens` (`src/token-usage/pricing.ts:46`) uses a reported cost when the tool gives one, and returns `null` for a model the price catalog does not list (`pricing.ts:57`). Its callers are `src/dashboard-collector.ts:205` and `:250`.
- `detect` per family: `readVersion(detector, probe)` (`packages/tool-core/src/detect.ts:16`), `readPlistVersion(appPath)` (`:33`).

Family composition (the families' `index.ts` files):
- `packages/tool-claude/src/index.ts:9`: `{ tools, launch, platforms, tokens: { 'claude-jsonl': readClaudeJsonl }, detect }`.
- `packages/tool-cursor/src/index.ts:8`: `tokens: {}`, so Cursor reports no token format from its family.
- `packages/tool-dsh/src/index.ts:6` and `packages/tool-kiro/src/index.ts:6`: `launch: {}` or `platforms: {}` where the tool has no launch profile or session platform.

## 📊 Data Model
No database. The persisted shapes are the tool's own session files, which the adapters read and, for the writable platforms, write. The shape teamai holds in memory is the descriptor type:

```ts
// packages/tool-core/src/definition.ts:416-478 (fields of ToolDescriptor, comments omitted)
home: Home                       // :417 where the tool keeps its files (home.dir, home.rootVariable, home.moves)
skillLoad: SkillLoad             // :418
skills: SkillReads               // :419
rules: RulesChannels             // :437
blocks: BlocksChannels           // :440
agents: AgentsChannels           // :441
mcp: McpChannels<TIds['tool']>   // :442
hooks: HooksChannels             // :443
sessions: readonly [platform, ...] | 'none' | 'unknown'   // :449
launch: TIds['launch'] | 'none'  // :451
tokens: TIds['tokens'] | 'copilot-shutdown' | 'none' | 'unknown'   // :458
autoCompact: 'claude' | 'buddy' | 'codex' | 'dsh' | 'none'   // :460
features: ToolFeatures           // :478 (data only, read by scripts/tool-support.ts)
```

Session store shape (`packages/tool-core/src/sessions/platform.ts:13`): `{ in: 'tool-home', home, dir, root? }` | `{ in: 'xdg-data', child }` | `{ in: 'ide-history' }`. Platform facts (`platform.ts:23`) add `resume`, `thinking`, `images`, `nativeTools`, `idFormat`, `readOnly?`, `instanceSessions`.

Data flow diagram:
```
TOOLS descriptor ──► home dir ──► resource delivery (C2)
SessionStore ──► AgentAdapter.readSession ──► IR Session ──► dashboard /api/sessions (dashboard.ts:538)
IR Session ──► AgentAdapter.writeSession (target tool store, JSONL via writeJsonl) ──► copy result (agent-session.ts:367)
token format ──► readTokenUsage ──► dashboard /api/tokens (dashboard.ts:602)
```

## 🔌 Interface Design
Registry and lookups (called by C1, C2, C3, C4, C5, C7, C8, C10, C13):

| Name | Signature | Location |
|---|---|---|
| `TOOL_IDS` | readonly tuple of 25 ids | `src/tools.ts:17` |
| `TOOLS` | descriptor record, `satisfies Record<ToolId, ShippedDescriptor>` | `src/tools.ts:67`, `:93` |
| `descriptorOf` | `<T extends ToolId>(tool: T) => DescriptorOf<T>` | `src/tool-registry.ts:117` |
| `toolOf` | `(name: string) => ResolvedTool \| undefined`; an instance name wins, then a shipped id | `src/tool-registry.ts:69`; `packages/tool-core/src/registry.ts:93` |
| `sessionPlatformsOf` | `(tool: string) => readonly (SessionPlatform \| InstancePlatform)[]` | `src/tool-registry.ts:170` |
| `homeVariables` | `(tool: ToolId) => readonly string[]` | `src/tool-registry.ts:129` |
| `launchAdapterOf` | `<T extends LaunchedToolId>(tool: T) => LaunchAdapterOf<T>` | `src/launch-registry.ts:54` |
| `executableOf` | `(tool: LaunchOrderTool) => string` | `src/launch-registry.ts:59` |
| `sessionStoreDir` | session store directory for a platform | `src/locate.ts:1665` |
| `readTokenUsage` | `(format, source) => Promise<TokenReading>` | `src/token-usage/index.ts:32` |

Tool ids (`src/tools.ts:17-42`): claude, codex, codex-internal, claude-internal, tclaude, tcodex, cursor, copilot, joycode, qoder, qoder-cn, kiro, trae, trae-cn, zcode, omp, pi, codebuddy, openclaw, hermes, dsh, workbuddy, opencode, muse, agy.

Session platforms (`src/session-flow/adapters/platform-facts.ts:6`): 20 keys, from `claude-code` to `copilot`, including `codebuddy-ide` and `workbuddy`.

Error codes returned to callers:
- `tool_unsupported`: `packages/runtime-tools/src/step.ts:108`, when a step names a tool with no launch profile.
- `tool_unavailable`: `src/session-flow/agent-session.ts:358`, when the target platform cannot be written or probed (`ToolUnavailableError`, class at `packages/tool-core/src/sessions/base.ts:65`; code type at `src/session-flow/agent-session.ts:37`).
- `tool_unconfigured`: `src/workflow/steps/prompt.ts:120`, when a prompt step names no tool and none is configured (`launchToolFor`, `src/workflow/steps/prompt.ts:114`); the code is listed in `FAILURE_CODES` (`src/workflow/failure-codes.ts:14`).
- `copy_busy`: `src/session-flow/agent-session.ts:332`, when another copy holds the lock file.
- `write_failed`: `src/session-flow/agent-session.ts:377`, when `writeSession` throws; the partial copy is removed with `deleteSession` (`:372`).

## ⚙️ Core Flows

Session copy (`copy` at `src/session-flow/agent-session.ts:492`):
```mermaid
sequenceDiagram
    participant Caller
    participant Copy as copy (agent-session.ts:492)
    participant Lock as writeCopyOnce (agent-session.ts:304)
    participant Target as target AgentAdapter
    Caller->>Copy: from, to, scrub
    Copy->>Copy: adapterFor(from.platform, 'read') (source)
    Copy->>Copy: adapterFor(to.platform, 'write') (target)
    Copy->>Lock: writeCopyOnce(target, ...)
    Lock->>Lock: acquire lockPath; copy_busy after the retry budget (:332)
    Lock->>Target: existingCopyId (probe)
    alt copy already exists
        Lock-->>Caller: done, reused: true
    else
        Lock->>Target: writeSession(session, cwd) (:367)
        alt write throws
            Lock->>Target: deleteSession(targetId, cwd) (:372)
            Lock-->>Caller: failed, write_failed (:377)
        else
            Lock-->>Caller: done, reused: false
        end
    end
```
Steps: the source is read through `readSession` (`base.ts:101`); the target writes JSONL through `writeJsonl` (`packages/tool-core/src/sessions/fs.ts:238`), which writes a temp file and renames it (`fs.ts:249-250`) so a crash never leaves a truncated transcript. Hermes, Pi, Copilot, Muse and Agy throw from `writeSession` (see Common Issues), so a copy into them fails with the platform error.

Prompt step launch:
1. `runPromptStep` (`src/workflow/steps/prompt.ts:282`) calls `launchToolFor` (`src/workflow/steps/prompt.ts:114`).
2. `stepLauncher` (`packages/runtime-tools/src/step.ts:99`) resolves the tool through its `stepTool` dependency, which `src/workflow/runtimes/sources.ts` builds from `launchAdapterOf` (`src/launch-registry.ts:54`).
3. `runStepLaunch` (`packages/tool-launch/src/run-step-launch.ts:295`) starts the process through `toolLauncher` (`:123`) and reads its result file.

Token reading (dashboard): `/api/tokens` (`src/dashboard.ts:602`) → `readTokenUsage(format)` (`src/token-usage/index.ts:32`) → the format named by the descriptor's `tokens` field (`packages/tool-core/src/definition.ts:458`).

## 🔧 Configuration
| Item | Default | Description | Impact scope |
|---|---|---|---|
| `tools/<name>.yaml` keys | `schemaVersion, name, extends, command, home, paths` | Keys an instance file may set; any other key is refused at load (`packages/tool-core/src/instance.ts:22`) | One team or member's tool instance |
| `home.env` (instance) | none | Variable that moves the instance's home; must not name the variable the base reads (`src/tool-instances.ts:216`) | The instance only |
| `ASSUMED_OPENCODE_MAJOR` | `2` | OpenCode major assumed when `opencode --version` prints no version (`packages/tool-core/src/launch.ts:29`) | OpenCode launches on machines without a version line |
| `COPY_LOCK_RETRY_MS` | `100` | Retry interval while another copy holds the lock (`src/session-flow/agent-session.ts:291`) | Session copies |
| `INTERVENTION_SCAN_MAX_BYTES` | `50 * 1024 * 1024` | Limit on the bytes a token or intervention scan reads (`packages/tool-core/src/tokens.ts:101`) | Token and intervention reads |
| `LOGIN_TOOLS` | `['codex']` | Tools whose login a runtime may take (`src/workflow/runtimes/login.ts:33`) | Runtime credentials |
| `STEP_LAUNCH_ADAPTERS` | `claude, codex, opencode, codebuddy, agy` | Launch adapters that can run a workflow step (`src/tools.ts:52`) | Which tools a step may name |
| `autoCompact` (descriptor) | per tool | Settings format the team's auto-compact threshold is written in (`packages/tool-core/src/definition.ts:460`) | The tool's own settings file |

## 📈 Monitoring and Alerting
No metrics or alerts are emitted by the adapters. Their results surface through the dashboard routes `/api/sessions` (`src/dashboard.ts:538`) and `/api/tokens` (`src/dashboard.ts:602`).

## 🐛 Common Issues and Troubleshooting
- **A step names a tool that cannot launch.** `The local workflow tool "X" is not supported` (`packages/runtime-tools/src/step.ts:108`). Check that the tool's descriptor `launch` is not `'none'` and that its id is in `STEP_LAUNCH_ADAPTERS` (`src/tools.ts:52`).
- **A session copy into a read-only platform fails.** Hermes (`packages/tool-hermes/src/session-adapter.ts:266-267`), Copilot (`packages/tool-copilot/src/session-adapter.ts:218-219`), Muse (`packages/tool-muse/src/session-adapter.ts:255-256`) and Pi (`packages/tool-pi/src/session-adapter.ts:406-407`) throw `ToolUnavailableError` from `writeSession`; Agy throws `READ_ONLY` (`packages/tool-agy/src/session-adapter.ts:232-233`). The platform facts type has a `readOnly` flag (`packages/tool-core/src/sessions/platform.ts`); agy, copilot, hermes, muse and pi set it (`readOnly: true` in their `packages/tool-*/src/facts.ts`).
- **`copy_busy`.** Another copy of the same session holds the lock file. Wait for it, or remove a stale lock file named in the message (`src/session-flow/agent-session.ts:332`).
- **An instance file is refused.** Messages name the key: `home.env` naming the base's own variable (`src/tool-instances.ts:216`), or a user path outside `home.dir` (`src/tool-instances.ts:224`).
- **A tool id with no family.** `toolOf` returns undefined for a name that is neither an instance nor a shipped id (`packages/tool-core/src/registry.ts:93-101`).

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
