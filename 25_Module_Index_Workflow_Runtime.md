# Module Index: Workflow Runtime Folders
<!-- search-anchor: Module Index: Workflow Runtime Folders, runtimes/host.ts, runtimes/tool-caller.ts, place/place.ts, place/record.ts, conformance/run.ts, runtimes/attempt.ts, src/workflow/runtimes/attempt.ts, runtimes/cancelled.ts, src/workflow/runtimes/cancelled.ts, runtimes/composed.ts, ANSWER_WITHIN_MS, createToolCaller, runFleetGuardian, fleetStepRuntime, teamai-reports, PlaceRecord, AttemptRun, attemptRuntimeFile, readAttemptPlacement, stopCancelledAttempts, stopLeftAttempt -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Files in src/workflow runtimes, steps, fleet, place, discovery and conformance. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Scope: non-test files under `src/workflow/` in the folders `runtimes/`, `steps/`, `fleet/`, `place/`, `discovery/` and `conformance/`. `drivers/` is excluded (covered by another pass).
> Commit baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (branch main, working tree clean at start).
> Files covered: **51** (0 test files existed in these folders). Citations are repo-root relative, `file:line` of the first main export listed in each row.
> Component mapping: `runtimes/` is C10 Runtimes; the other five folders are C3 Workflow engine, since `src/workflow/` is C3 in `08_Workflow_Engine_Design.md`.
> Method: each file's top comment or first 25 to 60 lines, plus `grep -n "^export"`. Purposes are read from those comments and export signatures, not from function bodies. Every citation was checked with Read.

## runtimes/ (17 files, C10 Runtimes)

| File | Role | Main exports | Component | Citation |
|------|------|--------------|-----------|----------|
| `runtimes/attempt.ts` | Records one attempt's step runtime (`runtime.json`, tool home, held conversation places) and wraps an attempt as the `AttemptRun` the engine drives. | `attemptRun`, `attemptRuntimeFile`, `readAttemptPlacement` | C10 | `src/workflow/runtimes/attempt.ts:625` |
| `runtimes/cancelled.ts` | Stops and settles what a killed driver left running on step runtimes (execs, logins, held places) during `workflow cancel`. | `stopCancelledAttempts`, `stopLeftAttempt`, `placesMaybeHeld` | C10 | `src/workflow/runtimes/cancelled.ts:49` |
| `runtimes/composed.ts` | Runs a definition entry `use: <inner>, through: <outer>` as one step runtime: the outer makes the place, the inner launches the tool inside it. | `composedStepRuntime`, `composedOffer`, `nestedOptions` | C10 | `src/workflow/runtimes/composed.ts:123` |
| `runtimes/definitions.ts` | Finds and parses a driver definition YAML (`--driver <name>`) into its runtimes, options and optional default tool. | `resolveDriver`, `parseDriverDefinition`, `DriverDefinitionSchema` | C10 | `src/workflow/runtimes/definitions.ts:239` |
| `runtimes/entry-identity.ts` | Gives each driver runtime entry a digest and resource hash, so an attempt can tell which entry holds its place. | `RuntimeEntryIdentity`, `composedName`, `SameNameSchema` | C10 | `src/workflow/runtimes/entry-identity.ts:148` |
| `runtimes/held.ts` | Reads and writes `runs/<run>/held.json`, which records which ready steps each runtime held back and why. | `HeldStepsSchema`, `readHeldSteps`, `writeHeldSteps` | C10 | `src/workflow/runtimes/held.ts:16` |
| `runtimes/host.ts` | Implements the `host` step runtime, which runs inside teamai's own process and answers answer steps and tool calls with no external program. | `hostStepRuntime`, `answerCallTool`, `checkHostOptions` | C10 | `src/workflow/runtimes/host.ts:159` |
| `runtimes/layers.ts` | Looks up driver, runtime and sandbox resources in the member's home, the team repo and teamai's package; the first layer that holds a name decides. | `findInLayers`, `namesOf`, `personalDir` | C10 | `src/workflow/runtimes/layers.ts:196` |
| `runtimes/locate.ts` | Locates a step runtime by its `use` name across layers, checks team acceptance, and pins a copy of it for the run. | `locateRuntime`, `acceptRuntime`, `pinRuntime` | C10 | `src/workflow/runtimes/locate.ts:300` |
| `runtimes/login.ts` | Holds a Codex login for step runtimes under a lock, so one live attempt at a time uses a refresh token; copies `auth.json` in and writes it back. | `holdLogin`, `endLogin`, `loginHolder` | C10 | `src/workflow/runtimes/login.ts:205` |
| `runtimes/protocol.ts` | Parses the runtime protocol 1 lines a step runtime writes, reading displays apart from events so a bad display drops only itself. | `parseRuntimeLine`, `RuntimeMessage`, `Shown` | C10 | `src/workflow/runtimes/protocol.ts:31` |
| `runtimes/resource-folder.ts` | Lists a resource kept as a folder and computes its revision hash over every file it holds, without following links. | `folderEntries`, `firstLink`, `folderRevision` | C10 | `src/workflow/runtimes/resource-folder.ts:13` |
| `runtimes/retry-command.ts` | Builds the shell command a failure message tells the member to run: retry the step, or resume or publish the run. | `retryCommand`, `withRetry`, `resumeOrPublish` | C10 | `src/workflow/runtimes/retry-command.ts:9` |
| `runtimes/sandbox-profiles.ts` | Finds, merges options for, and pins a sandbox profile (`sandboxes/<name>.yaml` or a folder) that the sandbox runtime runs a place in. | `locateSandboxProfile`, `sandboxOptions`, `pinSandboxProfile` | C10 | `src/workflow/runtimes/sandbox-profiles.ts:154` |
| `runtimes/sources.ts` | Opens and disposes a driver definition's runtimes: locates, accepts and starts each one, passes its options and credentials, and checks entries. | `openDriver`, `disposeDriver`, `checkDriver` | C10 | `src/workflow/runtimes/sources.ts:607` |
| `runtimes/stdio.ts` | Implements an external step runtime over stdin and stdout JSON lines, with the reply window `ANSWER_WITHIN_MS` and bounded stdout. | `stdioStepRuntime`, `ANSWER_WITHIN_MS` | C10 | `src/workflow/runtimes/stdio.ts:147` |
| `runtimes/tool-caller.ts` | Calls an AI tool for one reply (text or a JSON value), asking again when the reply holds no value the output takes; used by host answer steps. | `createToolCaller`, `ToolCaller`, `CallResult` | C10 | `src/workflow/runtimes/tool-caller.ts:117` |

## steps/ (3 files, C3 Workflow engine)

| File | Role | Main exports | Component | Citation |
|------|------|--------------|-----------|----------|
| `steps/git-locks.ts` | Removes the git lock files a killed git process left in a place teamai made, and keeps and reports those in the member's own repository. | `settleGitLocks`, `keptLocksNotice`, `GitLockPlace` | C3 | `src/workflow/steps/git-locks.ts:20` |
| `steps/prompt.ts` | Runs a prompt step once its place is staged: picks the tool, loads agent, model and session, launches locally or on a step runtime, and answers the engine's report. | `runPromptStep`, `launchToolFor`, `promptRuntimeOn` | C3 | `src/workflow/steps/prompt.ts:282` |
| `steps/runtime-steps.ts` | Builds the local loop's command and prompt steps when they run on a step runtime: environment, setup, launcher and prompter for an attempt. | `placeView`, `runtimeLauncher`, `runtimePrompter` | C3 | `src/workflow/steps/runtime-steps.ts:41` |

## fleet/ (8 files, C3 Workflow engine)

| File | Role | Main exports | Component | Citation |
|------|------|--------------|-----------|----------|
| `fleet/beats.ts` | Sets the progress interval and stale-after bounds for fleet claims, including the stop budget a member needs before its owner gives a claim up. | `fleetBeats`, `FLEET_STOP_BUDGET_MS`, `killBoundedCancelEnd` | C3 | `src/workflow/fleet/beats.ts:30` |
| `fleet/fence.ts` | Writes and checks the fence a member's step carries, so a guardian process stops the step's commands if the member dies or freezes. | `fenceStep`, `isFenceHeld`, `endLeftFence` | C3 | `src/workflow/fleet/fence.ts:259` |
| `fleet/gate.ts` | Carries a fleet member's questions to the run owner through the attempt record, and hands each answer only to the question it answers, once. | `gateQuestions`, `GateQuestions`, `HeardAnswer` | C3 | `src/workflow/fleet/gate.ts:23` |
| `fleet/guardian-mode.ts` | Defines the environment variable that puts teamai's CLI bundle into fleet guardian mode. | `FLEET_GUARDIAN_ENV` | C3 | `src/workflow/fleet/guardian-mode.ts:6` |
| `fleet/guardian-stop.ts` | Defines the claim a fleet guardian stops, and the guardian entry `runFleetGuardian` that stops what a dead member left running. | `runFleetGuardian`, `GuardianStopSchema`, `GuardianInputSchema` | C3 | `src/workflow/fleet/guardian-stop.ts:40` |
| `fleet/member.ts` | The member side of the fleet: takes the oldest attempt its pool offers, runs it on this checkout, pushes the work to the attempt's ref, and writes how it ended. | `takeFleetAttempt`, `memberPlace`, `stopLeftOfClaim` | C3 | `src/workflow/fleet/member.ts:289` |
| `fleet/owner.ts` | The owner side: `fleetStepRuntime` offers a step to the pool on `teamai-reports` and fast-forwards the place to the member's pushed work. | `fleetStepRuntime`, `cancelFleetAttempt`, `parseFleetOptions` | C3 | `src/workflow/fleet/owner.ts:389` |
| `fleet/record.ts` | Defines the fleet attempt record at `workflows/attempts/<run>/<attempt>.json`, its states, and the writes that move it on `teamai-reports`. | `FleetRecordSchema`, `offerAttempt`, `readAttemptRecord` | C3 | `src/workflow/fleet/record.ts:256` |

## place/ (14 files, C3 Workflow engine)

| File | Role | Main exports | Component | Citation |
|------|------|--------------|-----------|----------|
| `place/adopted.ts` | Adopts a place the session host made as the copy of a lease's branch, refusing it when it cannot be adopted; never creates or removes the worktree. | `takeAdopted`, `adoptRefusal` | C3 | `src/workflow/place/adopted.ts:126` |
| `place/clone.ts` | Makes the clone place for `workspace: { clone }`: a fresh offline clone with its own `.git` and HOME, never pushed, plus the sweep of clones a crash left. | `openClone`, `sweepClones`, `cloneDelivery` | C3 | `src/workflow/place/clone.ts:180` |
| `place/created.ts` | Opens the worktree a lease names under the root, created from its start commit when missing, and refuses a copy a reader left changed. | `openWorktree`, `leaseCommits` | C3 | `src/workflow/place/created.ts:19` |
| `place/data.ts` | Makes and finishes the checkout of a `deliver: publish` data-branch step, which stages only the member's own files. | `openDataCheckout`, `finishDataCheckout`, `dataCheckoutOf` | C3 | `src/workflow/place/data.ts:47` |
| `place/overlay.ts` | Puts the base agent configuration over a workspace copy, keeps the branch's own agent files aside, and restores them after the step. | `applyOverlay`, `restoreOverlay`, `unrestoredConfig` | C3 | `src/workflow/place/overlay.ts:16` |
| `place/place.ts` | Entry point for a step's place: prepares it for a lease, then the setup, finish, abandon and keep paths over it. | `preparePlace`, `finishPlace`, `placeRoot` | C3 | `src/workflow/place/place.ts:230` |
| `place/reader.ts` | Handles reader steps: snapshots the copy before the step and fails the step if it changed the copy. | `stageReader`, `finishReader`, `leaveReadCopy` | C3 | `src/workflow/place/reader.ts:21` |
| `place/record.ts` | Reads and writes a step's place record, which says what kind of place the lease got and how it ended. | `readPlaceRecord`, `writePlaceRecord`, `PlaceRecord` | C3 | `src/workflow/place/record.ts:146` |
| `place/role-copy.ts` | Checks that a copy with a team role holds all its knowledge inside itself, and reports the tools whose role was not delivered. | `roleCopyRefusal`, `setUpWorktreeRole`, `cloneRoleProblem` | C3 | `src/workflow/place/role-copy.ts:67` |
| `place/setup.ts` | Runs a workflow's `setup` in a freshly prepared workspace, locally or on a step runtime, with its own keys and a deadline. | `runSetup`, `SetupRun`, `SetupElsewhere` | C3 | `src/workflow/place/setup.ts:57` |
| `place/team-without.ts` | Makes the commit of a team revision without some paths, from git plumbing in a bare repo, for a clone's `without` treatment. | `commitWithout` | C3 | `src/workflow/place/team-without.ts:16` |
| `place/team.ts` | Opens the team place for `workspace: { team }`: a fresh clone of the team repo on the run's branch, and pushes only while origin still has that branch. | `openTeamClone`, `finishTeamClone`, `teamKeyOf` | C3 | `src/workflow/place/team.ts:74` |
| `place/worktree-snapshot.ts` | Snapshots what a step changed in a worktree (paths that differ from HEAD, with content hash and mode) and lists the paths git would commit. | `snapshotWorktree`, `commitPathsOf`, `changedPaths` | C3 | `src/workflow/place/worktree-snapshot.ts:180` |
| `place/writer.ts` | Merges the named branches into a writer step's copy, reports conflicts to the prompt, and finishes the writer's commit and push. | `mergeBranches`, `finishWriter`, `rememberConflicts` | C3 | `src/workflow/place/writer.ts:18` |

## discovery/ (3 files, C3 Workflow engine)

| File | Role | Main exports | Component | Citation |
|------|------|--------------|-----------|----------|
| `discovery/generated-marker.ts` | Signs and reads the marker `teamai pull` writes into workflow-generated skills, and tells an unedited generated skill from one a person changed. | `signGenerated`, `readGenerated`, `isUneditedGeneratedSkill` | C3 | `src/workflow/discovery/generated-marker.ts:25` |
| `discovery/render.ts` | Renders the `SKILL.md` for a workflow an agent may start: it routes to the guide and names the workflow. | `renderWorkflowSkill`, `AdvertisedWorkflow` | C3 | `src/workflow/discovery/render.ts:32` |
| `discovery/workflow-skills.ts` | Writes a skill for each workflow an agent may start into every tool's skills root, and leaves out workflows whose skill would name one that cannot start. | `deployWorkflowSkills`, `shadowedWorkflowSkills`, `mayBeGeneratedSkill` | C3 | `src/workflow/discovery/workflow-skills.ts:202` |

## conformance/ (6 files, C3 Workflow engine)

| File | Role | Main exports | Component | Citation |
|------|------|--------------|-----------|----------|
| `conformance/confined.ts` | Scenario table for prompt steps confined to a directory (`workspace: { confined }`) and the `can.confined` offers that take them. | `confinedConformanceScenarios` | C3 | `src/workflow/conformance/confined.ts:78` |
| `conformance/delivery.ts` | Scenario table for delivery cases (pull requests opened or reported) run against a fake provider, with a workflow YAML per case. | `workflowDeliveryConformanceScenarios`, `fixCiConformanceScenarios`, `deliveryConformanceWorkflow` | C3 | `src/workflow/conformance/delivery.ts:50` |
| `conformance/git.ts` | Scenario table for git-level cases: a bare origin, a second clone, and the run's base and step commits checked against origin. | `workflowGitConformanceScenarios`, `GitConformanceScenario`, `GitConformanceName` | C3 | `src/workflow/conformance/git.ts:182` |
| `conformance/place.ts` | Scenario table for place cases, with the checkout files on `main` that every place scenario shares. | `workflowPlaceConformanceScenarios`, `PLACE_CHECKOUT_FILES` | C3 | `src/workflow/conformance/place.ts:129` |
| `conformance/primitives.ts` | Scenario table for generic workflow keys, such as `continue_on_failure`, that no single feature owns. | `primitiveConformanceScenarios` | C3 | `src/workflow/conformance/primitives.ts:53` |
| `conformance/run.ts` | Scenario table for engine-level runs (reports, loops, approvals, sub-workflows, scoring), each checked against the run's persisted state. | `workflowConformanceScenarios` | C3 | `src/workflow/conformance/run.ts:279` |

## Summary

- Files: 51 (runtimes 17, steps 3, fleet 8, place 14, discovery 3, conformance 6).
- Citations: 51, one per file.
- Open purposes: 0.

## Not verified

- Function bodies were not read. Each role sentence comes from top comments, section banners, export names and signatures.
- Component assignment for `steps/`, `fleet/`, `place/`, `discovery/` and `conformance/` is by folder and by the C3 mapping of `src/workflow/` in `08_Workflow_Engine_Design.md`. No per-file check against a component entry was made.
- Caller and import graphs were not traced, so no fan-in or fan-out is stated.
- `runtimes/host.ts` and `runtimes/tool-caller.ts` roles rest on their comments and on the call from `host.ts` to `createToolCaller`.
- `place/place.ts` re-exports several helpers (lines 50 to 52). Only the main exports are listed.
- `place/record.ts` role was taken from the `PlaceRecord` kinds in its comments. The on-disk location was not checked.
- `conformance/run.ts` (961 lines) was sampled at its scenario names (lines 279 to about 400) and its YAML constants. Individual scenarios were not read.
- `fleet/` behaviour under failure (guardian, fence timing) rests on header comments, not on tests or runs.
- Main-export choice is a judgment per file, and the list is not exhaustive.
- The working tree was reported clean at start. No file in the repository was modified.
