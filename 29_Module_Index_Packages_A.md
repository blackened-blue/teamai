# Module Index: Packages a-r (and tool-*, shared)
<!-- search-anchor: Module Index: Packages a-r (and tool-*, shared), src/facts.ts, src/definitions.ts, src/index.ts, src/launch.ts, src/sessions.ts, src/detect.ts, src/session-adapter.ts, src/testing/index.ts, journal.ts, testing/harness.ts, ToolReport, toolStdout, fakeAgent, runtime-t3, runtime-testing, runtime-tools, HOST_COMMANDS, bundleRuntime, StepRuntime, SYSTEM_BIN, OS_RELEASE, ToolFamilyFacts -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Source files in packages whose names start with a to r, and the tool packages. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope.** Non-test `.ts` files under `src/` of: `provider-core`, `runtime-kit`, `runtime-paseo`, `runtime-protocol`, `runtime-sandbox`, `shared`, and every `tool-*` package. Excluded: `*.test.ts`, `*.type-test.ts`, `__tests__/`, `node_modules/`, `dist/`. `testing/` helper folders are included because they are not test files. `runtime-t3`, `runtime-testing`, `runtime-tools` and the other s-z packages are out of scope (another agent).

**Scope note.** The brief's letter range (a through r) conflicts with its examples, which name `shared` (s) and `tool-*` (t). I followed the examples, so `shared` overlaps with the other agent's s-z range.

**Commit.** `56fabd9e8e7493efc140133ed095131e6ef26f8f`

**Files covered: 231** (provider-core 2, runtime-kit 8, runtime-paseo 25, runtime-protocol 3, runtime-sandbox 36, shared 15, tool-* 142).

Component key: C6 Git providers, C9 Tool adapters, C10 Runtimes, C12 Shared utilities. Citations point at the first main export, or at the entry call when a file exports nothing.

---

## provider-core (2 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `contract.ts` | Provider contract a git host implements: repo, pull request, CI status and merge types. | `Provider`, `PullRequestRecord`, `CiStatus` | C6 Git providers | `packages/provider-core/src/contract.ts:74` |
| `registry.ts` | Generic registry mapping provider ids to definitions and telling which ids may be the default. | `makeProviderRegistry`, `ProviderRegistry`, `ProviderDefinition` | C6 Git providers | `packages/provider-core/src/registry.ts:18` |

## runtime-kit (8 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `answering.ts` | Wraps a runtime's handlers to track ops still being answered, so each is answered once and in-flight work finishes before exit. | `answering`, `Answering` | C10 Runtimes | `packages/runtime-kit/src/answering.ts:21` |
| `journal.ts` | File-per-record store a runtime keeps across its own restarts, with a per-key hold for read-modify-write. | `recordStore`, `hold`, `RecordStore` | C10 Runtimes | `packages/runtime-kit/src/journal.ts:37` |
| `ledger.ts` | Op ledger counting each operation's single end, and recording cancels that arrive before the op runs. | `opLedger`, `OpLedger`, `OpEnd` | C10 Runtimes | `packages/runtime-kit/src/ledger.ts:89` |
| `outer.ts` | Handle for a place reached through an outer sandbox runtime; registers the tool on the attempt socket. | `registerThrough`, `OuterHandleSchema`, `registerLine` | C10 Runtimes | `packages/runtime-kit/src/outer.ts:83` |
| `places.ts` | Tracks work under way per place so a close waits for it, and late work after release records nothing. | `placeWork`, `PlaceWork` | C10 Runtimes | `packages/runtime-kit/src/places.ts:19` |
| `repository.ts` | Reduces a git remote URL to a host/path key so a wake finds a local checkout of the same repository. | `repositoryKey` | C10 Runtimes | `packages/runtime-kit/src/repository.ts:11` |
| `serve.ts` | Stdio request loop every step runtime runs: one request per line, dispatched to handlers, failures answered per request. | `serveRuntime`, `RuntimeHandlers`, `eachLine` | C10 Runtimes | `packages/runtime-kit/src/serve.ts:112` |
| `wake.ts` | Builds the first line a woken Codex member is given, so it runs teamai's command outside its sandbox. | `codexWakeLine` | C10 Runtimes | `packages/runtime-kit/src/wake.ts:12` |

## runtime-paseo (25 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/conversation.ts` | Life of one Paseo agent per prompt: created on a tool model, followed to its end, stopped on cancel. | `conversations`, `Launch`, `STOP_SETTLE_MS` | C10 Runtimes | `packages/runtime-paseo/src/conversation.ts:292` |
| `daemon/address.ts` | Finds the Paseo daemon's WebSocket address from config or env, and checks whether it is on this machine. | `daemonUrl`, `paseoHome`, `isOnThisMachine` | C10 Runtimes | `packages/runtime-paseo/src/daemon/address.ts:52` |
| `daemon/app-client.ts` | Unpacks the Paseo desktop app's bundled client from its app.asar so the runtime can load it. | `clientInApp` | C10 Runtimes | `packages/runtime-paseo/src/daemon/app-client.ts:143` |
| `daemon/client.ts` | Loads the `@getpaseo/client` of the member's installed Paseo, with a version floor check. | `loadClient`, `PaseoClient`, `atLeast` | C10 Runtimes | `packages/runtime-paseo/src/daemon/client.ts:165` |
| `daemon/connect.ts` | One WebSocket connection to a Paseo daemon: idempotent agent creation, mode choice, waiting for finish. | `connect`, `codexHomes`, `StepMode` | C10 Runtimes | `packages/runtime-paseo/src/daemon/connect.ts:387` |
| `daemon/host.ts` | Lists the other Paseo daemons saved as hosts and routes a connection to one through this daemon. | `routedHost`, `savedHosts`, `SavedHost` | C10 Runtimes | `packages/runtime-paseo/src/daemon/host.ts:39` |
| `daemon/sign-in.ts` | Checks whether a tool can run on the daemon's host, from Claude's diagnostic and Codex's login status. | `signInStep`, `codexLoginStatus`, `claudeHomeIn` | C10 Runtimes | `packages/runtime-paseo/src/daemon/sign-in.ts:50` |
| `host-commands.ts` | Declares the commands this runtime runs on the member's machine: the paseo CLI only. | `HOST_COMMANDS`, `PASEO_COMMAND` | C10 Runtimes | `packages/runtime-paseo/src/host-commands.ts:5` |
| `journal.ts` | Runtime's own state on the host across restarts (places, agents, prompts, conversations). | `journal`, `paseoKeyOf`, `resolvedDir` | C10 Runtimes | `packages/runtime-paseo/src/journal.ts:199` |
| `judge.ts` | Runs a judge as a confined prompt through a Paseo workspace that adopts the judge's directory. | `judging` | C10 Runtimes | `packages/runtime-paseo/src/judge.ts:32` |
| `main.ts` | Entry point `teamai-runtime-paseo`: serves runtime protocol 1 over stdio, stdout carries only protocol lines. | none (entry call) | C10 Runtimes | `packages/runtime-paseo/src/main.ts:23` |
| `offer.ts` | Decides which tools this daemon can run as steps and judges, from the providers it reports. | `offerOf`, `Offer`, `notOffered` | C10 Runtimes | `packages/runtime-paseo/src/offer.ts:92` |
| `options.ts` | Parses the runtime options (daemon url, Paseo mode per tool) a driver definition passes at init. | `parseOptions`, `PaseoOptions` | C10 Runtimes | `packages/runtime-paseo/src/options.ts:23` |
| `process-state.ts` | Per-process state between requests: daemon connected, its offers, and prompts and opens in flight. | `ProcessState`, `Following` | C10 Runtimes | `packages/runtime-paseo/src/process-state.ts:26` |
| `providers.ts` | Paseo's tool set (claude, codex, opencode) with each tool's confined mode and sandbox options. | `PASEO_TOOLS`, `CONFINED_MODES`, `isPaseoTool` | C10 Runtimes | `packages/runtime-paseo/src/providers.ts:35` |
| `runtime.ts` | Protocol dispatcher for the Paseo runtime: open, prompt, cancel, close and wake against the daemon. | `serve`, `Serving` | C10 Runtimes | `packages/runtime-paseo/src/runtime.ts:70` |
| `sandbox.ts` | Opens a Paseo place whose worktree runs through a sandbox, handing the outer handle to the daemon. | `openThrough`, `throughOf`, `handOver` | C10 Runtimes | `packages/runtime-paseo/src/sandbox.ts:39` |
| `testing/asar.ts` | Test helper that packs a fake Paseo app.asar archive and its CLI script. | `paseoApp`, `packAsar`, `clientClosure` | C10 Runtimes | `packages/runtime-paseo/src/testing/asar.ts:104` |
| `testing/attempt-socket.ts` | Test fake of the sandbox attempt socket that the inner runtime and wrapper talk to. | `serveAttemptSocket`, `writeFakeWrapper` | C10 Runtimes | `packages/runtime-paseo/src/testing/attempt-socket.ts:44` |
| `testing/fake-daemon.ts` | Fake Paseo daemon speaking the 0.14.0 WebSocket protocol, checked against Paseo's own schemas. | `startFakeDaemon`, `Behaviour` | C10 Runtimes | `packages/runtime-paseo/src/testing/fake-daemon.ts:328` |
| `testing/harness.ts` | Test harness that bundles and starts the runtime over stdio against the fake daemon. | `startRuntime`, `bundleRuntime`, `Runtime` | C10 Runtimes | `packages/runtime-paseo/src/testing/harness.ts:49` |
| `testing/suite.ts` | Shared test setup: one runtime suite per test file, each test with its own directory and daemon. | `useRuntimeSuite`, `restartDaemon`, `RUN` | C10 Runtimes | `packages/runtime-paseo/src/testing/suite.ts:154` |
| `usage.ts` | Reads a step's billed tokens from each tool's session transcript, since Paseo omits cache writes. | `sessionUsage`, `readsTokens` | C10 Runtimes | `packages/runtime-paseo/src/usage.ts:82` |
| `wake.ts` | Starts a woken agent on another machine's Paseo host with teamai's take-one-attempt prompt, then forgets it. | `wakes`, `END_OF_WAKE` | C10 Runtimes | `packages/runtime-paseo/src/wake.ts:48` |
| `workspace.ts` | Opens and tracks an attempt's Paseo workspace, adopting teamai's worktree or confined place. | `workspaces`, `ConfinedPlace` | C10 Runtimes | `packages/runtime-paseo/src/workspace.ts:19` |

## runtime-protocol (3 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `protocol.ts` | JSON-lines stdio protocol (version 1) between teamai and a step runtime, with its zod schemas and stdout bound. | `RUNTIME_PROTOCOL`, `OpIdSchema`, `boundedStdout` | C10 Runtimes | `packages/runtime-protocol/src/protocol.ts:85` |
| `state-root.ts` | Returns the folder under a member's `~/.teamai` where step runtimes keep their state. | `runtimeStateRoot` | C10 Runtimes | `packages/runtime-protocol/src/state-root.ts:7` |
| `step-runtime.ts` | The `StepRuntime` interface a runtime implements, with request and result types for init, open, exec, prompt and wake. | `StepRuntime`, `newOpId`, `isUnansweredFailure` | C10 Runtimes | `packages/runtime-protocol/src/step-runtime.ts:136` |

## runtime-sandbox (36 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `attempt-socket.ts` | Attempt socket the sandbox serves, over JSON lines, so an app's wrapper gets the tool's start grant. | `listen`, `askSocket`, `SocketRequestSchema` | C10 Runtimes | `packages/runtime-sandbox/src/attempt-socket.ts:128` |
| `bounded-tail.ts` | Keeps only the end of a streamed command output, capped in UTF-16 units. | `boundedTail`, `TAIL_CHARS` | C10 Runtimes | `packages/runtime-sandbox/src/bounded-tail.ts:21` |
| `deadline.ts` | Bounds how long a stop or close may wait before it is reported unconfirmed. | `by`, `BOUND_MS` | C10 Runtimes | `packages/runtime-sandbox/src/deadline.ts:13` |
| `exec.ts` | Runs each sandbox exec under teamai's op id, with journaled ends, cancel handling and credential setup. | `execOperations`, `givenCredentials`, `ExecOperations` | C10 Runtimes | `packages/runtime-sandbox/src/exec.ts:97` |
| `host-commands.ts` | Lists the host commands of each sandbox provider that runs on this machine. | `HOST_COMMANDS` | C10 Runtimes | `packages/runtime-sandbox/src/host-commands.ts:4` |
| `journal-root.ts` | Returns where the sandbox runtime keeps its journal under a member's home. | `sandboxJournalRoot` | C10 Runtimes | `packages/runtime-sandbox/src/journal-root.ts:8` |
| `journal.ts` | Journal of places, ops and known instances the sandbox runtime keeps across restarts. | `journal`, `PlaceRecord`, `ExecRecord` | C10 Runtimes | `packages/runtime-sandbox/src/journal.ts:91` |
| `judge.ts` | Runs a judge as a confined prompt in its own container, behind a filter that allows only the model host. | `judgeTool`, `JudgeLaunch`, `EVIDENCE_DIR` | C10 Runtimes | `packages/runtime-sandbox/src/judge.ts:190` |
| `loopback.ts` | Rewrites credential URLs pointing at this machine to the host name a sandbox gives it. | `onThisMachine`, `toAlias` | C10 Runtimes | `packages/runtime-sandbox/src/loopback.ts:41` |
| `main.ts` | Entry point `teamai-runtime-sandbox`: serves runtime protocol 1 over stdio. | none (entry call) | C10 Runtimes | `packages/runtime-sandbox/src/main.ts:85` |
| `options.ts` | Parses the sandbox runtime's options (provider, image, sbx agent, vercel settings) from a driver definition. | `CONTAINER_ENGINES`, `NATIVE_SANDBOXES`, `SandboxProviderName` | C10 Runtimes | `packages/runtime-sandbox/src/options.ts:35` |
| `outer.ts` | Serves the attempt sockets for places whose tool an app launches through the sandbox wrapper. | `attemptSockets` | C10 Runtimes | `packages/runtime-sandbox/src/outer.ts:22` |
| `prompt.ts` | Runs a prompt step's tool in the attempt's sandbox, including confined judge prompts. | `prompts` | C10 Runtimes | `packages/runtime-sandbox/src/prompt.ts:29` |
| `provider-commands.ts` | Names the executable each sandbox provider runs on this machine, in a module that loads nothing else. | `PROVIDER_COMMANDS` | C10 Runtimes | `packages/runtime-sandbox/src/provider-commands.ts:10` |
| `provider.ts` | The provider seam: what one sandbox technology implements (start, exec, stop, remove), plus shared helpers. | `Provider`, `unreachable`, `sandboxOf` | C10 Runtimes | `packages/runtime-sandbox/src/provider.ts:228` |
| `providers/bwrap.ts` | bwrap provider: runs each exec in Linux namespaces through bubblewrap. | `bwrap`, `argsOf` | C10 Runtimes | `packages/runtime-sandbox/src/providers/bwrap.ts:93` |
| `providers/cli.ts` | Shared base for bind-mount providers (docker, podman, sbx): runs their CLI and mounts the place view. | `WORKSPACES`, `LAUNCHABLE`, `commandsOf` | C10 Runtimes | `packages/runtime-sandbox/src/providers/cli.ts:19` |
| `providers/container.ts` | docker and podman provider: one long-lived container per attempt, exec'd into by teamai. | `containerProvider`, `IDLE`, `warmImagesSaved` | C10 Runtimes | `packages/runtime-sandbox/src/providers/container.ts:183` |
| `providers/native.ts` | Native sandbox runner for seatbelt and bwrap: each exec is a fresh sandboxed process on the host. | `NativeSandbox`, `Sandboxed`, `onPath` | C10 Runtimes | `packages/runtime-sandbox/src/providers/native.ts:32` |
| `providers/sbx.ts` | sbx (Docker Sandboxes) provider: one microVM per attempt, exec through sbx, with warm templates. | `sbxProvider`, `sbxNamesListed`, `warmTemplatesSaved` | C10 Runtimes | `packages/runtime-sandbox/src/providers/sbx.ts:132` |
| `providers/seatbelt.ts` | macOS seatbelt provider: each exec runs under sandbox-exec with a generated deny-by-default profile. | `seatbelt`, `profileOf`, `SeatbeltProfile` | C10 Runtimes | `packages/runtime-sandbox/src/providers/seatbelt.ts:196` |
| `providers/vercel-copy.ts` | Reads a hosted sandbox's tar archive and applies it to the host without following links. | `applyTar`, `readTar`, `fingerprintsOf` | C10 Runtimes | `packages/runtime-sandbox/src/providers/vercel-copy.ts:165` |
| `providers/vercel.ts` | Vercel Sandbox provider: a hosted sandbox per attempt, copied in and back out over the copy family. | `vercelProvider`, `VERCEL_AUTH`, `lifetimeOf` | C10 Runtimes | `packages/runtime-sandbox/src/providers/vercel.ts:153` |
| `runtime.ts` | Sandbox runtime's protocol dispatcher: places, execs, prompts and close, over the journal and a provider. | `serve`, `Ready`, `RuntimeDeps` | C10 Runtimes | `packages/runtime-sandbox/src/runtime.ts:123` |
| `sign-in.ts` | Decides whether a tool can sign in inside a sandbox, per provider, from the sign-in the member's runtime holds. | `SIGN_IN`, `isGivenSignIn`, `SignInProvider` | C10 Runtimes | `packages/runtime-sandbox/src/sign-in.ts:54` |
| `step.ts` | Launches a prompt step's tool inside the attempt's sandbox through the shared tool launcher. | `runStep`, `stepToolOf`, `sandboxProcess` | C10 Runtimes | `packages/runtime-sandbox/src/step.ts:203` |
| `sweep.ts` | Removes sandboxes left by earlier runtimes that the journal no longer records, without anything waiting on it. | `sweep` | C10 Runtimes | `packages/runtime-sandbox/src/sweep.ts:28` |
| `testing/harness.ts` | Test harness: bundles the runtime and lays out fake docker, podman and sbx engines on a PATH. | `bundleRuntimeWith`, `bundleRuntime`, `FakeEngine` | C10 Runtimes | `packages/runtime-sandbox/src/testing/harness.ts:36` |
| `testing/leaks.ts` | Test check that fails a sandbox test which leaves a process, container, state directory or hosted sandbox. | `expectNothingLeft`, `closeLeftovers`, `Scope` | C10 Runtimes | `packages/runtime-sandbox/src/testing/leaks.ts:92` |
| `testing/native-harness.ts` | Test host for native providers, with stand-in sandbox-exec, sw_vers and bwrap that record their argv. | `nativeHost`, `NativeHost`, `failStandIn` | C10 Runtimes | `packages/runtime-sandbox/src/testing/native-harness.ts:55` |
| `testing/process-provider.ts` | Test provider whose exec runs the process on this machine. | `processProvider` | C10 Runtimes | `packages/runtime-sandbox/src/testing/process-provider.ts:6` |
| `testing/this-machine.ts` | Test-bundle stand-in for `this-machine.ts`: answers as the platform and os-release file a test names. | `SYSTEM_BIN`, `PLATFORM`, `OS_RELEASE` | C10 Runtimes | `packages/runtime-sandbox/src/testing/this-machine.ts:6` |
| `testing/vercel-fake-sdk.ts` | Stand-in `@vercel/sandbox` SDK for tests, backed by a directory on this machine. | `Sandbox`, `Command`, `Snapshot` | C10 Runtimes | `packages/runtime-sandbox/src/testing/vercel-fake-sdk.ts:129` |
| `this-machine.ts` | The runtime's host-machine facts: system bin directory, platform and os-release file paths. | `SYSTEM_BIN`, `PLATFORM`, `OS_RELEASE` | C10 Runtimes | `packages/runtime-sandbox/src/this-machine.ts:8` |
| `warm.ts` | Builds and reuses a warm image (sbx template) with toolchain and package cache filled, keyed per plan. | `WarmPlan`, `WARM_REPOSITORY`, `removeLeftScratch` | C10 Runtimes | `packages/runtime-sandbox/src/warm.ts:66` |
| `wrapper.ts` | The `teamai-sandbox-<tool>` binary apps run in place of a tool; asks the attempt socket how to start it. | `toolExec`, `WrapperEnd` | C10 Runtimes | `packages/runtime-sandbox/src/wrapper.ts:76` |

## shared (15 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `cli-path.ts` | Resolves a CLI name to an absolute path Node can start on this platform, including Windows shims. | `resolveCliPath`, `pickWindowsCommand`, `isBareCommandName` | C12 Shared utilities | `packages/shared/src/cli-path.ts:132` |
| `debug-log.ts` | Appends debug, warn and error lines to `~/.teamai/debug.log` synchronously, with a size cap. | `writeToFile`, `MAX_LOG_BYTES`, `_setLogFilePath` | C12 Shared utilities | `packages/shared/src/debug-log.ts:89` |
| `entries-under.ts` | Lists every entry under a directory relative to it, without following links. | `entriesUnder` | C12 Shared utilities | `packages/shared/src/entries-under.ts:10` |
| `exec.ts` | Runs a child command with options and timeout; defines the injectable `CommandExecutor` type. | `execCommand`, `ExecOptions`, `ExecResult` | C12 Shared utilities | `packages/shared/src/exec.ts:35` |
| `fs-failure.ts` | Parses Node file system errors (code, path) and classifies missing or permission-denied. | `FsFailureSchema`, `isMissing`, `isPermissionDenied` | C12 Shared utilities | `packages/shared/src/fs-failure.ts:8` |
| `home.ts` | Resolves the user's home, rewriting MSYS/Git Bash homes to native Windows form, plus the install-home override. | `getUserHome`, `normalizeHomePath`, `useInstallHome` | C12 Shared utilities | `packages/shared/src/home.ts:42` |
| `json.ts` | JSON value schemas and types, plus an object parser that drops `__proto__` keys. | `JsonValueSchema`, `JsonObjectSchema`, `JsonObject` | C12 Shared utilities | `packages/shared/src/json.ts:4` |
| `log.ts` | Console logger with verbose, silent and stderr-only modes for CLI output. | `setVerbose`, `setSilent`, `setStderrOnly` | C12 Shared utilities | `packages/shared/src/log.ts:11` |
| `lookpath.ts` | Checks whether a command is on PATH by scanning directories (and PATHEXT on Windows), without a shell. | `findOnPath`, `isOnPath`, `pathDirs` | C12 Shared utilities | `packages/shared/src/lookpath.ts:103` |
| `process-group.ts` | Starts, identifies and signals process groups and attached commands; where teamai sends signals. | `stopGroup`, `signalPid`, `signalGroup` | C12 Shared utilities | `packages/shared/src/process-group.ts:564` |
| `redact.ts` | Best-effort scrubbing of git URL credentials and declared secrets from text before it is persisted or shared. | `redactGitCredentials`, `sanitizeGitUrl`, `MIN_ENV_VALUE_LENGTH` | C12 Shared utilities | `packages/shared/src/redact.ts:45` |
| `regular-file.ts` | Opens and reads a file without blocking on FIFOs; rejects pipes and devices, and refuses links only in `readRegularFileNoLink`. | `openRegularFile`, `readRegularFile`, `NotRegularFileError` | C12 Shared utilities | `packages/shared/src/regular-file.ts:52` |
| `timer.ts` | Longest delay a Node timer can take. | `MAX_TIMER_MS` | C12 Shared utilities | `packages/shared/src/timer.ts:2` |
| `type-of-service.ts` | Module augmentation for `Socket.setTypeOfService`, and a helper that ignores its refusal. | `ignoreTypeOfServiceRefusal` | C12 Shared utilities | `packages/shared/src/type-of-service.ts:19` |
| `yaml.ts` | Parses YAML into JSON values, keeping YAML 1.1 tags as written rather than converting them. | `parseYaml` | C12 Shared utilities | `packages/shared/src/yaml.ts:16` |

## tool-core (22 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definition.ts` | Types for a tool family's definition: MCP config formats, rule file formats and descriptor ids. | `McpFormat`, `RuleFormatId`, `DescriptorIds` | C9 Tool adapters | `packages/tool-core/src/definition.ts:4` |
| `src/detect.ts` | Version detector shape and reader: runs a version probe, or reads a macOS app bundle's Info.plist. | `readVersion`, `VersionDetector`, `VersionProbe` | C9 Tool adapters | `packages/tool-core/src/detect.ts:16` |
| `src/family.ts` | A tool family's declared facts (`ToolFamilyFacts`) and the full family type (`ToolFamily`). | `ToolFamily`, `ToolFamilyFacts` | C9 Tool adapters | `packages/tool-core/src/family.ts:25` |
| `src/formats/claude-code.ts` | Claude Code session adapter: reads and writes JSONL transcripts under `~/.claude/projects`. | `ClaudeCodeAdapter` | C9 Tool adapters | `packages/tool-core/src/formats/claude-code.ts:456` |
| `src/formats/claude-jsonl.ts` | Reads Claude-style transcript token usage from JSONL, summing per request and skipping synthetic models. | `readClaudeJsonl` | C9 Tool adapters | `packages/tool-core/src/formats/claude-jsonl.ts:57` |
| `src/formats/codex-rollout.ts` | Reads Codex rollout token usage, where cached input sits inside input tokens. | `readCodexRollout` | C9 Tool adapters | `packages/tool-core/src/formats/codex-rollout.ts:178` |
| `src/formats/codex.ts` | Codex session adapter: reads and writes rollout JSONL under `~/.codex/sessions`. | `CodexAdapter` | C9 Tool adapters | `packages/tool-core/src/formats/codex.ts:349` |
| `src/instance.ts` | A team or member tool instance layered over a shipped definition: its command, home and paths. | `ToolInstance`, `ToolInstanceHome`, `INSTANCE_KEYS` | C9 Tool adapters | `packages/tool-core/src/instance.ts:6` |
| `src/launch.ts` | Launch vocabulary: access levels for confined runs and the confinement guarantee levels. | `ACCESS_LEVELS`, `ConfinedAccess`, `CONFINED_LEVELS` | C9 Tool adapters | `packages/tool-core/src/launch.ts:7` |
| `src/registry.ts` | Registry types for resolving a tool: its session platforms and instances. | `ToolRegistry`, `RegisteredTool`, `ResolvedTool` | C9 Tool adapters | `packages/tool-core/src/registry.ts:19` |
| `src/reply.ts` | Extracts a schema-checked JSON reply from model text, from fenced blocks or the prose tail. | `extractReply` | C9 Tool adapters | `packages/tool-core/src/reply.ts:17` |
| `src/sessions/base.ts` | `AgentAdapter` abstract base and the `SessionMeta` shape every session adapter extends. | `AgentAdapter`, `SessionMeta`, `Subagent` | C9 Tool adapters | `packages/tool-core/src/sessions/base.ts:69` |
| `src/sessions/fs.ts` | Working-directory encoding per tool and JSONL read/write helpers. | `resolveRealCwd`, `claudeProjectDirName`, `encodeCwdClaude` | C9 Tool adapters | `packages/tool-core/src/sessions/fs.ts:32` |
| `src/sessions/ids.ts` | Derives the session id a target tool receives when teamai writes a session into it (sha256). | `deriveTargetSessionId`, `SessionIdFormat`, `deriveOpencodeMessageIds` | C9 Tool adapters | `packages/tool-core/src/sessions/ids.ts:39` |
| `src/sessions/ir.ts` | Canonical cross-platform session representation: text, thinking and tool-call blocks. | `TextBlock`, `ThinkingBlock`, `ToolCallBlock` | C9 Tool adapters | `packages/tool-core/src/sessions/ir.ts:22` |
| `src/sessions/platform.ts` | Facts for where a session platform keeps its sessions, and the `SessionHost` contract. | `SessionStore`, `SessionPlatformFacts`, `SessionHost` | C9 Tool adapters | `packages/tool-core/src/sessions/platform.ts:13` |
| `src/sessions/sqlite.ts` | Shared access to local index databases (Cursor, Codex, WorkBuddy) through a snapshot of the sqlite3 CLI. | `findSqlite3`, `snapshotSqlite` | C9 Tool adapters | `packages/tool-core/src/sessions/sqlite.ts:21` |
| `src/sessions/title.ts` | Cleans a session title from its first user message: drops injected text and masks secrets. | `cutTitle`, `maskCutSecret`, `isInjectedText` | C9 Tool adapters | `packages/tool-core/src/sessions/title.ts:16` |
| `src/stdout.ts` | Parses a tool's stdout into a `ToolReport` for its adapter (`toolStdout`): tokens, cost, the error, and whether the run stopped on a usage limit (`stoppedOnUsageLimit`). | `toolStdout`, `ToolReport`, `readToolMetadata` | C9 Tool adapters | `packages/tool-core/src/stdout.ts:491` |
| `src/step-usage.ts` | Maps a step's transcript format to its reader, reporting tokens as the tool's end-of-run usage does. | `StepUsage`, `StepTokenFormat`, `Unmeasured` | C9 Tool adapters | `packages/tool-core/src/step-usage.ts:28` |
| `src/tokens.ts` | Token usage breakdown for a session or user, summed per request and per Codex snapshot. | `TokenUsage`, `emptyTokenUsage`, `TokenSnapshotScope` | C9 Tool adapters | `packages/tool-core/src/tokens.ts:15` |
| `src/usage-limit.ts` | Detects from a tool's error text whether it stopped on its usage limit. | `isUsageLimitText` | C9 Tool adapters | `packages/tool-core/src/usage-limit.ts:10` |

## tool-definitions (2 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/facts.ts` | Every built-in family's facts (tools, session platforms and version detectors, no adapter), loaded by every command. | `BUILT_IN_FACTS` | C9 Tool adapters | `packages/tool-definitions/src/facts.ts:24` |
| `src/registry.ts` | The app's only way to read built-in tools: `BUILT_IN_TOOLS`, sign-ins and step launch lookup. | `BUILT_IN_TOOLS`, `SIGN_INS`, `stepLaunchOf` | C9 Tool adapters | `packages/tool-definitions/src/registry.ts:26` |

## tool-launch (4 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/call-launch.ts` | Runs a tool headlessly for one call (stdin, output, timeouts) and reports how it ended. | `callLaunch`, `runHeadless`, `CallEnd` | C9 Tool adapters | `packages/tool-launch/src/call-launch.ts:110` |
| `src/confined-launch.ts` | Builds confined run arguments and stdin for a tool, keeping only the common environment variables. | `confinedArgs`, `confinedVariables`, `confinedStdin` | C9 Tool adapters | `packages/tool-launch/src/confined-launch.ts:39` |
| `src/run-step-launch.ts` | Launches a workflow step's tool and reads its result file, with budget, timeout and turn limits. | `runStepLaunch`, `StepFamily`, `StepLaunchInput` | C9 Tool adapters | `packages/tool-launch/src/run-step-launch.ts:295` |
| `src/testing/launcher-conformance.ts` | Conformance tests every tool launcher must pass: event order and output chunks. | `toolLauncherConformance` | C9 Tool adapters | `packages/tool-launch/src/testing/launcher-conformance.ts:47` |

## tool-testing (4 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/conformance.ts` | Conformance suite for tool sessions: replays recorded transcripts and checks each family against them. | `describeFamily`, `RecordedCall`, `FamilyRecordings` | C9 Tool adapters | `packages/tool-testing/src/conformance.ts:214` |
| `src/fake-agent.ts` | Stand-in agent that answers or misbehaves on marker prompts (hang, fail) for tests. | `FAKE_AGENT_MARKERS`, `FakeAgentBehaviour`, `FakeAgentRecording` | C9 Tool adapters | `packages/tool-testing/src/fake-agent.ts:9` |
| `src/fake-cli.ts` | Writes a fake tool executable that prints fixed stdout and exits with a set code. | `fakeCli` | C9 Tool adapters | `packages/tool-testing/src/fake-cli.ts:10` |
| `src/replay-transcript.ts` | Replays a recorded session transcript into a tool's store under a target workspace and id. | `replayTranscript`, `ReplayTarget`, `RecordedTranscript` | C9 Tool adapters | `packages/tool-testing/src/replay-transcript.ts:40` |

## tool-agy (8 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/agy-transcript.ts` | Reads Antigravity (agy) transcript token usage; string counts on 1.4.8, cache reads inside input. | `readAgyTranscript` | C9 Tool adapters | `packages/tool-agy/src/agy-transcript.ts:30` |
| `src/definitions.ts` | agy tool definition: config root and project folders of the Antigravity CLI. | `tools` | C9 Tool adapters | `packages/tool-agy/src/definitions.ts:4` |
| `src/detect.ts` | Version detector for agy (`agy --version`, semver extracted). | `detect` | C9 Tool adapters | `packages/tool-agy/src/detect.ts:4` |
| `src/facts.ts` | agy family facts: tools, session platform and version detector, without the adapter. | `facts` | C9 Tool adapters | `packages/tool-agy/src/facts.ts:23` |
| `src/index.ts` | Antigravity family entry: tools, launch, platforms, token reader and detector. | `family` | C9 Tool adapters | `packages/tool-agy/src/index.ts:12` |
| `src/launch.ts` | agy headless launch profile; reads the stream-json `result` event and the turn's usage. | `launch` | C9 Tool adapters | `packages/tool-agy/src/launch.ts:34` |
| `src/session-adapter.ts` | Read-only session adapter for agy conversations and the Antigravity app's store. | `AgyAdapter`, `agyStoreRoots` | C9 Tool adapters | `packages/tool-agy/src/session-adapter.ts:81` |
| `src/sessions.ts` | agy session platforms: each platform's adapter on its store, from the facts. | `platforms` | C9 Tool adapters | `packages/tool-agy/src/sessions.ts:7` |

## tool-claude (7 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Claude Code and its internal builds (claude-internal, tclaude): home, command and instance settings. | `tools` | C9 Tool adapters | `packages/tool-claude/src/definitions.ts:4` |
| `src/detect.ts` | Version detector for each Claude build (`--version`, leading version read). | `detect` | C9 Tool adapters | `packages/tool-claude/src/detect.ts:4` |
| `src/facts.ts` | Claude builds' facts: tools, transcript platforms in each build's own home, and detectors. | `facts` | C9 Tool adapters | `packages/tool-claude/src/facts.ts:31` |
| `src/index.ts` | Claude family entry: tools, launch, platforms, the `claude-jsonl` token reader and detector. | `family` | C9 Tool adapters | `packages/tool-claude/src/index.ts:9` |
| `src/launch.ts` | Claude headless launch: `-p` with stream-json, bypassPermissions only when unattended. | `launch` | C9 Tool adapters | `packages/tool-claude/src/launch.ts:25` |
| `src/sessions.ts` | Claude builds' session platforms: their facts plus the Claude Code adapter on each store. | `platforms` | C9 Tool adapters | `packages/tool-claude/src/sessions.ts:15` |
| `src/testing/index.ts` | Fake `claude` for `fakeAgent`, replaying recorded real `-p` output. | `claudeFake` | C9 Tool adapters | `packages/tool-claude/src/testing/index.ts:13` |

## tool-codex (8 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/codex-desktop.ts` | Finds the Codex binaries the desktop app ships: macOS bundles, or Windows' most recent install. | `desktopCodexBinaries` | C9 Tool adapters | `packages/tool-codex/src/codex-desktop.ts:10` |
| `src/definitions.ts` | Codex and its internal builds (codex-internal, tcodex): home, command and instance settings. | `tools` | C9 Tool adapters | `packages/tool-codex/src/definitions.ts:4` |
| `src/facts.ts` | Codex builds' facts: rollout sessions in each build's own home; no version detector. | `facts` | C9 Tool adapters | `packages/tool-codex/src/facts.ts:43` |
| `src/index.ts` | Codex family entry: tools, launch, platforms, the codex-rollout token reader; no version detector. | `family` | C9 Tool adapters | `packages/tool-codex/src/index.ts:8` |
| `src/launch.ts` | Codex headless launch: `exec --json` events, including error and turn.failed handling. | `launch` | C9 Tool adapters | `packages/tool-codex/src/launch.ts:51` |
| `src/sessions.ts` | Codex builds' session platforms on their rollout store. | `platforms` | C9 Tool adapters | `packages/tool-codex/src/sessions.ts:6` |
| `src/testing/fake-codex.ts` | Stand-in `codex` whose app-server speaks the JSON-RPC subset teamai uses, with state in `CODEX_HOME`. | `installFakeCodex`, `FakeCodexState`, `fakeCodexVersionRuns` | C9 Tool adapters | `packages/tool-codex/src/testing/fake-codex.ts:117` |
| `src/testing/index.ts` | Fake `codex` for `fakeAgent`, replaying recorded `codex exec --json` events. | `codexFake` | C9 Tool adapters | `packages/tool-codex/src/testing/index.ts:18` |

## tool-codebuddy (13 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/codebuddy-adapter.ts` | CodeBuddy CLI session adapter over its CLI storage; the IDE is a separate store. | `CodeBuddyAdapter`, `CbRecordSchema`, `cbRecords` | C9 Tool adapters | `packages/tool-codebuddy/src/codebuddy-adapter.ts:248` |
| `src/codebuddy-ide-adapter.ts` | CodeBuddy IDE (GUI) session adapter, reading the IDE's own store. | `CodeBuddyIdeAdapter` | C9 Tool adapters | `packages/tool-codebuddy/src/codebuddy-ide-adapter.ts:185` |
| `src/codebuddy-tokens.ts` | Reads CodeBuddy token usage from transcripts: first positive count among known field names. | `readCodebuddy` | C9 Tool adapters | `packages/tool-codebuddy/src/codebuddy-tokens.ts:168` |
| `src/definitions.ts` | CodeBuddy CLI and WorkBuddy tool definitions: home, config dir and model switching. | `tools` | C9 Tool adapters | `packages/tool-codebuddy/src/definitions.ts:4` |
| `src/detect.ts` | Version detectors for the CodeBuddy CLI, the IDE app bundles and WorkBuddy. | `detect` | C9 Tool adapters | `packages/tool-codebuddy/src/detect.ts:4` |
| `src/facts.ts` | CodeBuddy family facts across the CLI, IDE and WorkBuddy stores, and detectors. | `facts` | C9 Tool adapters | `packages/tool-codebuddy/src/facts.ts:52` |
| `src/ide-history.ts` | Writes and reads teamai sessions in the CodeBuddy IDE sidebar history. | `writeIdeSession`, `listIdeConversations`, `IdeSyncResult` | C9 Tool adapters | `packages/tool-codebuddy/src/ide-history.ts:706` |
| `src/index.ts` | CodeBuddy family entry: CLI, IDE and WorkBuddy, with the codebuddy token reader. | `family` | C9 Tool adapters | `packages/tool-codebuddy/src/index.ts:12` |
| `src/launch.ts` | CodeBuddy headless step launch: Claude's flags without `--effort`. | `launch` | C9 Tool adapters | `packages/tool-codebuddy/src/launch.ts:20` |
| `src/sessions.ts` | CodeBuddy session platforms: CLI, IDE and WorkBuddy stores. | `platforms` | C9 Tool adapters | `packages/tool-codebuddy/src/sessions.ts:9` |
| `src/testing/ide-history.ts` | Test helpers that lay out CodeBuddy IDE history directories for tests. | `ideDataIn`, `instanceHistory`, `defaultInstanceHistory` | C9 Tool adapters | `packages/tool-codebuddy/src/testing/ide-history.ts:10` |
| `src/workbuddy-adapter.ts` | WorkBuddy session adapter, reading and writing its projects JSONL under `~/.workbuddy`. | `WorkBuddyAdapter` | C9 Tool adapters | `packages/tool-codebuddy/src/workbuddy-adapter.ts:196` |
| `src/workbuddy-store.ts` | Registers migrated sessions in WorkBuddy's local database so its sidebar lists them. | `registerWorkBuddySession`, `RegisterWorkBuddySessionArgs`, `RegisterWorkBuddyResult` | C9 Tool adapters | `packages/tool-codebuddy/src/workbuddy-store.ts:147` |

## tool-copilot (6 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | GitHub Copilot CLI tool definition. | `tools` | C9 Tool adapters | `packages/tool-copilot/src/definitions.ts:4` |
| `src/facts.ts` | Copilot family facts: one append-only event log per session in its home; no version detector. | `facts` | C9 Tool adapters | `packages/tool-copilot/src/facts.ts:24` |
| `src/index.ts` | Copilot family entry: no token reader; Copilot tokens come from the session-end hook totals. | `family` | C9 Tool adapters | `packages/tool-copilot/src/index.ts:7` |
| `src/launch.ts` | Copilot headless launch profile: `-s` prints only the reply. | `launch` | C9 Tool adapters | `packages/tool-copilot/src/launch.ts:5` |
| `src/session-adapter.ts` | Read-only adapter over Copilot CLI's append-only session event log, with no CLI call. | `CopilotAdapter` | C9 Tool adapters | `packages/tool-copilot/src/session-adapter.ts:151` |
| `src/sessions.ts` | Copilot session platform: its facts plus the adapter on its store. | `platforms` | C9 Tool adapters | `packages/tool-copilot/src/sessions.ts:7` |

## tool-cursor (8 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/cursor-store.ts` | Registers migrated sessions in Cursor's local state database and locates its state root. | `getCursorStateRoot`, `getCursorStateDbPath` | C9 Tool adapters | `packages/tool-cursor/src/cursor-store.ts:35` |
| `src/definitions.ts` | Cursor and cursor-agent tool definition; rules read from ancestor `.cursor/rules`. | `tools` | C9 Tool adapters | `packages/tool-cursor/src/definitions.ts:4` |
| `src/detect.ts` | Version detector for Cursor (first line of `cursor --version`). | `detect` | C9 Tool adapters | `packages/tool-cursor/src/detect.ts:4` |
| `src/facts.ts` | Cursor facts: CLI transcripts in its home and IDE composers in its state database. | `facts` | C9 Tool adapters | `packages/tool-cursor/src/facts.ts:25` |
| `src/index.ts` | Cursor family entry; teamai reads no Cursor tokens. | `family` | C9 Tool adapters | `packages/tool-cursor/src/index.ts:8` |
| `src/launch.ts` | Cursor agent CLI headless launch profile. | `launch` | C9 Tool adapters | `packages/tool-cursor/src/launch.ts:5` |
| `src/session-adapter.ts` | Cursor platform adapter, read-only over CLI transcripts and IDE composers. | `CursorAdapter` | C9 Tool adapters | `packages/tool-cursor/src/session-adapter.ts:162` |
| `src/sessions.ts` | Cursor session platform on its store. | `platforms` | C9 Tool adapters | `packages/tool-cursor/src/sessions.ts:7` |

## tool-dsh (4 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | DeepSeek Harness (dsh) tool definition. | `tools` | C9 Tool adapters | `packages/tool-dsh/src/definitions.ts:4` |
| `src/detect.ts` | Version detector for dsh (tolerates a leading `v` or trailing commit info). | `detect` | C9 Tool adapters | `packages/tool-dsh/src/detect.ts:4` |
| `src/facts.ts` | dsh family facts: tools and version detector; keeps no sessions teamai reads. | `facts` | C9 Tool adapters | `packages/tool-dsh/src/facts.ts:6` |
| `src/index.ts` | DeepSeek Harness family entry; teamai launches no dsh. | `family` | C9 Tool adapters | `packages/tool-dsh/src/index.ts:6` |

## tool-hermes (7 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Hermes tool definition; home is read in either scope, per the source pin in its comment. | `tools` | C9 Tool adapters | `packages/tool-hermes/src/definitions.ts:4` |
| `src/detect.ts` | Hermes version detector (version in parentheses or leading digits). | `detect` | C9 Tool adapters | `packages/tool-hermes/src/detect.ts:4` |
| `src/facts.ts` | Hermes facts: one SQLite store for every profile's sessions in its home. | `facts` | C9 Tool adapters | `packages/tool-hermes/src/facts.ts:25` |
| `src/index.ts` | Hermes family entry; no token reader. | `family` | C9 Tool adapters | `packages/tool-hermes/src/index.ts:8` |
| `src/launch.ts` | Hermes headless launch profile. | `launch` | C9 Tool adapters | `packages/tool-hermes/src/launch.ts:5` |
| `src/session-adapter.ts` | Read-only adapter over Hermes Agent's SQLite session store, filtering operational rows. | `HermesAdapter` | C9 Tool adapters | `packages/tool-hermes/src/session-adapter.ts:131` |
| `src/sessions.ts` | Hermes session platform on its store. | `platforms` | C9 Tool adapters | `packages/tool-hermes/src/sessions.ts:7` |

## tool-joycode (4 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | JoyCode tool definition: a Codex build with its own home. | `tools` | C9 Tool adapters | `packages/tool-joycode/src/definitions.ts:4` |
| `src/facts.ts` | JoyCode facts: Codex rollouts in its own home. | `facts` | C9 Tool adapters | `packages/tool-joycode/src/facts.ts:20` |
| `src/index.ts` | JoyCode family entry: codex-rollout token reader; no launch profile. | `family` | C9 Tool adapters | `packages/tool-joycode/src/index.ts:7` |
| `src/sessions.ts` | JoyCode session platform. | `platforms` | C9 Tool adapters | `packages/tool-joycode/src/sessions.ts:6` |

## tool-kiro (4 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Kiro tool definition (launched as `kiro-cli`). | `tools` | C9 Tool adapters | `packages/tool-kiro/src/definitions.ts:4` |
| `src/facts.ts` | Kiro facts: tools only; no version detector and no sessions. | `facts` | C9 Tool adapters | `packages/tool-kiro/src/facts.ts:5` |
| `src/index.ts` | Kiro family entry: launch profile only. | `family` | C9 Tool adapters | `packages/tool-kiro/src/index.ts:6` |
| `src/launch.ts` | Kiro CLI headless launch profile. | `launch` | C9 Tool adapters | `packages/tool-kiro/src/launch.ts:5` |

## tool-muse (8 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Muse Code tool definition; config under the XDG config home. | `tools` | C9 Tool adapters | `packages/tool-muse/src/definitions.ts:4` |
| `src/detect.ts` | Muse Code version detector. | `detect` | C9 Tool adapters | `packages/tool-muse/src/detect.ts:4` |
| `src/facts.ts` | Muse facts: sessions under the XDG data home, read only. | `facts` | C9 Tool adapters | `packages/tool-muse/src/facts.ts:26` |
| `src/index.ts` | Muse Code family entry with the muse-session token reader. | `family` | C9 Tool adapters | `packages/tool-muse/src/index.ts:12` |
| `src/launch.ts` | Muse headless launch profile; reads its terminal record and per-model token usage. | `launch` | C9 Tool adapters | `packages/tool-muse/src/launch.ts:39` |
| `src/muse-session.ts` | Reads token usage from Muse's per-session `session.jsonl` log. | `readMuseSession` | C9 Tool adapters | `packages/tool-muse/src/muse-session.ts:77` |
| `src/session-adapter.ts` | Read-only Muse session adapter over its append-only event log. | `MuseAdapter` | C9 Tool adapters | `packages/tool-muse/src/session-adapter.ts:165` |
| `src/sessions.ts` | Muse session platform on its store. | `platforms` | C9 Tool adapters | `packages/tool-muse/src/sessions.ts:7` |

## tool-openclaw (5 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | OpenClaw tool definition; no post-tool-use hook yet, per its comment. | `tools` | C9 Tool adapters | `packages/tool-openclaw/src/definitions.ts:4` |
| `src/detect.ts` | OpenClaw version detector (`--version`, leading digits). | `detect` | C9 Tool adapters | `packages/tool-openclaw/src/detect.ts:4` |
| `src/facts.ts` | OpenClaw facts: tools and detector, no sessions. | `facts` | C9 Tool adapters | `packages/tool-openclaw/src/facts.ts:6` |
| `src/index.ts` | OpenClaw family entry; teamai keeps no OpenClaw sessions. | `family` | C9 Tool adapters | `packages/tool-openclaw/src/index.ts:7` |
| `src/launch.ts` | OpenClaw headless launch: parses its JSON envelope for the final reply. | `launch` | C9 Tool adapters | `packages/tool-openclaw/src/launch.ts:29` |

## tool-opencode (9 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | OpenCode tool definition; config under `OPENCODE_CONFIG_DIR` or the XDG config home. | `tools` | C9 Tool adapters | `packages/tool-opencode/src/definitions.ts:4` |
| `src/facts.ts` | OpenCode facts: sessions read through its own CLI against its data directory. | `facts` | C9 Tool adapters | `packages/tool-opencode/src/facts.ts:22` |
| `src/index.ts` | OpenCode family entry with the opencode-db token reader; no version detector. | `family` | C9 Tool adapters | `packages/tool-opencode/src/index.ts:11` |
| `src/launch.ts` | OpenCode headless launch: parses `run --format json` events. | `launch` | C9 Tool adapters | `packages/tool-opencode/src/launch.ts:54` |
| `src/opencode-db.ts` | Reads OpenCode token usage from its database through the tool. | `readOpencodeDb` | C9 Tool adapters | `packages/tool-opencode/src/opencode-db.ts:38` |
| `src/session-adapter.ts` | OpenCode platform adapter; reads sessions through the OpenCode CLI. | `OpencodeAdapter` | C9 Tool adapters | `packages/tool-opencode/src/session-adapter.ts:446` |
| `src/sessions.ts` | OpenCode session platform on its store. | `platforms` | C9 Tool adapters | `packages/tool-opencode/src/sessions.ts:7` |
| `src/testing/fake-opencode.ts` | Stand-in `opencode` (V2) for version, session list, export and delete. | `installFakeOpencode`, `OpencodeExport` | C9 Tool adapters | `packages/tool-opencode/src/testing/fake-opencode.ts:126` |
| `src/testing/index.ts` | Fake `opencode` for `fakeAgent`, replaying recorded `run --format json` output. | `opencodeFake` | C9 Tool adapters | `packages/tool-opencode/src/testing/index.ts:9` |

## tool-pi (8 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Pi Coding Agent and omp (its fork) tool definitions. | `tools` | C9 Tool adapters | `packages/tool-pi/src/definitions.ts:4` |
| `src/detect.ts` | Pi version detector; reads no omp version. | `detect` | C9 Tool adapters | `packages/tool-pi/src/detect.ts:4` |
| `src/facts.ts` | Pi and omp facts: sessions in their own homes. | `facts` | C9 Tool adapters | `packages/tool-pi/src/facts.ts:35` |
| `src/index.ts` | Pi family entry with the pi-session token reader. | `family` | C9 Tool adapters | `packages/tool-pi/src/index.ts:12` |
| `src/launch.ts` | Pi headless launch profile; reads `message_end` events. | `launch` | C9 Tool adapters | `packages/tool-pi/src/launch.ts:36` |
| `src/pi-session.ts` | Reads Pi token usage from its JSONL session, counting cache reads and writes apart from input. | `readPiSession` | C9 Tool adapters | `packages/tool-pi/src/pi-session.ts:39` |
| `src/session-adapter.ts` | Read-only adapter over Pi and Oh My Pi v3 JSONL sessions. | `PiAdapter` | C9 Tool adapters | `packages/tool-pi/src/session-adapter.ts:272` |
| `src/sessions.ts` | Pi session platforms on their stores. | `platforms` | C9 Tool adapters | `packages/tool-pi/src/sessions.ts:7` |

## tool-qoder (5 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Qoder CLI and Qoder CN tool definitions. | `tools` | C9 Tool adapters | `packages/tool-qoder/src/definitions.ts:4` |
| `src/facts.ts` | Qoder facts: Claude Code-shaped transcripts, each build in its own home. | `facts` | C9 Tool adapters | `packages/tool-qoder/src/facts.ts:38` |
| `src/index.ts` | Qoder family entry with the claude-jsonl token reader; no version detector. | `family` | C9 Tool adapters | `packages/tool-qoder/src/index.ts:8` |
| `src/launch.ts` | Qoder CLI headless launch profile; Qoder CN has none. | `launch` | C9 Tool adapters | `packages/tool-qoder/src/launch.ts:4` |
| `src/sessions.ts` | Qoder session platforms on their stores. | `platforms` | C9 Tool adapters | `packages/tool-qoder/src/sessions.ts:6` |

## tool-trae (3 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Trae and Trae CN tool definitions; their app-support MCP config is not written by teamai. | `tools` | C9 Tool adapters | `packages/tool-trae/src/definitions.ts:4` |
| `src/facts.ts` | Trae facts: tools only. | `facts` | C9 Tool adapters | `packages/tool-trae/src/facts.ts:5` |
| `src/index.ts` | Trae family entry: no launch, sessions, tokens or version reader. | `family` | C9 Tool adapters | `packages/tool-trae/src/index.ts:5` |

## tool-zcode (3 files)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | ZCode tool definition; runs only user-level hooks, per its source pin. | `tools` | C9 Tool adapters | `packages/tool-zcode/src/definitions.ts:4` |
| `src/facts.ts` | ZCode facts: tools only. | `facts` | C9 Tool adapters | `packages/tool-zcode/src/facts.ts:5` |
| `src/index.ts` | ZCode family entry: no launch, sessions or version reader. | `family` | C9 Tool adapters | `packages/tool-zcode/src/index.ts:5` |

---

## Not verified

- **Reading depth.** Each file was read at its top comment (about 12 lines past imports) and its export list (first 3 to 6 exports), not the first 60 lines the brief asked for. Roles for large files (`connect.ts`, `conversation.ts`, `container.ts`, `sbx.ts`, `vercel.ts`, `codebuddy-adapter.ts`, `ide-history.ts`, `process-group.ts`, `fake-daemon.ts`) rest on their headers, not a full read.
- **Behaviour.** No role was checked against tests, call sites, or runtime behaviour. Roles restate header comments and export names.
- **Main export choice.** The citation is a judgment call where a file has several equal exports. Files with no exports (`runtime-paseo/src/main.ts`, `runtime-sandbox/src/main.ts`) cite the entry call.
- **Purpose confirmed.** `tool-core/src/stdout.ts` has no file-level comment; its role comes from the `ToolReport` doc comment (line 23) and the `toolStdout` doc comment (line 490).
- **Excluded test files.** Four `*.type-test.ts` files were excluded as test files: `runtime-paseo/src/journal.type-test.ts`, `runtime-protocol/src/step-runtime.type-test.ts`, `runtime-sandbox/src/provider.type-test.ts`, `tool-launch/src/run-step-launch.type-test.ts`.
- **Component labels.** Taken from the brief's mapping (C6, C9, C10, C12). Not checked against the component design docs in this knowledge base.
- **Scope overlap.** `shared` falls in the other agent's s-z range by letter; it is covered here because the brief's examples name it. `runtime-t3`, `runtime-testing` and `runtime-tools` are not covered here.
- **Citation check.** Every citation was checked with Read at its line; see the log for the result.
- **Repo state.** Read-only. The commit is the brief's baseline; no `git` or build command was run.
