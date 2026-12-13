# Module Index B: runtime-t3, runtime-testing, runtime-tools, tool-testing, tool-trae, tool-zcode
<!-- search-anchor: Module Index B: runtime-t3, runtime-testing, runtime-tools, tool-testing, tool-trae, tool-zcode, src/index.ts, packages/runtime-t3/src/testing/fake-t3.mjs, packages/runtime-t3/src/main.ts, src/definitions.ts, src/facts.ts, settings.json, src/add-instance.ts, packages/runtime-t3/src/add-instance.ts, src/added-projects.ts, packages/runtime-t3/src/added-projects.ts, runtime-testing, tool-trae, tool-zcode, tool-testing, fakeT3, bundleRuntime, useT3Runtime, usePromptStep, runConfined, toolsStepRuntime, runtime-t3, runtime-tools -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Source files in runtime-t3, runtime-testing, runtime-tools and packages s to z. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope.** Non-test `.ts` files under `src/` of six packages in `packages/`: `runtime-t3`, `runtime-testing`, `runtime-tools` (named in the brief), and the packages whose names fall in s to z after the prefix: `tool-testing`, `tool-trae`, `tool-zcode` (the `tool-*` packages from `tool-a` to `tool-r` belong to another index, as does `shared`). Test files (`*.test.ts`, `__tests__`) are excluded.

**Commit.** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (the working tree matched this commit when read).

**Files covered.** 40 `.ts` files: runtime-t3 22, runtime-testing 3, runtime-tools 5, tool-testing 4, tool-trae 3, tool-zcode 3. Excluded: 16 test files, and `packages/runtime-t3/src/testing/fake-t3.mjs` (not `.ts`).

**Components.** C9 = tool adapters, C10 = runtimes, C13 = dev and verification (per the existing design pages `04_Tool_Adapters_Design.md`, `05_Runtimes_Design.md`, `11_Dev_and_Verification_Design.md`). The C13 label for `runtime-testing` is a judgment, since no design page names it.

**Citations.** One per file, the line of the first listed main export (or the entry call for `main.ts`). All 40 were read at the cited line.

---

### runtime-t3 (C10 unless marked test support)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/add-instance.ts` | Adds a T3 provider instance for a tool instance to T3's settings.json under a lock, reusing one a parallel run already added. | `addProviderInstance`, `findProviderInstance`, `isInstanceId` | C10 | `packages/runtime-t3/src/add-instance.ts:226` |
| `src/added-projects.ts` | Keeps the list of T3 projects teamai added for its own worktree folders, so close can remove them. | `addedProjects`, `AddedProject`, `AddedProjects` | C10 | `packages/runtime-t3/src/added-projects.ts:31` |
| `src/auth.ts` | Holds the member's OAuth sign-in to the T3 MCP endpoint: attended and silent sign-in, token reuse and scope check. | `attendedSignIn`, `signInSilently`, `validToken` | C10 | `packages/runtime-t3/src/auth.ts:169` |
| `src/conversation.ts` | Runs each prompt step as a T3 thread: launch, wait, stop and settle, through the `conversations` factory. | `conversations`, `threadDisplay`, `STOP_WAIT_MS` | C10 | `packages/runtime-t3/src/conversation.ts:334` |
| `src/host-commands.ts` | Names the `t3` command and lists the host commands this runtime runs. | `T3_COMMAND`, `HOST_COMMANDS` | C10 | `packages/runtime-t3/src/host-commands.ts:2` |
| `src/instances.ts` | Adds the provider instances a run needs and tells the person, through a notice, why one cannot run. | `instanceAdder`, `NotAdded`, `InstanceAdder` | C10 | `packages/runtime-t3/src/instances.ts:31` |
| `src/journal.ts` | Writes per-handle and per-op JSON records under the runtime state directory so a restarted runtime reattaches. | `journal`, `Journal`, `unreadableFailure` | C10 | `packages/runtime-t3/src/journal.ts:189` |
| `src/judge.ts` | Runs a judge as a confined prompt: an idle scratch thread over a read-only copy of the directory, removed on close. | `launchJudge`, `judged`, `removeCopies` | C10 | `packages/runtime-t3/src/judge.ts:132` |
| `src/main.ts` | Entry of the `teamai-runtime-t3` binary: connects to T3 and calls `serve` over the stdio protocol (no exports). | none (entry; `serve` call) | C10 | `packages/runtime-t3/src/main.ts:130` |
| `src/offer.ts` | Builds the init offer: which tool instances this runtime serves and whether it can judge. | `offer` | C10 | `packages/runtime-t3/src/offer.ts:87` |
| `src/options.ts` | Parses and validates runtime t3 options from a driver definition with zod. | `parseOptions`, `T3Options` | C10 | `packages/runtime-t3/src/options.ts:40` |
| `src/place.ts` | Opens, collects and closes a step's place (T3 project plus attempt worktree) and builds its handlers. | `placeHandlers`, `handleFor`, `projectAt` | C10 | `packages/runtime-t3/src/place.ts:82` |
| `src/runtime.ts` | Runtime protocol 1 core: option and serving types and the `serve` loop. | `serve`, `ServeOptions`, `Session` | C10 | `packages/runtime-t3/src/runtime.ts:142` |
| `src/sessions.ts` | `DRIVERS` table mapping T3 drivers (claudeAgent, codex) to teamai tools, and finds the tool session a thread ran. | `DRIVERS`, `driverOf`, `sessionSince` | C10 | `packages/runtime-t3/src/sessions.ts:26` |
| `src/settings.ts` | Reads T3's settings.json field by field and resolves per-project settings. | `readSettings`, `projectSettings`, `SettingsSchema` | C10 | `packages/runtime-t3/src/settings.ts:75` |
| `src/t3-command.ts` | Finds and runs the `t3` command and resolves the T3 data home. | `t3Command`, `t3HomeOf`, `t3UserHomeOf` | C10 | `packages/runtime-t3/src/t3-command.ts:48` |
| `src/t3.ts` | MCP client for a T3 Code environment: tool result schemas, the `T3` interface, and the version gate. | `connectT3`, `T3`, `tooOld` | C10 | `packages/runtime-t3/src/t3.ts:400` |
| `src/tool-instances.ts` | Finds which T3 provider instance serves each tool instance, by explicit mapping or by Binary path. | `servedInstances`, `runsOwnBinary`, `driverOfProvider` | C10 | `packages/runtime-t3/src/tool-instances.ts:60` |
| `src/wake.ts` | Launches a thread on a linked machine to wake a fleet member, then forgets it. | `wakes`, `canWake`, `END_OF_WAKE` | C10 | `packages/runtime-t3/src/wake.ts:118` |
| `src/within.ts` | Bounded-wait helper (`within`) and `sleep`. | `within`, `sleep` | C10 | `packages/runtime-t3/src/within.ts:4` |
| `src/testing/harness.ts` | Test support: bundles the runtime, starts a fake T3 Code server (`fakeT3`) and connects to it over stdio. | `fakeT3`, `connect`, `bundleRuntime` | C10 (test support) | `packages/runtime-t3/src/testing/harness.ts:222` |
| `src/testing/suite.ts` | Test support: Vitest lifecycle helpers (`useT3Runtime`, `usePromptStep`) shared by the runtime's suites. | `useT3Runtime`, `start`, `usePromptStep` | C10 (test support) | `packages/runtime-t3/src/testing/suite.ts:47` |

### runtime-testing (C13, by judgment)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/bundle.ts` | esbuild wrapper that bundles the runtime (or a fake) into one ESM file for tests, and stops esbuild once no build runs. | `bundleRuntime`, `bundleOnce` | C13 | `packages/runtime-testing/src/bundle.ts:15` |
| `src/connect.ts` | Starts a runtime child process and speaks protocol 1 to it as JSON lines, with waits on matching lines. | `connectRuntime`, `Connection`, `Line` | C13 | `packages/runtime-testing/src/connect.ts:28` |
| `src/leaks.ts` | Post-test check that a test left no runtime or stray process under its directory. | `expectNothingLeft`, `processesUnder` | C13 | `packages/runtime-testing/src/leaks.ts:67` |

### runtime-tools (C10)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/answer.ts` | One headless run of the member's tool for an answer step on the host, with timeouts and an abort signal. | `answerLaunch` | C10 | `packages/runtime-tools/src/answer.ts:9` |
| `src/confined.ts` | Runs one confined prompt on a tool: its working directory is the only readable root, its config and home are isolated in a temporary directory, and it returns the reply with what the tool reached and spent, or a failure code such as `confined_reply_invalid` (`runConfined`). | `runConfined`, `confinedIsolation`, `ConfinedDeps` | C10 | `packages/runtime-tools/src/confined.ts:494` |
| `src/headless.ts` | Spawns a headless tool process on this machine and runs it to completion under timeouts. | `spawnHeadless`, `runTool` | C10 | `packages/runtime-tools/src/headless.ts:11` |
| `src/index.ts` | Builds the `tools` runtime (`toolsStepRuntime`) that launches prompt steps' tools in teamai's process. | `toolsStepRuntime`, `ToolsRuntimeDeps`, `ToolsStepRuntime` | C10 | `packages/runtime-tools/src/index.ts:101` |
| `src/step.ts` | Step launcher: spawns a tool in its own process group, or hands it the terminal when interactive. | `hostProcess`, `stepLauncher`, `StepLauncher` | C10 | `packages/runtime-tools/src/step.ts:46` |

### tool-testing (C9)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/conformance.ts` | Defines a tool family's conformance suite over recorded calls, transcripts, token formats and versions. | `describeFamily`, `fixtureText`, `RecordedCall` | C9 | `packages/tool-testing/src/conformance.ts:214` |
| `src/fake-agent.ts` | Builds a fake tool executable that prints a recorded CLI output, and tracks and stops the fake processes it started. | `fakeAgent`, `runFakeAgent`, `leftFakeAgents` | C9 | `packages/tool-testing/src/fake-agent.ts:78` |
| `src/fake-cli.ts` | Writes a fake shell CLI that prints fixed stdout and exits with a given code. | `fakeCli` | C9 | `packages/tool-testing/src/fake-cli.ts:10` |
| `src/replay-transcript.ts` | Writes a recorded session transcript into a tool's store, filling in the cwd and session id. | `replayTranscript`, `RecordedTranscript`, `ReplayTarget` | C9 | `packages/tool-testing/src/replay-transcript.ts:40` |

### tool-trae (C9)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Declares the Trae and Trae CN tool descriptors: homes, rules, agents, MCP, hooks and feature cells. | `tools` | C9 | `packages/tool-trae/src/definitions.ts:4` |
| `src/facts.ts` | Exposes the family's facts (tools only; no platforms or version detector) for commands that load them. | `facts` | C9 | `packages/tool-trae/src/facts.ts:5` |
| `src/index.ts` | Family entry for Trae and Trae CN: no launch, no session reading, no version reading. | `family` | C9 | `packages/tool-trae/src/index.ts:5` |

### tool-zcode (C9)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/definitions.ts` | Declares the ZCode tool descriptor: home, rules, agents, MCP under `mcp.servers`, hooks and feature cells. | `tools` | C9 | `packages/tool-zcode/src/definitions.ts:4` |
| `src/facts.ts` | Exposes ZCode's family facts (tools only) for commands that load them. | `facts` | C9 | `packages/tool-zcode/src/facts.ts:5` |
| `src/index.ts` | Family entry for ZCode: no launch, no session reading, no version reading. | `family` | C9 | `packages/tool-zcode/src/index.ts:5` |

---

## Not verified

- No tests were run and no real-CLI run was made. Roles come from file headers, names and export lists.
- Only the first 60 lines of each file and its `^export` lines were read. Large files (`runtime-t3/src/conversation.ts` 1124 lines, `runtime-t3/src/place.ts` 573, `runtime-tools/src/confined.ts` 525, `runtime-t3/src/t3.ts` 420, `runtime-t3/src/testing/harness.ts` 407) were not read in full, so their internal behaviour is unverified.
- `packages/runtime-t3/src/testing/fake-t3.mjs` is not `.ts` and was not read. It is the fake T3 server that `harness.ts` starts.
- Re-exports (for example `runtime-tools/src/index.ts:5`) and `export type` lines were captured by grep but not checked for every consumer.
- The component labels for `runtime-testing` (C13) and the test-support modules under `runtime-t3/src/testing/` (C10) are judgments. `tool-testing` and `tool-trae`/`tool-zcode` (C9) follow the existing design pages.
- Cross-package imports (`@teamai/runtime-kit`, `@teamai/runtime-protocol`, `@teamai/tool-core`, `@teamai/tool-launch`, `@teamai/shared`) were not traced.
- Whether the `tool-trae` and `tool-zcode` descriptors match `src/tools.ts` `TOOLS` or `docs/guide/tool-support.md` was not checked.
- That `packages/runtime-t3/src/main.ts` is one of the three shipped `runtime-*/src/main.ts` entries (per `tsup.config.ts:52-61`, cited in `11_Dev_and_Verification_Design.md`) was not checked here.
- Packages outside this index's scope (`shared`, the `tool-*` packages from `a` to `r`, and `runtime-kit`, `runtime-paseo`, `runtime-protocol`, `runtime-sandbox`) are not covered.
