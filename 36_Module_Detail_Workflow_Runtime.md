# Module Detail: Workflow Runtime Folders
<!-- search-anchor: Module Detail: Workflow Runtime Folders, sources.ts, record.ts, place.ts, login.ts, runtime-steps.ts, locate.ts, attempt.ts, cancelled.ts, definitions.ts, member.ts, stopCancelledAttempts, workspace_base, endLogin, push_failed, cancelRun, folderRevision, openRuntime, runtime_failed, bad_option, pinSandboxProfile, pinFolder, seedToolHome -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for workflow runtimes, steps, fleet, place, discovery. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Detail reference for the files listed in [25 Module Index: Workflow Runtime Folders](./25_Module_Index_Workflow_Runtime.md). The index gives each file's role; this page gives the internal detail: data paths, constants, failure conditions, state paths, and callers.

## Scope and method

- **Scope.** The 51 non-test files under `src/workflow/` in `runtimes/` (17), `steps/` (3), `fleet/` (8), `place/` (14), `discovery/` (3) and `conformance/` (6). `drivers/` is excluded.
- **Commit baseline.** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (branch `main`).
- **Citations.** Repo-root relative `file:line`. Every cited line was checked with Read. Caller sites were found by grep for the export name and each shown line was checked with Read.
- **Not traced.** A completion pass read the bodies and call sites that the earlier passes had left open. Their facts are in each file's section, and no open item remains. The files are not read line by line. The largest (`fleet/member.ts` 1,562 lines, `runtimes/attempt.ts` 1,447, `place/place.ts` 1,323, `fleet/owner.ts` 1,272) are covered by their exports and the states they handle, so a behavior that no section states is not established.
- **Read-only.** No repository file was changed, no command wrote to `~/.teamai` or a team repo, and no workflow was started.

## Contents

- runtimes/: attempt.ts, cancelled.ts, composed.ts, definitions.ts, entry-identity.ts, held.ts, host.ts, layers.ts, locate.ts, login.ts, protocol.ts, resource-folder.ts, retry-command.ts, sandbox-profiles.ts, sources.ts, stdio.ts, tool-caller.ts
- steps/: git-locks.ts, prompt.ts, runtime-steps.ts
- fleet/: beats.ts, fence.ts, gate.ts, guardian-mode.ts, guardian-stop.ts, member.ts, owner.ts, record.ts
- place/: adopted.ts, clone.ts, created.ts, data.ts, overlay.ts, place.ts, reader.ts, record.ts, role-copy.ts, setup.ts, team.ts, team-without.ts, worktree-snapshot.ts, writer.ts
- discovery/: generated-marker.ts, render.ts, workflow-skills.ts
- conformance/: confined.ts, delivery.ts, git.ts, place.ts, primitives.ts, run.ts

## Completion pass coverage

Every open item the earlier pass listed was read in this pass. Each one's facts sit in the section of the file it concerns: `pinSandboxProfile`, `pinFolder` and `folderRevision` (`runtimes/sandbox-profiles.ts`), the `sources.ts:386` call and the body of `openRuntime` (`runtimes/sources.ts`), `runtimePrompter` (`steps/runtime-steps.ts`), the push after `team.ts:281` (`place/team.ts`), the adopted-worktree claim (`place/adopted.ts`), the separate `openWorktree` in `src/utils/branch-worktree.ts` (`place/created.ts`), `answerCallTool` (`runtimes/host.ts`, already there), and the consumers of the conformance tables (`conformance/confined.ts`, `conformance/primitives.ts`). None of that remains unread.

## runtimes/attempt.ts

Role: the per-attempt record on a step runtime and the `AttemptRun` the engine drives.

- **Record file.** `attempts/<attempt>/runtime.json` under the run's attempts directory. The path is built at `src/workflow/runtimes/attempt.ts:149-156` (`attemptRuntimePath` calls `attemptRuntimeFile`, which joins `runtime.json`). The header says each op id is written before its request is sent, so a killed teamai resends the same id or reattaches (`attempt.ts:30-35`).
- **Two record shapes.** An external-runtime record (`AttemptRuntimeRecordSchema`, `attempt.ts:84-144`) holds `runtime`, `entry`, `resource`, `sameName`, `driver`, `sources`, `phase`, `open`, `exec`, `setup`, `prompt`, `heldFor`, `toolHome`, `sessionHome`, `display`, `closeFailed`, `openFailed`. An in-process record is a strict object `{ runtime, driver, inProcess: true, sessionHome? }` (`attempt.ts:163-173`). `AttemptRecordSchema` is their union (`attempt.ts:176`).
- **Phases.** `PHASES = opening, ready, running, collected, closed` (`attempt.ts:64`).
- **Placement result.** `AttemptPlacement` is `external`, `in_process`, `unrecorded` or `unreadable` (`attempt.ts:182-186`). `readAttemptPlacementAt` (`attempt.ts:234-246`) maps a recorded file to one of them. `readAttemptRecordAt` (`attempt.ts:214-226`) returns `unrecorded` on `ENOENT` (`attempt.ts:220`) and `unreadable` on a JSON or schema failure, with the reason `it is not a runtime record this teamai knows` (`attempt.ts:225`).
- **Writes.** `recordInProcessAttempt` writes an in-process record (`attempt.ts:189-191`). `recordInProcessSessionHome` rewrites it with `sessionHome` and only for an in-process record (`attempt.ts:198-206`). `releaseAttemptRuntime` writes the closed form (`attempt.ts:272-274`). `closedRecord` sets `phase: 'closed'` and drops `heldFor` (`attempt.ts:277-278`).
- **Clearing.** `local-driver.ts:376` removes the record file with `fs.rm(..., { force: true })`. Nothing else in these lines deletes it.
- **Tool home.** `attemptToolHome` returns `attempts/<attempt>/tool-home/<tool>` (`attempt.ts:295-297`).
- **Session store.** `attemptSessionStore` returns undefined when the run or attempt id does not parse (`attempt.ts:307`). Otherwise it reads the external `toolHome ?? sessionHome`, or the in-process `sessionHome` (`attempt.ts:309`).
- **Masking.** `maskAttemptResults` calls `AttemptResult.mask` on every attempt's result path (`attempt.ts:282-292`, mask call at `attempt.ts:291`).
- **Exec tools.** `EXEC_RUNTIME_TOOLS = claude, codex, codebuddy` (`attempt.ts:40`). The comment says these tools have one session-home variable (`attempt.ts:38-39`).
- **Model choices.** `MODEL_CHOICES` (`attempt.ts:480-485`): claude copies `settings.json` keys `model`, `effortLevel`, `modelSettings`; codex copies `config.toml` keys `model`, `model_reasoning_effort`; codebuddy is `undefined` (none copied, comment at `attempt.ts:483`).
- **Model choice write.** `seedMemberModel` skips when the target exists (`attempt.ts:498`). It writes with `flag: 'wx'` (`attempt.ts:517`). A bad member file logs a warning and returns (`attempt.ts:507`).
- **Session seed.** `seedToolHome` copies an earlier attempt's own tool home with `copyRegularTree`, `existing: 'keep'`, and a filter that leaves out the login file (`attempt.ts:454-473`, copy at `attempt.ts:467`).
- **Constants.** `STOP_WAIT_MS = 15_000`, the wait for a restarted exec to stop (`attempt.ts:601`).
- **Failure shape.** `runtimeFailure` returns code `runtime_failed` (`attempt.ts:603-605`). A stop the runtime could not confirm is `CANCEL_FAILED`, and `isStopRefused` checks it (`attempt.ts:616-618`).
- **Entry point.** `attemptRun` (`attempt.ts:625-627`) builds the attempt through `attemptThrough` with `attemptSends(runtime)`.
- **Held places.** `HeldPlace` (`attempt.ts:445`) groups `conversationOf, hold, holdsOn, toRelease`. `holdsOn` is true only for an external, launches-agents, keeps-conversations entry that is not through another (`attempt.ts:368-370`). The state comment at `attempt.ts:355-359` lists the transitions `reported -> held -> closed`.

Callers (checked by Read):
- `attemptRun`: `src/workflow/drivers/local/local-driver.ts:814` (creates the attempt per lease).
- `readAttemptPlacement`: `src/dashboard/workflow-runs.ts:542`, `src/workflow/drivers/local/local-driver.ts:368`.
- `isPlaceLeftOpen`: `src/workflow/run-controls.ts:783`.
- `attemptSessionStore`: `src/session-flow/session-publish.ts:221`, `src/scorers/scoring-evidence.ts:145`.
- `seedToolHome`, `seedMemberModel`: `src/workflow/steps/prompt.ts:420` (`seedToolHome`) and `src/workflow/steps/prompt.ts:423` (`seedMemberModel`).

## runtimes/cancelled.ts

Role: stops what a killed driver left on step runtimes during `workflow cancel`.

- **Header contract.** `cancelled.ts:21-32`: the cancel holds the run lock, stops each attempt, brings the place's work back, closes the place, then writes back and releases the login (`endLogin`). An attempt it cannot stop keeps its place, record and login, and the next cancel retries. A skill runner's attempt is left to the runner (`cancelled.ts:30-32`).
- **Runner type.** `RunnerHolding` is the injected check for a live skill runner (`cancelled.ts:39`).
- **Main function.** `stopCancelledAttempts` (`cancelled.ts:49-131`):
  - reads the run state; returns `undefined` when the state is `missing` or `corrupt` (`cancelled.ts:51-53`).
  - collects `leased` attempts from steps (`cancelled.ts:54`) and `cancelledAttempts` from the state (`cancelled.ts:57`).
  - an attempt with a live runner is recorded as runner-owned and skipped; the log at `cancelled.ts:83` names the `teamai workflow report ... --driver skill` command.
  - an attempt without a runner runs `stopLeftInProcess` (`cancelled.ts:72`). A `kept` answer goes to `stopped.running` (`cancelled.ts:74-76`).
  - a step failed with `runtime_lost` or `CANCEL_FAILED` gets a retry pointer (`cancelled.ts:96-97`).
  - checkout is `existingCheckout(state) ?? process.cwd()` (`cancelled.ts:89`).
  - masks results with `maskAttemptResults` and the known secrets (`cancelled.ts:106`).
  - a login still held after an unconfirmed stop logs the `--release` instruction (`cancelled.ts:120`).
- **Result type.** `StoppedAttempts` has `status`, `closed`, `released`, `running` (`cancelled.ts:137-143`).
- **Scan.** `placesMaybeHeld` reads each `runtime.json` under the runs directory through `readAttemptPlacementAt` (`cancelled.ts:172-192`, read at `cancelled.ts:185`). `namesIn` returns `[]` on `ENOENT` and rethrows other errors (`cancelled.ts:194-201`).
- **Left in process.** `LeftInProcess` is `ended`, `kept` or `on_runtime` (`cancelled.ts:231`). `stopLeftInProcess` runs `stopRecordedGroup` on the attempt directory (`cancelled.ts:240`). A record that is not in-process or unrecorded returns `on_runtime` (`cancelled.ts:243`). With no live process it ends the logins (`cancelled.ts:245-248`). With a live process it warns and returns `kept` (`cancelled.ts:251-260`).
- **Logins.** `endLeftLogins` loops over `LOGIN_TOOLS` (`cancelled.ts:269-271`). `endLeftLogin` calls `endLogin` (`cancelled.ts:275`) and warns on `notBack` (`cancelled.ts:279`).
- **Held places.** `releaseHeldPlaces` closes each record from `HeldPlace.toRelease`, using the live runtime or `stopOnRecordedDriver` (`cancelled.ts:298-302`). `closedForOffer` turns the kept failures into one clause (`cancelled.ts:313-316`).
- **Single-attempt stop.** `stopLeftAttempt` returns the reason only when the attempt is still `running` (`cancelled.ts:450-454`).
- **Release.** `releaseAttempt` ends the logins, then calls `releaseAttemptRuntime` when the phase is not `closed` (`cancelled.ts:461-466`). It logs the release at `cancelled.ts:467`.

Callers (checked by Read):
- `stopCancelledAttempts`: `src/workflow-commands.ts:1374`, `src/workflow/run-controls.ts:394`, `src/workflow/fleet/member.ts:1160`.
- `stopLeftAttempt`: `src/workflow/run-controls.ts:796`, `src/workflow/drivers/local/local-driver.ts:401`, `src/workflow/fleet/member.ts:443`.
- `placesMaybeHeld`: `src/uninstall.ts:3971`.
## runtimes/composed.ts

Role: `use: <inner>, through: <outer>` as one step runtime (header `composed.ts:9-19`).

- **Name.** The composed runtime is named `composedName(inner, outer)`, i.e. `"<inner> through <outer>"` (`entry-identity.ts:57-59`, used at `composed.ts:124`).
- **Option split.** `nestedOptions` rejects any key that is neither runtime's, with `bad_option` at the caller (`composed.ts:103-105`). Each side's options must parse as a `RuntimeOptions` mapping (`composed.ts:109-111`).
- **Prepared modes.** `PREPARED_MODES = clone, team` (`composed.ts:20`). The outer prepares these workspace modes, and `composedOffer` merges them into the offer (`composed.ts:38-41`, comment at `composed.ts:29-37`).
- **Init.** The outer inits first. If it fails, its result is returned (`composed.ts:143-145`). The inner then inits with `credentials: { env: Object.keys(innerCredentials), logins: [] }` (`composed.ts:146`). The result is `composedOffer(outer, inner)` (`composed.ts:148`).
- **State held in memory.** Three `Map`s are created per composed runtime (`composed.ts:126-132`): `ranBy` (op to runtime, so a cancel reaches the right part), `openedWith` (the prompt's credentials and `unset` by the outer's handle), and `toolHomeOf` (the attempt's tool home by the outer's handle). The header says `openedWith` lives in memory only (`composed.ts:127-128`).
- **Handle.** Open reports a JSON handle `{ outer: <handle> }`, or `{ outer, innerOpening: true }` while the inner is still opening (`composed.ts:155-158`). `handleOf` parses it and returns undefined on failure (`composed.ts:88-96`).
- **Cancel.** An op recorded in `ranBy` goes to that runtime. Otherwise both inner and outer are cancelled (`composed.ts:237-243`).
- **Collect.** Collects the inner first when the handle names one, then the outer (`composed.ts:245-259`). An unparseable handle fails with `runtime_protocol` through `unknownHandle` (`composed.ts:134`, `composed.ts:248`).
- **Reattach.** An unparseable handle returns `gone` (`composed.ts:265`). A `finished` inner op is given the attempt's tool home as its session home (`composed.ts:277-281`). `partGone` names the part that no longer knows its share (`composed.ts:290`).
- **Close.** An `innerOpening` handle is closed with `runtime_lost` (the message at `composed.ts:300`), since the inner's place was never recorded. The outer stays open unless the inner confirmed its close or the person released the attempt (`composed.ts:305`). The outer's close runs next (`composed.ts:306`). `openedWith` and `toolHomeOf` are cleared only when the outer's close is `ok` (`composed.ts:308-311`).
- **Caller.** `composedStepRuntime` is called from `src/workflow/runtimes/sources.ts:578`.

## runtimes/definitions.ts

Role: finds and parses a driver definition YAML.

- **Search order.** Header `definitions.ts:17-22`: the member's `~/.teamai/drivers/<name>.yaml`, then the team repo `drivers/` and `drivers/<namespace>/`, then the user-scope team repo when the start is in a project, then teamai's shipped `drivers/` with the `teamai-` prefix. `--driver host` is built in.
- **Name rules.** `RUNTIME_NAME` regex (`definitions.ts:25`). `definitionName` refuses reserved names (`definitions.ts:34`) and the names `local`, `skill`, `none` (`definitions.ts:39-44`).
- **Entry schema.** `RuntimeEntrySchema` is strict, with `use`, `through`, `sandbox`, `options` (`definitions.ts:60-65`). Refinements: `through` may not equal `use` (`definitions.ts:66`), `fleet` may not be combined with `through` (`definitions.ts:68`), and `sandbox` needs `use: sandbox` or `through: sandbox` (`definitions.ts:69`).
- **Definition schema.** `schemaVersion` must be the literal `v1alpha1` (`definitions.ts:72`). `tool` is optional with min length 1 (`definitions.ts:76`). `runtimes` is non-empty (`definitions.ts:78`). The object is strict (`definitions.ts:79`).
- **Constant.** `SANDBOX_RUNTIME = 'sandbox'` (`definitions.ts:53`).
- **Type of source.** `DefinitionSource` is `personal | team | shipped | builtin` (`definitions.ts:84`). `SOURCE_OF` maps layers to it (`definitions.ts:157`).
- **Failure shape.** `invalid()` returns code `driver_invalid` with a fix instruction (`definitions.ts:112-114`). `parseDriverDefinition` fails on a non-YAML text (`definitions.ts:123`), on a schema issue (`definitions.ts:131`), and on a name that is not the file or folder stem (`definitions.ts:137`).
- **Folder form.** The marker is `DRIVER.yaml` (`definitions.ts:100`, from `FOLDER_MARKERS.drivers.marker`). `definitionFile` returns the folder's marker when the item is a folder (`definitions.ts:160-162`).
- **Refusals.** `refusalOf` maps each layer refusal to a code. `driver_namespace_conflict` covers duplicates and two namespaces (`definitions.ts:180-188`). `driver_invalid` covers linked dirs and folders, held links, unreadable and missing markers (`definitions.ts:189-198`).
- **Host.** `HOST_DEFINITION` has no runtimes (`definitions.ts:208-213`). `hostDriver` reads nothing from the member's or team's `host.yaml`, and lists them in `unread` (`definitions.ts:220`, `definitions.ts:232`).
- **Entry point.** `resolveDriver` (`definitions.ts:239-273`). It loads the user config only when the scope is `project` (`definitions.ts:240`). It returns `driver_not_found` for an unusable name (`definitions.ts:245`) and for a missing definition, with a message that depends on `personal` (`definitions.ts:264-272`).
- **Callers.** `src/default-driver.ts:52`, `src/workflow-commands.ts:649`.

## runtimes/entry-identity.ts

Role: a digest that says which driver entry holds an attempt's place.

- **Identity fields.** `RuntimeEntryIdentity` has `name`, `digest`, `resource`, `sameName` (`entry-identity.ts:17-22`).
- **Digest.** `of()` hashes canonical JSON of `use`, `through`, `sandbox`, `options` and the member's `workflows.drivers.<driver>.runtimes` entries (`entry-identity.ts:67-80`). `resource` hashes the resolved resources (`entry-identity.ts:81`). `sameName` gives the entry's position among entries with the same name (`entry-identity.ts:82`).
- **Holds test.** `holds()` matches by digest, or by runtime name only when that name is unique now and was unique when the attempt ran (`entry-identity.ts:96-98`).
- **Changed test.** `isChangedSince` needs a recorded digest (`entry-identity.ts:113-115`). `isAsRan` also compares `resource` when the record has one (`entry-identity.ts:104`).
- **Refusals.** `find()` returns a `why` string in four cases: no entry uses the runtime (`entry-identity.ts:127`), `sameName.of > 1` (`entry-identity.ts:129`), a repeated entry whose digest changed (`entry-identity.ts:131`), and a repeated entry with no digest in the record (`entry-identity.ts:133`).
- **Schema.** `SameNameSchema` requires positive integers `at` and `of` (`entry-identity.ts:39`).
- **Export object.** `RuntimeEntryIdentity = { of, holds, isChangedSince, find, entryOf }` (`entry-identity.ts:148`).
- **Callers.** `RuntimeEntryIdentity` is imported by `runtimes/attempt.ts:23` and `runtimes/cancelled.ts:14`.

## runtimes/held.ts

Role: `runs/<run>/held.json`, the record of ready steps each runtime held back.

- **Path.** `runs/<run>/held.json` under `runsDir(config)` (`held.ts:26-27`).
- **Schema.** `HeldStepsSchema` has `driver` and `runtimes[]`, each with `runtime` and `held[]` of `{ step, reason }` (`held.ts:16-22`).
- **Read.** `readHeldSteps` parses the file and returns `undefined` on any error, including a missing file (`held.ts:30-36`).
- **Write.** `writeHeldSteps` writes atomically when any runtime holds a step (`held.ts:40`). Otherwise it removes the file with `force: true` (`held.ts:41`).
- **Callers.** `src/workflow/drivers/local/local-driver.ts:1367` and `:1412` (`writeHeldSteps`), `src/dashboard/workflow-runs.ts:514` (`readHeldSteps`).

## runtimes/host.ts

Role: the `host` step runtime, which runs inside teamai's process.

- **Options.** `checkHostOptions` rejects any option key with `bad_option` (`host.ts:145-148`). `init` calls it and returns `launchesAgents: false` (`host.ts:239-243`).
- **Answer timeout.** `answer` gives the call `idleLimit(config)` (`host.ts:87`). A failed idle limit returns `failed` (`host.ts:89`). The timeout is `expiresAt - now`, with a floor of 1 ms (`host.ts:94`).
- **Failure codes.** `FAILURE_OF` maps call error kinds to workflow codes, for example `no_tool` to `tool_unavailable` and `call_failed` to `tool_failed` (`host.ts:41-48`).
- **Tool choice.** `answerCallTool` returns the tool a call would pick, or `undefined` on `CallError` (`host.ts:58-65`).
- **Exec.** Each exec runs in a detached process group on non-Windows (`host.ts:165`). The group's directory is the attempt directory (`host.ts:253`, `host.ts:184-187`). A place it did not open fails with `runtime_protocol` (`host.ts:187`). Stdout is kept in memory and bounded with `boundedStdout` when it ends (`host.ts:219`).
- **Open.** An invalid run or attempt id fails with `runtime_protocol` (`host.ts:249`). The handle is `host-<run>-<attempt>` (`host.ts:251`). The group directory is recorded in a `Map` (`host.ts:253`).
- **Prompt.** `prompt` always fails with `runtime_protocol`, because the host launches no prompt tool (`host.ts:262-264`).
- **Reattach.** A known handle returns `alive` with its ops, otherwise `gone` (`host.ts:278-280`).
- **Close.** Removes the handle and its ended results from memory (`host.ts:282-289`).
- **Retained state.** Outcomes are kept only while this process lives (`host.ts:154`). A later teamai finds every handle `gone`.
- **Callers.** `hostStepRuntime` is called from `src/workflow/fleet/owner.ts:390` and `src/workflow/drivers/local/local-driver.ts:723`. `answerCallTool` is imported by `src/workflow/drivers/local/local-driver.ts:26` and called at `src/workflow/drivers/local/local-driver.ts:1331`, only when a usage limit is held.

## runtimes/layers.ts

Role: the three-layer lookup for driver, runtime and sandbox resources.

- **Layout rule.** Header `layers.ts:10-16`: `<kind>/<name>.yaml` or `<kind>/<name>/` with a marker, in `~/.teamai/<kind>/`, then the team repo `<kind>/` (and `<namespace>/`), then teamai's package. The first layer that holds a name decides.
- **Personal dirs.** `PERSONAL_DIRS` (`layers.ts:20`). `personalDir` joins them under `getTeamaiHomeDir()` (`layers.ts:30-32`).
- **Prefix.** `SHIPPED_PREFIX = 'teamai-'` (`layers.ts:23`).
- **Names.** `namesOf(asked)` returns `[asked, teamai-asked]` unless the name already has the prefix (`layers.ts:43-45`).
- **Types.** `Layer` is `personal | team | teamai` (`layers.ts:28`). `LayerRefusal` lists the refusal kinds (`layers.ts:64-76`). `LayerFind` is `found`, `refused` or `missing` (`layers.ts:78`).
- **Marker check.** For a name with no team hit, the lookup checks each namespace folder for a folder with no marker (`layers.ts:152-156`). A no-marker refusal is returned there (`layers.ts:155`).
- **Team folder checks.** A folder found in the team repo is scanned with `firstLink`. An unreadable folder refuses with `unreadable` (`layers.ts:168-170`). A link inside it refuses with `holds-link` (`layers.ts:172`).
- **Lookup order.** `findInLayers` walks names in order, and for each name walks the layers: personal (when `personal`), each team config, teamai (when `teamai`) (`layers.ts:196-217`). A refusal or a teamai hit is returned at once (`layers.ts:209`). Otherwise the result carries `replaces` (`layers.ts:210-212`).
- **Callers.** `findInLayers` is called from `runtimes/definitions.ts:247`, `runtimes/locate.ts:313`, `runtimes/sandbox-profiles.ts:156`.

## runtimes/locate.ts

Role: locates a runtime by its `use` name, checks team acceptance, and pins a copy.

- **Marker schema.** `RuntimeMarkerSchema` has `protocol` (int), `entry` (a file path string, `{ command }`, or `{ bin }`), and an optional `exec` flag (`locate.ts:39-47`).
- **Built-ins.** `BUILT_IN_RUNTIMES = { tools, local -> tools, fleet }` (`locate.ts:95`). `builtInRuntime` returns them (`locate.ts:103-104`).
- **Trust kinds.** `RuntimeTrust` is `none`, `folder` (with `dir` and optional `copy`), or `command` (`locate.ts:60`).
- **Launch kinds.** `RuntimeLaunch` is `node` (file) or `executable` (`locate.ts:53`).
- **Reserved uses.** `skill` and `host` return `runtime_not_found` (`locate.ts:305-311`).
- **Missing name.** `runtime_not_found` names `runtimes/<use>.yaml` as the fix (`locate.ts:328-334`).
- **Trust file.** `trustFile()` is `<getTrustDir()>/runtimes.json` (`locate.ts:345-347`). A member's acceptance of a team step runtime at a revision is written by `acceptFolder` (`src/workflow/runtimes/locate.ts:536`), not into `tools.json`. `readTrust` returns `{ accepted: [] }` on any read or parse error (`locate.ts:349-355`).
- **Terminal question.** `askAtTerminal` reads one line from stdin and returns true only for `y` or `yes` (`locate.ts:361-365`). It returns `undefined` when the question is closed (`locate.ts:366-367`).
- **Pinned copy.** `runtimeCopies` is `<getDataHome>/workflows/runtime-copies` (`locate.ts:387-388`). A copy is named `<pid>-<host>-<random>` (`locate.ts:464`). `removeOrphanCopies` removes copies whose process is gone (`locate.ts:403-410`).
- **pinRuntime.** Only a `folder` trust with an `executable` launch is copied (`locate.ts:422`). A copy failure returns `runtime_not_found` (`locate.ts:427`). The copy's revision is recomputed (`locate.ts:432`).
- **pinFolder.** Copies with `copyRegularTree` (`locate.ts:474`). A link in the copy refuses it (`locate.ts:480-484`). A failed copy is removed (`locate.ts:467-468`).
- **Acceptance.** `acceptRuntime` returns ok for `builtin` and `trust.kind === 'none'` (`locate.ts:500-506`). A `command` trust goes through `acceptTeamCommand` (`locate.ts:515-522`). A refusal of an unanswered question returns `interrupted` (`locate.ts:376-378`), otherwise `runtime_not_accepted`. A `folder` trust goes to `acceptFolder` (`locate.ts:526`).
- **Unattended.** `isRuntimeAccepted` runs `acceptRuntime` in `unattended` mode with `canAsk: false` (`locate.ts:490-491`).
- **Callers.** `locateRuntime`: `src/default-driver.ts:60`, `runtimes/sources.ts:8` (import). `pinRuntime`: `runtimes/sources.ts:372`. `acceptRuntime`: `src/default-driver.ts:64`.

## runtimes/protocol.ts

Role: parses the lines a step runtime writes, under protocol 1.

- **Shown type.** `Shown` is `none`, `shown` or `dropped` (`protocol.ts:12`).
- **Display isolation.** `ShownSchema` parses a display apart from its event. A bad display becomes `dropped` with a reason, and does not fail the line (`protocol.ts:14-20`).
- **Parse.** `parseRuntimeLine` returns `ok: false` for a line that is not JSON (`protocol.ts:36-38`). It returns `ok: false` for a message that does not match, and names unknown keys when there are any (`protocol.ts:40-47`).
- **Unknown keys.** `unknownKeys` collects `unrecognized_keys` from the Zod issues, through unions (`protocol.ts:51-57`).
- **Caller.** `parseRuntimeLine` is called by `runtimes/stdio.ts:223`. On failure, `stdio.ts` kills the runtime (`stdio.ts:225-227`).

## runtimes/resource-folder.ts

Role: lists a resource folder and hashes its revision.

- **Listing.** `folderEntries` walks the folder without following links (`resource-folder.ts:13-27`). Its header says a linked folder is not walked (`resource-folder.ts:9-12`). The output is sorted (`resource-folder.ts:26`).
- **First link.** `firstLink` returns the first symbolic link, by relative path (`resource-folder.ts:30-40`). A read failure returns `ok: false` (`resource-folder.ts:35-36`).
- **Revision.** `folderRevision` hashes, per entry, its relative path, `link` or `file`, the executable bit, and the byte length, followed by the body (`resource-folder.ts:47-61`). A link is hashed as its target path (`resource-folder.ts:56`). Directories are skipped (`resource-folder.ts:54`).
- **Callers.** `firstLink` from `runtimes/layers.ts:8` and `runtimes/locate.ts:22`. `folderRevision` from `runtimes/locate.ts:222` and `:432`. `folderEntries` from `runtimes/locate.ts:546`.

## runtimes/retry-command.ts

Role: builds the shell command a failure message tells the member to run.

- **Step argument.** `stepArgument` leaves a step name bare if it matches `^[A-Za-z0-9_.-]+$`, else single-quotes it (`retry-command.ts:4-6`).
- **Retry command.** `retryCommand` returns `teamai workflow retry <run> <step>` (`retry-command.ts:9-11`).
- **Resume or publish.** `resumeOrPublish` returns the resume and publish commands (`retry-command.ts:14-16`).
- **Retried codes.** `RETRIED_CODES = usage_limited, daemon_restarted` (`retry-command.ts:19`). `withRetry` appends the retry command only for these codes (`retry-command.ts:25-27`).
- **Callers.** `retryCommand`: `src/workflow/engine.ts:407`, `src/workflow/pr-delivery.ts:325`, `src/workflow/runtimes/cancelled.ts:384`. `resumeOrPublish`: `src/workflow-commands.ts:129`. `withRetry`: `src/workflow/confined-step.ts:175`, `src/workflow/steps/runtime-steps.ts:9` (import).

## runtimes/stdio.ts

Role: an external step runtime over stdin and stdout JSON lines.

- **Constants.** `DISPOSE_WAIT_MS = 2000` (`stdio.ts:14`). `EXITED_DRAIN_MS = 1000` (`stdio.ts:20`). `ANSWER_WITHIN_MS = 15_000`, exported (`stdio.ts:27`). `NOTICE_SHOWN = 2000` (`stdio.ts:30`). `ATTENDED_INIT_WITHIN_MS = 10 * 60_000` (`stdio.ts:52`).
- **Terminal states.** `OP_ENDS` lists `ready, exited, finished, woken, cancelled, failed` (`stdio.ts:33`).
- **Stdout.** `wholeStdout` returns the streamed text when the exited stdout is cut to the protocol bound (`stdio.ts:40-46`).
- **Deadline timers.** `atDeadline` returns a no-op for an undefined deadline (`stdio.ts:59`). A deadline beyond `MAX_TIMER_MS` is not timed (`stdio.ts:63`).
- **Dead connection.** `die` sets `dead` with `runtime_exited`, adds the last stderr lines, fails the waiters, and sends SIGKILL (`stdio.ts:169-182`, kill at `stdio.ts:181`).
- **Unanswered.** `unanswered` fails every waiter with `runtime_unanswered` (`stdio.ts:185-196`).
- **Per-op timer.** `listen` fails an op with `runtime_unanswered` after `ANSWER_WITHIN_MS` (`stdio.ts:203-215`, timer at `stdio.ts:209-211`). A `display` event does not clear the timer (`stdio.ts:205`).
- **Send.** Writes one JSON line to stdin, and only while the connection is alive (`stdio.ts:217-219`).
- **Receive.** A line that fails `parseRuntimeLine` kills the connection through `die` (`stdio.ts:223-227`). An `error` line with no pending request logs a warning (`stdio.ts:256`). Otherwise it fails everything (`stdio.ts:257`).
- **Notice.** A `notice` line is redacted with the known secrets and cut to `NOTICE_SHOWN` (`stdio.ts:246-250`).
- **Caller.** `stdioStepRuntime` is called from `src/workflow/runtimes/sources.ts:419-420`.

## runtimes/tool-caller.ts

Role: calls an AI tool for one reply, retrying a reply that holds no value.

- **Timeout.** `DEFAULT_TIMEOUT_MS = 600_000` (`tool-caller.ts:18`).
- **Retry cap.** `DEFAULT_REPLY_RETRIES = 1` (`tool-caller.ts:59`). The cap is `retries` only when the tool's call has `resume`, else 0 (`tool-caller.ts:223`).
- **Deadline.** Retries share one deadline built from `options.timeout` (`tool-caller.ts:225`).
- **Retry prompt.** `retryPrompt` asks again with the previous text (`tool-caller.ts:62-63`). The loop runs while no reply is extracted and a session exists (`tool-caller.ts:231`).
- **Retry failure.** A `CallError` on a retry keeps the earlier answer (`tool-caller.ts:236-241`).
- **Errors.** `CallError` codes: `override_invalid` on an unreadable config (`tool-caller.ts:88`) or a bad tool setting (`tool-caller.ts:129`, `tool-caller.ts:137`); `home_gone` (`tool-caller.ts:109`); `no_tool` when nothing on PATH (`tool-caller.ts:164`); `call_failed` for a stopped call (`tool-caller.ts:202`); the adapter's own code for a failed call (`tool-caller.ts:204`).
- **Pick cache.** `picked` is a map from the first member tool to the pick, and only a successful pick stays (`tool-caller.ts:170-179`).
- **Export.** `callTool`, `callForReply`, `toolFor` (`tool-caller.ts:257`). The host runtime passes `retries: 1` explicitly (`src/workflow/runtimes/host.ts:105`), so an answer step sets the reply retry count itself rather than taking the default.
- **Callers.** `createToolCaller` is called from `runtimes/host.ts:60` and `runtimes/host.ts:84`.
## runtimes/login.ts

Role: holds a Codex login for step runtimes under a lock, copies it in, writes it back.

- **Header contract.** `login.ts:16-29`: the login comes from `~/.teamai/logins/codex`, not the member's daily home (`login.ts:18-19`). The lock is per attempt. The lifecycle is take lock, copy `auth.json` into the tool home, run, write back, release (`login.ts:24-25`).
- **Tool set.** `LOGIN_TOOLS = ['codex']` (`login.ts:33`). `LOGIN_FILES = { codex: 'auth.json' }` (`login.ts:38`). `TOOL_NAMES` (`login.ts:40`).
- **Poll constants.** `WAIT_POLL_MS = 500` (`login.ts:43`). `RELEASE_POLL_MS = 20` (`login.ts:46`).
- **Paths.** `loginHome(tool)` is `<teamai home>/logins/<tool>` (`login.ts:56-58`). `loginLockFile` is `logins/<tool>.lock` (`login.ts:81`). `signInLockFile` is `logins/<tool>-sign-in.lock` (`login.ts:178`). `loginWaitFile(attemptDirectory)` is `login-wait.json` in the attempt directory (`login.ts:191`). `release` lock is `logins/<tool>-release.lock` (`login.ts:340`).
- **Lock schema.** `LoginLockSchema` has `run`, `attempt`, `takenAt`, optional `from`, `copied` (hash), `toolHome` (`login.ts:89-96`).
- **Lock write.** The lock is written to a temp file with mode `0600` and `wx` (`login.ts:130`), then renamed into place when replacing (`login.ts:133`) or linked (`login.ts:124-141`).
- **Read.** `readLock` returns `free` on `ENOENT`, `held` on a parsed lock, and `unreadable` otherwise (`login.ts:101-115`). `loginHolder` returns the lock or undefined (`login.ts:118-122`).
- **Hold.** `holdLogin` (`login.ts:205-253`). An unreadable lock fails with `login_held` and is never replaced (`login.ts:220-224`). A missing source login fails with `login_missing` and releases the lock (`login.ts:240-243`). The copy writes `auth.json` into the tool home with mode `0600` (`login.ts:246-247`).
- **Wait.** A held lock by another attempt loops with `WAIT_POLL_MS` (`login.ts:262-263`). An abort returns `login_held` (`login.ts:262`).
- **Sign-in.** `ensureLogin` serialises checks per tool through `lastLoginCheck` (`login.ts:277-279`). An unattended check only reads the file (`login.ts:285-286`). An attended check takes the sign-in lock with `acquireLock` (`login.ts:287-294`). A missing login fails with `credential_missing` (per the doc at `login.ts:271-273`).
- **End.** `endLogin` (`login.ts:391-411`). It returns `wasHeld: false` when another attempt holds the lock, with a `notBack` failure (`login.ts:394`). When a copy exists it writes back with `writeLoginBack` (`login.ts:402`). A file-system failure becomes a `notBack` warning (`login.ts:403-406`). The lock is released in `finally` (`login.ts:410`). The release removes the lock only for the same run and attempt (`login.ts:362`).
- **Ends are the only exit.** The doc comment says `endLogin` is the only way a hold ends (`login.ts:26-27`).
- **Two-home source.** `holdLoginFrom` (`login.ts:471-500`) takes a login from a given home (a Codex judge's own home). It returns no-op release when that home holds no login (`login.ts:480`). It ends a stale hold first when the tool home does not hold the login (`login.ts:486`). Its `release` calls `endLogin` (`login.ts:499`).
- **Callers.** `holdLogin`: `src/workflow/steps/prompt.ts:446`, `src/workflow/runtimes/login.ts:488`. `ensureLogin`: `src/workflow/steps/prompt.ts:441`. `endLogin`: `src/workflow/runtimes/cancelled.ts:275`, `src/workflow/steps/prompt.ts` (import at `prompt.ts:32`). `loginFileOf`: `src/workflow/runtimes/attempt.ts:463` (via import `attempt.ts:22`).

## runtimes/sandbox-profiles.ts

Role: finds, merges options for, and pins a sandbox profile.

- **Layout.** Header `sandbox-profiles.ts:17-18`: `sandboxes/<name>.yaml` or `sandboxes/<name>/` with `SANDBOX.yaml` and files such as a Containerfile.
- **Constants.** `SANDBOX_MARKER` from `RESOURCE_LAYOUTS.sandboxes.marker` (`sandbox-profiles.ts:25`). `DEFAULT_PROFILE = 'default'` (`sandbox-profiles.ts:28`). `PROFILE_OPTION = 'profile'` (`sandbox-profiles.ts:34`).
- **Lookup.** `locateSandboxProfile` (`sandbox-profiles.ts:154-175`). A missing profile returns `sandbox_profile_not_found` with a fix that names `sandboxes/<name>.yaml` (`sandbox-profiles.ts:174-175`). A refused layer returns `sandbox_profile_invalid` (`sandbox-profiles.ts:63`, `sandbox-profiles.ts:125`). A layer with no marker returns `unusable` (`sandbox-profiles.ts:143-144`).
- **Option check.** A profile that sets `profile` is refused, because teamai gives the sandbox runtime that option (`sandbox-profiles.ts:101`).
- **Merge.** `sandboxOptions` (`sandbox-profiles.ts:191-219`) refuses options given inline on the entry with `bad_option` (`sandbox-profiles.ts:203-204`). It returns the profile's options with `profile` set to the profile option (`sandbox-profiles.ts:219`).
- **Callers.** `locateSandboxProfile`: `src/workflow/runtimes/sources.ts:679`, `sandbox-profiles.ts:208`. `sandboxOptions`: `src/workflow/runtimes/sources.ts:347`. `pinSandboxProfile`: `src/workflow/runtimes/sources.ts:386`.
- **Pin.** `pinSandboxProfile` (`sandbox-profiles.ts:227-245`) returns the profile unchanged, with a no-op `remove`, when it has no folder (`sandbox-profiles.ts:228`). With a folder it calls `pinFolder` (`sandbox-profiles.ts:229`, defined at `locate.ts:459`) and reads the copy's revision with `folderRevision` (`sandbox-profiles.ts:235`). The built profile takes the copy as its folder and that revision (`sandbox-profiles.ts:242`), and its `remove` is `pinFolder`'s (`sandbox-profiles.ts:244`). A failed pin is returned as an `invalid` failure, and a copy whose revision cannot be read is removed before the failure (`sandbox-profiles.ts:231-240`).
- **Pin copy.** `pinFolder` (`locate.ts:459-486`) makes its copy under `<data home>/workflows/runtime-copies/`, named `<pid>-<host>-<random>` (`locate.ts:387`, `locate.ts:460`, `locate.ts:464`). Before copying, it removes copies whose teamai process is gone (`locate.ts:461-462`, `locate.ts:403`); a copy named by another host or pid namespace is kept. It copies the tree with `copyRegularTree` (`locate.ts:474`). A copy error returns `{ kind: 'uncopied' }` (`locate.ts:475-476`). A link in the copy returns `{ kind: 'link' }` (`locate.ts:484`), and a folder that cannot be read returns `{ kind: 'unreadable' }` (`locate.ts:482`). Each refusal removes the copy first (`locate.ts:467-470`).
- **Folder revision.** `folderRevision` (`resource-folder.ts:47-60`) is a sha256 over the entries `folderEntries` lists (`resource-folder.ts:13`, sorted, not descending into a linked folder). Directories are skipped (`resource-folder.ts:54`). A link hashes the path it names (`resource-folder.ts:55-56`), and a file hashes its content read without following links (`resource-folder.ts:56`). Each file's header holds its relative path, `link` or `file`, the executable bit, and the byte length (`resource-folder.ts:57`), so any change to the folder is a new revision.
- **Call in `sources.ts`.** `openRuntime` calls `pinSandboxProfile` at `sources.ts:386` for a run or a check, not a stop. When the pin fails, it removes the runtime's own copy and returns the failure (`sources.ts:388-390`).

## runtimes/sources.ts

Role: opens and disposes a definition's runtimes.

- **Entry.** `openDriver` (`sources.ts:607-653`). It resolves the definition (`sources.ts:612`). With a recorded `place` it opens only the entry that holds the place, and a mismatch is `runtime_lost` (`sources.ts:616-619`). It warns about shadowed fleet entries and unread host files on a `run` purpose (`sources.ts:623-629`). A non-AI run skips entries that declare no command (`sources.ts:637`). Each entry opens with `openRuntime` or `openComposed` (`sources.ts:639-641`). A failure disposes the ones already opened (`sources.ts:644`). Each opened external runtime gets an identity from `RuntimeEntryIdentity.of` (`sources.ts:649`).
- **Purpose.** `DriverPurpose = run | stop | check` (`sources.ts:271`).
- **Dispose.** `disposeDriver` calls `dispose()` on each external runtime (`sources.ts:217-218`).
- **Check.** `checkDriver` (`sources.ts:703-710`) opens in `check` purpose with `canAsk: false`, then disposes at once. Its doc says no runtime signs in, writes or launches anything (`sources.ts:699-701`).
- **Sandbox checks.** `sandboxEntryChecks` (`sources.ts:669-684`) lists the sandbox entries of a driver, and for each asks for its profile (`sources.ts:674-678`).
- **Credentials.** `CREDENTIALS_TAKE` text (`sources.ts:56`). The credential schema accepts `<tool>: login` for `LOGIN_TOOLS` and `NAME: env:VARIABLE` (`sources.ts:60-61`). A missing variable returns `credential_missing` (`sources.ts:128`).
- **Composed refusals.** `openComposed` refuses with `driver_invalid` when the inner runs in teamai's process (`sources.ts:550`), when the inner launches no agents (`sources.ts:561`), or when it runs each tool itself (`sources.ts:568`). It opens the outer and inner in order (`sources.ts:534-537`).
- **Run-level refusals.** An external runtime that declares `exec: false` but whose init offers `can.exec: true` returns `runtime_failed` (`sources.ts:475`). The converse is at `sources.ts:484`.
- **Pin and spawn.** `openRuntime` pins the team folder before spawning (`sources.ts:372-375`). A `stdio` runtime is spawned with `process.execPath` for a node launch, or with the executable (`sources.ts:418-420`). The spawned runtime removes its copy when disposed (`sources.ts:422-423`).
- **Sign-in environment.** A `run` purpose with no declared credentials reads sign-in variables from `process.env` (`sources.ts:411`). `stop` purpose sends no credentials (`sources.ts:368`, `sources.ts:416`).
- **Sandbox.** Sandbox options are resolved with `sandboxOptions` for `use: sandbox`, not when stopping inline (`sources.ts:347`).
- **openRuntime.** `openRuntime` (`sources.ts:336-527`) checks the options and refuses a bad one with `bad_option` (`sources.ts:337-338`). The `fleet` built-in goes to `fleetRuntime` (`sources.ts:341`). A sandbox entry's profile is resolved unless a stop carries inline options (`sources.ts:346-347`), and the runtime is located (`sources.ts:350`). A built-in runtime refuses any option (`sources.ts:355-357`). Credential values come from `process.env` (`sources.ts:368`), and a stop sends none. The runtime's copy is pinned (`sources.ts:372`) and accepted (`sources.ts:376`), then the sandbox profile is pinned (`sources.ts:386`). A stop first tries recover mode on its copy and returns that runtime if it recovers (`sources.ts:436-441`); otherwise the runtime starts normally (`sources.ts:446-451`). After `init`, it refuses a login for a runtime that launches agents its own way (`sources.ts:459`), a credential for a runtime that does not offer `can.env` (`sources.ts:466`), an `exec: false` declaration that its init contradicts (`sources.ts:475`), and a runtime that runs no command and takes no prompt (`sources.ts:484`). A started runtime returns as an `external` part (`sources.ts:507`). A failed start returns `bad_option` through the options or `runtime_failed` (`sources.ts:513-516`); a stop that also fails in recover mode says so in the message.
## steps/git-locks.ts

Role: removes git lock files a killed git process left in a place teamai made, and keeps the ones in the member's repository.

- **Place kinds.** `GitLockPlace = clone | worktree | member` (`git-locks.ts:12`).
- **Settle rules.** `settleGitLocks` (`git-locks.ts:20-40`). A `clone` removes every lock under its own `.git` (`git-locks.ts:22-25`). A `worktree` removes the locks in its own git directory (`git-locks.ts:33-35`). It returns the shared repository's locks, except the per-worktree ones (`git-locks.ts:39`). A worktree with no checkout falls back to `membersLocks` (`git-locks.ts:28-29`).
- **Lock names.** `isPerWorktreeLock` matches `index.lock` or an all-caps `*.lock` such as `HEAD.lock` (`git-locks.ts:108-110`).
- **Scan.** `gitLocksIn` keeps `*.lock` files from the top level and `refs/` of a git directory (`git-locks.ts:150-151`).
- **Removal.** `removeLocks` calls `fs.rm(..., { force: true })` on each lock (`git-locks.ts:154-156`).
- **Notice.** `keptLocksNotice` tells the member which locks were kept, and gives a PowerShell or POSIX `rm` command for them (`git-locks.ts:53-58`). It says teamai deletes nothing in the member's checkout.
- **Caller.** `prompt.ts:773` calls `settleGitLocks` only when the step was stopped (`prompt.ts:773`). `prompt.ts:776` calls `keptLocksNotice` with the kept locks. Import at `prompt.ts:15`.

## steps/prompt.ts

Role: runs a prompt step once its place is staged.

- **Tool precedence.** `stepTool` (`prompt.ts:71`, doc `:63-70`): the step's `tool`, then `--tools`, then `workflows.tools` (agent entry, then default), then the runtime's `can.default_tool`, then the member's `TEAMAI_AI_TOOL`, `workflows.tools.default`, then `ai.tool`. A member tool teamai does not launch fails with `tool_unsupported` (`prompt.ts:91-93`).
- **Public choice.** `launchToolFor` returns `tool_unconfigured` when no tool is set (`prompt.ts:120`) and `tool_unsupported` when the chosen tool has no launch target (`prompt.ts:124`).
- **Entry point.** `runPromptStep` (`prompt.ts:282-298`). Its input includes `lease`, `adapter`, `tools`, `archive`, `signal`, `mode`, `staged`, `secrets`, `askPerson`, `onRuntime` (`prompt.ts:282-297`). It returns a `ReportInput` (`prompt.ts:298`).
- **Give up.** The local `giveUp` closure calls `abandonPlace` and appends any unrestored warning (`prompt.ts:299-308`). It builds the failure report with `failureReport` (`prompt.ts:153`, used at `prompt.ts:303`).
- **Interactive refusal.** An interactive step on a step runtime fails with `tool_unsupported` and says to use `--driver local` (`prompt.ts:404`).
- **Tool home.** The attempt's tool home is `attemptToolHome(...)` (`prompt.ts:409`).
- **Login.** When the tool needs a login on a runtime with a home, `ensureLogin` runs first, attended only (`prompt.ts:441`). The `canAsk` condition is `mode === 'attended' && process.stdin.isTTY && process.stderr.isTTY` (`prompt.ts:441`). `holdLogin` runs with a wait file (`prompt.ts:444-453`). The wait file is removed after the hold (`prompt.ts:455`). A failed hold gives up (`prompt.ts:457`).
- **Session seed.** `seedToolHome` copies an earlier session home (`prompt.ts:420`). A runtime that launches agents resumes by id, checked with `attemptHoldingSession` (`prompt.ts:430`).
- **Stop cleanup.** `settleGitLocks` runs only when the step stopped (`prompt.ts:773`).
- **Callers.** `runPromptStep`: `src/workflow/fleet/member.ts:1000`, `src/workflow/drivers/local/local-driver.ts:23` (import). `promptRuntimeOn`: `src/workflow/drivers/local/local-driver.ts:1635`. `launchToolFor`: `src/workflow-published-runs.ts:258`, `src/workflow/drivers/local/local-driver.ts:23` (import).

## steps/runtime-steps.ts

Role: builds the local loop's command and prompt steps when they run on a step runtime.

- **Constant.** `STDERR_KEPT = 64 * 1024`, the stderr kept in a command failure (`runtime-steps.ts:33`).
- **Place view.** `placeView` (`runtime-steps.ts:41-57`) runs `git rev-parse --git-common-dir --git-dir` in the checkout (`runtime-steps.ts:43-44` via the grep result). It lists the git dirs, the `.git` pointer, and the workflow folder as read-only paths. It creates the result directory and the run scratch directory (`runtime-steps.ts:52-54`). It returns `{ worktree, readonly, result, runDir, toolHome }` (`runtime-steps.ts:56`).
- **Env.** `runtimeStepEnv` (`runtime-steps.ts:74-87`) copies only the keys the lease provides (`runtime-steps.ts:77-80`). It sets `TZ` and the attempt's env over them (`runtime-steps.ts:83`). Its `unset` is the lease's `withhold` list (`runtime-steps.ts:87`). It never reads this process's environment (`runtime-steps.ts:68-70`).
- **Command.** `runtimeCommand` (`runtime-steps.ts:112-160`) sends the exec with `shellArgv` and no credentials (`runtime-steps.ts:135`). A runtime failure ends the command with `runtime_failed` (`runtime-steps.ts:158`). A failed command that never starts is `failedCommand` (`runtime-steps.ts:181`).
- **Setup.** `runtimeSetup` (`runtime-steps.ts:197-212`) runs the workflow's setup as an exec on the open place, with no tool credentials (`runtime-steps.ts:194-195`). It collects after the exec so the checks read setup's work (`runtime-steps.ts:195`). It returns `{ failure: interrupted() }` or `{ failure: left() }` for abort or a left exec (`runtime-steps.ts:210-212`).
- **Launcher.** `runtimeLauncher` (`runtime-steps.ts:251`) opens the run, runs `setUp`, returns exit code 143 when a stop arrived between setup and exec, and otherwise execs the argv with the given credentials (`runtime-steps.ts:260-270`).
- **Prompter.** `runtimePrompter` (`runtime-steps.ts:339-494`) returns `run` and `runInteractive`, both calling `launch` (`runtime-steps.ts:491-492`). `launch` opens the attempt with the tool, its given credentials, `unset` when the runtime runs through another (`runtime-steps.ts:365`), the tool home and the signal; a failed open returns `started: false` with exit 1 (`runtime-steps.ts:366`). Setup runs after the open (`runtime-steps.ts:368`). The prompt lease carries the step, tool, prompt, result path, `unattended` or `approval-required` permissions, and the model, resume, continue and max turns when set (`runtime-steps.ts:371-381`). Its limits are the budget as tokens, the timeout and the idle time, each only when positive (`runtime-steps.ts:383-389`). The environment is the step's `env` and `launchEnv` with `TEAMAI_WORKFLOW_RESULT` set to the result path (`runtime-steps.ts:390-393`). With a tool home the runtime gets the timeout plus a 15 s grace (`runtime-steps.ts:337`, `runtime-steps.ts:397`) before teamai's own timer, which sets `timedOut` and cancels (`runtime-steps.ts:399-402`). A finished prompt whose session tool is neither the tool nor its extended name fails with `runtime_failed` (`runtime-steps.ts:417-418`). The result is written masked with the run's secrets (`runtime-steps.ts:424`). A requested resume the runtime did not continue is marked `startedFresh` (`runtime-steps.ts:427`). A budget or timeout stop sets `stoppedBy` (`runtime-steps.ts:447-449`); an idle stop is `tool_failed`, and its message names `workflows.idle_timeout` when set (`runtime-steps.ts:451-456`). A cancelled prompt ends with exit 143 and `tool_failed` (`runtime-steps.ts:470-472`), with `stoppedBy: timeout` when the timer fired (`runtime-steps.ts:473`).
- **Callers.** `placeView`: `src/workflow/drivers/local/local-driver.ts:1527`. `runtimeStepEnv`: `src/workflow/drivers/local/local-driver.ts:1529`. `runtimeSetup`: `src/workflow/drivers/local/local-driver.ts:1523`. `runtimeCommand`: `src/workflow/drivers/local/local-driver.ts:24` (import). `src/workflow/fleet/member.ts:806` calls its own private `runtimeCommand` declared at `src/workflow/fleet/member.ts:1232`, not this export. `runtimeLauncher` and `runtimePrompter`: `src/workflow/steps/prompt.ts:536`, `:546`.
## fleet/beats.ts

Role: timing bounds for fleet claims (progress interval, stale-after, stop budget).

- **Stop budget.** `FLEET_STOP_BUDGET_MS = ANSWER_WITHIN_MS + STOP_GRACE_MS` (`beats.ts:9`). `ANSWER_WITHIN_MS` is imported from `runtimes/stdio.ts` (`beats.ts:2`).
- **Floors.** `MIN_BEAT_MS = 1_000` (`beats.ts:12`). `MIN_STALE_AFTER_MS = 3 * MIN_BEAT_MS + FLEET_STOP_BUDGET_MS` (`beats.ts:15`). The doc says a pool refuses a `stale_after` below this (`beats.ts:28`).
- **Derivation.** `fleetBeats(staleAfterMs)` (`beats.ts:30-34`): `beatMs = max(1000, floor((staleAfterMs - budget) / 3))`, and `cutOffMs = max(staleAfterMs - beatMs - budget, 2 * beatMs)` (`beats.ts:31-33`).
- **Kill bound.** `killBoundedCancelEnd` returns `cancelAt + staleAfterMs + beatMs` (`beats.ts:45-46`).
- **Callers.** `FLEET_STOP_BUDGET_MS` and `fleetBeats` are imported by `src/workflow/fleet/member.ts:62` and used there; `fleetBeats` is also read in `src/workflow/fleet/owner.ts:477` (comment reference) and `record.ts:604` (comment reference).

## fleet/gate.ts

Role: carries a nested run's question to the owner through the attempt record, and hands each answer to one question once.

- **State.** One closure holds `waiting` (the question and its resolver) and `heard` (the last answer's write token) (`gate.ts:24-26`).
- **Ask.** `ask` ends any waiting question with the refusal text `Another question of the nested run replaced it before the owner answered.` (`gate.ts:39-41`). It returns a promise that resolves on `take` or `refuse` (`gate.ts:43-45`).
- **Take.** `take` returns false when the write token equals `heard`, nothing waits, or the question differs (`gate.ts:49`). Otherwise it records `heard` and ends the question with the answer (`gate.ts:50-53`).
- **Refuse.** `refuse(reason)` ends the waiting question with `{ refused: reason }` (`gate.ts:56-58`).
- **Callers.** `gateQuestions()` is called at `src/workflow/fleet/member.ts:539`. Its import is at `member.ts:40`.

## fleet/guardian-mode.ts

Role: names the environment variable that switches the CLI bundle into guardian mode.

- **Constant.** `FLEET_GUARDIAN_ENV = 'TEAMAI_FLEET_GUARDIAN'` (`guardian-mode.ts:6`). Its doc says the bundle reads it before loading other code and then the guardian removes it (`guardian-mode.ts:1-5`).
- **Callers.** `src/cli.ts:1` imports it and `src/cli.ts:6` reads it.

## fleet/guardian-stop.ts

Role: the guardian entry that stops what a dead member left running.

- **Schemas.** `GuardianStopSchema` has `root`, `run`, `attempt`, `pool`, `step`, and `kind` in `command | prompt | workflow` (`guardian-stop.ts:10-18`). `GuardianInputSchema` adds `fence` and `owner` and is strict (`guardian-stop.ts:23`).
- **Retry constant.** `LOCK_RETRY_MS = 1_000` (`guardian-stop.ts:28`).
- **Entry.** `runFleetGuardian(input)` (`guardian-stop.ts:40-73`). Bad JSON returns with no effect (`guardian-stop.ts:45-47`). A schema failure returns with no effect (`guardian-stop.ts:51`).
- **Order.** It loads config with `autoDetectInit` in dry-run mode (`guardian-stop.ts:54`). It stops the operation on the step runtime without the run lock (`guardian-stop.ts:56`). It loops while the fence is still held (`guardian-stop.ts:61`). Each pass confirms a pending stop (`guardian-stop.ts:62`), then takes the run lock with `waitMs: 0` and runs `stopLeftOfClaim` (`guardian-stop.ts:64-68`). A `busy` lock sleeps `LOCK_RETRY_MS` (`guardian-stop.ts:70-71`).
- **Callers.** `src/cli.ts:13-14` imports and calls `runFleetGuardian`. `stopLeftOfClaim` is imported from `member.ts` at `guardian-stop.ts:6` and called at `guardian-stop.ts:65`.

## fleet/fence.ts

Role: a per-step fence that makes a guardian stop a member's command if the member dies or freezes.

- **Fence file.** `FENCE_FILE = 'fence.json'` (`fence.ts:53`). `fenceStep` joins it under the attempt directory (`fence.ts:264`).
- **Fence content.** `FenceSchema` is `{ at: number, owner: string }` (`fence.ts:60`). `at` is the cut-off point, and `owner` is a random token per guardian.
- **Timers.** `READ_MS = 1_000` (`fence.ts:63`). `GUARDIAN_READY_MS = 10_000` (`fence.ts:66`). `READY_READ_MS = 50` (`fence.ts:69`). `FENCE_END_WAIT_MS = 3 * READ_MS` (`fence.ts:72`).
- **Ready marker.** `readyMarkerOf(file, owner)` gives a per-token file beside the fence (`fence.ts:75-78`). The guardian writes only that file, never the fence (`fence.ts:89-91`). `sayGuardianReady` returns `retired` when the fence no longer holds its token (`fence.ts:100`).
- **Guardian source.** `GUARDIAN` is a source string run with `node -e` (`fence.ts:116-122`). Its kill constants are `GRACE_MS` and `KILL_FOR_MS`, both `STOP_GRACE_MS` (`fence.ts:131-132`). It sends SIGTERM then SIGKILL to the process group (`fence.ts:164-166`). On Windows it runs `taskkill` (`fence.ts:160`). It returns when `fenceAt()` is undefined, which means its token left the fence (`fence.ts:144-149`).
- **Held check.** `isFenceHeld` returns true when the fence is absent, unreadable, or holds the token (`fence.ts:207-225`). It returns true for a file it cannot parse (`fence.ts:225`, `!fence.success`).
- **End.** `endLeftFence` removes the fence when its token still holds, and the ready marker (`fence.ts:245-248`).
- **Entry.** `fenceStep` (`fence.ts:259-263`). A run from source with no bundle and no command returns a no-op fence (`fence.ts:263`).
- **Callers.** `fenceStep`: `src/workflow/fleet/member.ts:815`. `endLeftFence`: `src/workflow/fleet/member.ts:363`. `isFenceHeld`: `src/workflow/fleet/guardian-stop.ts:61`.

## fleet/record.ts

Role: the attempt record on teamai-reports, its states, and the writes that move it.

- **Location.** Records live at `workflows/attempts/<run>/<attempt>.json` on `teamai-reports` (`record.ts:4`, constant `ATTEMPTS_DIR` at `record.ts:38`). `writeRecord` builds the path with `recordPath(run, attempt)` (`record.ts:895`).
- **Record version.** `RECORD_VERSION = 2` (`record.ts:146`). A record of a newer teamai is refused with `fleet_record_newer` (`record.ts:751`, `record.ts:771`).
- **Caps.** `LEFT_WHY_MAX = 400` and `LEFT_MAX = 16` (`record.ts:152-153`).
- **States.** The discriminated union is `offered | claimed | asking | answered | finished | expired | withdrawn | cancelling | cancelled` (`record.ts:256`). Each state's schema sits above it (`record.ts:161-254`). `claimed` adds `member`, `claimedAt`, `progressAt`, `pushed` (`record.ts:202-204`). `cancelling` adds `cancelAt` (`record.ts:244`).
- **Held.** `isHeld` is true for `claimed`, `asking` or `answered` (`record.ts:272-274`). `claimOf` drops the question and answer from a held record (`record.ts:277-299`).
- **Ref.** `attemptRef` is `refs/heads/teamai/attempts/<run>/<attempt>` (`record.ts:313-315`). The prefix is `teamai/attempts/<run>/` (`record.ts:308-309`).
- **Errors.** `FleetError` codes are `state_moved`, `reports_unreachable`, `reports_failed`, `fleet_unpublishable`, `fleet_record_unreadable`, `fleet_record_newer` (`record.ts:301-303`).
- **Compare-and-swap write.** `writeRecord` (`record.ts:894-913`) reads origin's record. It writes only when origin's `write` token equals `replaces` (`record.ts:908`). Otherwise it returns `state_moved` (`record.ts:896`, `record.ts:908`). It writes the record with `teamai` set to the current version (`record.ts:910`). `LOCK_RETRY_MS = 250` is used by a write that waits for this install's teamai-reports lock (`record.ts:884-885`).
- **Offer.** `offerAttempt` (`record.ts:527-540`) writes a new record with `replaces: undefined`. It refuses an unpublishable record (`record.ts:533-535`). A record already present means an earlier drive wrote it (`record.ts:536`).
- **Callers.** `offerAttempt`: `src/workflow/fleet/owner.ts:742`. `confirmStop`: `src/workflow/fleet/guardian-stop.ts:7` (import), `:62`, `:67`.

## fleet/member.ts

Role: the member side. It takes the oldest offer its pool gives, runs it on this checkout, pushes work to the attempt ref, and writes how it ended.

- **Constants.** `CANCEL_READ_MS = 30_000` (`member.ts:65`). `ANSWER_READ_MS = 1_000` (`member.ts:68`). `STDERR_KEPT = 4_000` (`member.ts:71`).
- **Take.** `takeFleetAttempt` (`member.ts:289`). It lists records (`member.ts:292`), finishes claims it left (`member.ts:293`), then reads the offers for its pool and repository (`member.ts:301`).
- **Leave.** An offer whose needs this member lacks is left with `leaveOffer` (`member.ts:305-313`). The reason comes from `lackedFor` (`member.ts:155`).
- **Claim.** Each offer is taken under the run lock (`member.ts:323`), then `claimAttempt` writes the claim (`member.ts:324`).
- **Left claims.** `stopLeftOfClaim` (`member.ts:421`) calls `stopLeftInProcess` first (`member.ts:428`). It keeps the claim when a runtime could not stop what it ran (`member.ts:429-430`).
- **Run paths.** `runClaim` (`member.ts:531`), `commandRun` (`member.ts:951`), `promptRun` (`member.ts:976`), `workflowRun` (`member.ts:1046`). A nested run's path is built by `nestedRunPath` (`member.ts:1145`).
- **Fence and gates.** The member fences each step with `fenceStep` (`member.ts:815`). It creates gate questions with `gateQuestions()` (`member.ts:539`).
- **Local runtime command.** `runtimeCommand` at `member.ts:1232` is a private function, not the export of `steps/runtime-steps.ts`.
- **Callers.** `takeFleetAttempt`: `src/workflow-commands.ts:1755`. `memberPlace`: `src/workflow-commands.ts:1747`. `stopLeftOfClaim`: `src/workflow/fleet/guardian-stop.ts:65`. `runPromptStep`: `member.ts:1000`.

## fleet/owner.ts

Role: the owner side. It offers a step to the pool on `teamai-reports` and fast-forwards the place to the member's pushed work.

- **Record polling.** `RECORD_POLL_MS = 1_000` (`owner.ts:40`). `RECORD_POLL_MAX_MS = 30_000` (`owner.ts:43`). The wait between reads of an unchanged record doubles up to that cap (`owner.ts:42`).
- **Cancel write budget.** `CANCEL_WRITE_MS = 60_000` (`owner.ts:49`). The cancel ends `cancel_failed` past it (`owner.ts:45-47`).
- **Options.** `parseFleetOptions` (`owner.ts:70`) uses the schema at `owner.ts:51-67`. Defaults: `pool` is `default` (`owner.ts:52`), `stale_after` is `30m` (`owner.ts:53`). `stale_after` must be a duration, otherwise a custom issue is added (`owner.ts:55-57`).
- **Options fields.** `can`, `labels`, `wake` (`owner.ts:62`, `owner.ts:64`, `owner.ts:66`). `wake` takes `use` and optional `options`.
- **Can flags.** `NEEDED_FLAGS` lists `hitl`, `network`, `tokens`, `max_turns`, `setup`, `end_turn`, `unattended`, `role` (`owner.ts:80`).
- **Entry.** `fleetStepRuntime` (`owner.ts:389`). It opens a local host runtime for non-command execs (`owner.ts:390`). A `localHandle` opens a place there and returns its handle (`owner.ts:392-397`).
- **Cancel.** `cancelFleetAttempt` (`owner.ts:1248`) is called from `owner.ts:578`.
- **Callers.** `fleetStepRuntime`: `src/workflow/runtimes/sources.ts:323` and import at `sources.ts:11`. `offerAttempt`: `owner.ts:742`. `shadowedFleetEntries`: `src/workflow/runtimes/sources.ts:623` (called).
## place/place.ts

Role: the entry point for a step's place. The other place files are its helpers.

- **Import hub.** It imports `adopted.ts` (`place.ts:23`), `clone.ts` (`place.ts:24`), `created.ts` (`place.ts:25`), `overlay.ts` (`place.ts:26`), `role-copy.ts` (`place.ts:27`), `reader.ts` (`place.ts:28`), `record.ts` (`place.ts:29`), `setup.ts` (`place.ts:30`), `team.ts` (`place.ts:31`), `data.ts` (`place.ts:32`), `worktree-snapshot.ts` (`place.ts:33`), `writer.ts` (`place.ts:34`). It re-exports helpers from `clone.ts` and `role-copy.ts` at `place.ts:50-52`.
- **Checkout rule.** The place checkout is `checkout` when set, else `cwd` (header `place.ts:39-41`). `placeRoot` has the logic at `place.ts:43`.
- **Place key.** `placeOf` (`place.ts:58`) gives a lease its place: the copy of its branch, its clone, or the checkout (doc `place.ts:55-56`).
- **Prepare.** `preparePlace` (`place.ts:230`) records the place at `attempts/<a>/place.json` (doc `place.ts:221-222`). A second prepare returns the recorded place unless it was abandoned (`place.ts:224`). A prepare killed before ready is finished by the next one (`place.ts:225-226`). A `writer` lease may adopt a place the session host made, through `adoptRefusal` (`place.ts:226-228`).
- **Setup cut short.** `isSetupCutShort` reads the place record and checks it (`place.ts:214-217`). `preparePlace` gives up a setup cut short by a previous teamai (`place.ts:245`).
- **Finish.** `finishPlace` (`place.ts:829`) takes the attempt's end and the secrets, and records the result.
- **Abandon.** `abandonPlace` (`place.ts:1086`) returns `undefined` with no change when the record is `finished`, `abandoned`, `retired` or `kept` (`place.ts:1091`). It otherwise removes the place (see `place.ts:1122` for the clone case).
- **Keep and release.** `keepPlace` (`place.ts:1169`) keeps only a `ready` record. `releaseUnlaunchedPlace` keeps a place whose record has `keptFrom`, and abandons any other (`place.ts:1200-1203`). `releasePlace` (`place.ts:1296`) returns `removed` or `left`, and handles the team role (`place.ts:1300-1303`).
- **Removal calls.** `removeClone` at `place.ts:322`, `:353`, `:754`, `:1122`. Overlay removal at `place.ts:767`.
- **Callers.** `preparePlace`, `finishPlace`, `abandonPlace`, `keepPlace`, `releaseUnlaunchedPlace`, `placeOf` are imported by `src/workflow/protocol.ts:21`. `finishPlace` is called at `src/workflow/protocol.ts:1077`. `abandonPlace` is also imported by `src/workflow/steps/prompt.ts:37`.

## place/adopted.ts

Role: adopts a place the session host made, as a copy of the lease's branch.

- **Entry.** `takeAdopted` (`adopted.ts:126`) and `adoptRefusal` (`adopted.ts:28`).
- **Refusal messages.** `adopted.ts:73` (not a worktree of the repo), `adopted.ts:77` (setup did not finish last time), `adopted.ts:88` (changes the step would commit), `adopted.ts:116` (missing branches the step needs).
- **Failure code.** `workspace_base` when git cannot switch to the branch (`adopted.ts:135`).
- **Import.** `leaseCommits` from `created.ts` (`adopted.ts:10`). `PlaceRecord` type from `record.ts` (`adopted.ts:11`).
- **Index claim.** Confirmed. `adopted.ts` runs no `git worktree add` or `git worktree remove`; the only mentions of those commands are refusal texts (`adopted.ts:73`, `adopted.ts:77`). It does set the adopted worktree's hooks (`adopted.ts:129`): `worktreeHooks` sets `extensions.worktreeConfig` in the repository config and `core.hooksPath` in the worktree (`worktree.ts:1035-1045`). For a place off its branch it runs `git switch -q -c <branch>` (`adopted.ts:132`), which creates a branch in the existing worktree, not a worktree.

## place/clone.ts

Role: the clone place for `workspace: { clone }`, plus the sweep of clones a crash left.

- **Constant.** `CLONES = 'teamai-clones'` (`clone.ts:93`).
- **Receipt.** receipt file `runs/<run>/clones/<sha256(branch)[0:8]>.json` from `receiptPath` (`clone.ts:103-104`). `writeJsonAtomic` writes it in state `preparing` (`clone.ts:202`), then `installed` (`clone.ts:227`).
- **Clone dir.** The clone is `<root>/r` (`clone.ts:197`, `clone.ts:238`).
- **Commit cache.** `commitCacheOf` gives `<data home>/benchmarks/objects/<sha256(repo)[0:16]>.git` (`clone.ts:132`).
- **Scratch clone root.** `scratchCloneRoot()` (`src/workflow/place/clone.ts:526`) returns the OS temp directory joined with `teamai-clones` and a hash; `clone.ts:192` is the `workspace_base` reuse check, not this function.
- **Reuse.** A ready clone whose `r` directory exists is reused (`clone.ts:185-188`). A missing one fails with `workspace_base` (`clone.ts:192`).
- **Sweep.** `sweepClones` (`clone.ts:397`) removes the clones a crash left. Its caller is `src/workflow/protocol.ts:748`.
- **Other exports.** `openClone` (`clone.ts:180`), `markCloneReady` (`clone.ts:254`), `removeClone` (`clone.ts:327`), `commitClone` (`clone.ts:340`), `cloneHead` (`clone.ts:366`), `cloneDelivery` (`clone.ts:319`), `freshClone` (`clone.ts:493`).
- **Callers.** `cloneRoleProblem` and `roleCopyRefusal` are imported from `role-copy.ts` at `clone.ts:50`. `commitWithout` from `team-without.ts` at `clone.ts:51`. `teamClonesOf` from `team.ts` at `clone.ts:52`. `dataCheckoutsOf` and `removeDataCheckout` from `data.ts` at `clone.ts:53`.

## place/created.ts

Role: opens the worktree a lease names under the root.

- **Entry.** `openWorktree` (`created.ts:19`) and `leaseCommits` (`created.ts:7`).
- **Failure codes.** All `workspace_base`: a marker teamai cannot read (`created.ts:30`), a reader's copy not put back (`created.ts:36`), missing branches (`created.ts:51`), a worktree of a setup cut short that was not removed (`created.ts:58`), and an opener error (`created.ts:63`).
- **Caller.** `src/workflow/place/place.ts:25` imports `openWorktree`, which `place.ts:488` calls. The function of the same name in `src/utils/branch-worktree.ts:240` is not exported. It is private to that file, takes a `BranchWorktreeSpec`, and returns `{ wt, current, isFetched }`. It refuses to create a worktree when the repo root is not a dedicated team-repo clone and the repo is not in self mode (`branch-worktree.ts:252-255`). It is reached through `ensureWorktree` (`branch-worktree.ts:230`) and two calls in the same file (`branch-worktree.ts:1064`, `branch-worktree.ts:1501`). Its body after line 262 was not read.

## place/data.ts

Role: the checkout of a `deliver: publish` data-branch step.

- **Paths.** `dataCheckoutsOf` is `runs/<run>/data` (`data.ts:31-32`). `dataCheckoutOf` is that plus the attempt (`data.ts:26-27`).
- **Removal.** `removeDataCheckout` runs `fs.rm(dir, { recursive: true, force: true })` (`data.ts:36-37`).
- **Entry.** `openDataCheckout` (`data.ts:47`) and `finishDataCheckout` (`data.ts:155`).
- **Staging check.** `finishDataCheckout` lists staged files with `git diff --cached --name-status` (`data.ts:160`). A failure is `push_failed` (`data.ts:162`). Files outside the member's own paths are refused with `push_failed` (`data.ts:171-172`). A patch read failure is also `push_failed` (`data.ts:178`).
- **Import.** `DataAt` type from `record.ts` (`data.ts:21`).

## place/overlay.ts

Role: puts the base agent configuration over a workspace copy, and restores the branch's own agent files after the step.

- **Entry.** `applyOverlay` (`overlay.ts:16`), `restoreOverlay` (`overlay.ts:47`), `unrestoredConfig` (`overlay.ts:59`).
- **Failure.** An apply failure is `base_config` (`overlay.ts:24`).
- **Partial copy.** `restoreOverlay` removes `${saved}.partial` when unfinished (`overlay.ts:49`).
- **Import.** `setUpWorktreeRole` and `worktreeRoleProblem` from `role-copy.ts` (`overlay.ts:7`).

## place/reader.ts

Role: a reader step's copy. It snapshots before the step and fails the step if the step changed the copy.

- **Snapshot file.** `stageReader` writes the snapshot with `writeJsonAtomic` (`reader.ts:21`, write at `reader.ts:24`). `readSnapshot` reads and parses it (`reader.ts:30-31`).
- **Failure codes.** `read_only_dirty` when the step changed repository paths (`reader.ts:63`, `reader.ts:71`, `reader.ts:143`). `workspace_base` when the snapshot is unreadable (`reader.ts:114`).
- **Entry.** `finishReader` (`reader.ts:48`), `leaveReadCopy` (`reader.ts:101`), `readCopyFailure` (`reader.ts:137`).
- **Import.** `changedPaths`, `snapshotWorktree` from `worktree-snapshot.ts` (`reader.ts:9`). `restoreOverlay` from `overlay.ts` (`reader.ts:8`).

## place/record.ts

Role: the place record, which says what kind of place the lease got and how it ended.

- **Path.** `placeRecordPath(config, run, attempt)` from `store.js` (`record.ts:6`), used by `readPlaceRecord` (`record.ts:147`) and `writePlaceRecord` (`record.ts:161`).
- **Phases.** `opening` (`record.ts:114`), `preparing` (`record.ts:120`), `staged` (`record.ts:124`), `setting-up` (`record.ts:129`), `ready` (`record.ts:130`), `finished` (`record.ts:131`), `abandoned` (`record.ts:133`), `retired` (`record.ts:135`), `kept` (`record.ts:140`).
- **Read result.** `readPlaceRecord` returns `found` or a failure kind (`record.ts:146`). `kept` carries the `place` role (`record.ts:140`).
- **Write.** `writePlaceRecord` writes atomically (`record.ts:161`).
- **Callers.** `readPlaceRecord` and `writePlaceRecord` are imported in `place.ts:29`. `PlaceRecord` is imported by `adopted.ts:11`.

## place/role-copy.ts

Role: checks that a copy with a team role holds its knowledge inside itself, and reports tools whose role was not delivered.

- **Entry points.** `roleCopyRefusal` (`role-copy.ts:67`), `copyKnowledgePaths` (`role-copy.ts:94`), `setUpWorktreeRole` (`role-copy.ts:318`), `launchedTools` (`role-copy.ts:366`), `worktreeRoleProblem` (`role-copy.ts:388`), `cloneRoleProblem` (`role-copy.ts:421`), `releaseWorktreeRole` (`role-copy.ts:444`).
- **Failure text.** `roleNotDeliveredFailure` (`role-copy.ts:173`).
- **Gap types.** `RoleDeliveryGap` (`role-copy.ts:117`), `CloneRoleGap` (`role-copy.ts:154`), `RoleNotDelivered` (`role-copy.ts:167`).
- **Callers.** `cloneRoleProblem` and `worktreeRoleProblem` are imported by `src/workflow/steps/prompt.ts:37` and used at `prompt.ts:345` and `prompt.ts:348`. `clone.ts:50` and `place.ts:27` also import from it.

## place/setup.ts

Role: runs a workflow's `setup` in a freshly prepared workspace, with its own keys and a deadline.

- **Output tail.** `OUTPUT_TAIL = 400` (`setup.ts:49`).
- **Entry.** `runSetup` (`setup.ts:57`). Types `SetupRun`, `SetupExit`, `SetupElsewhere` (`setup.ts:46` for `SetupElsewhere`).
- **Failure codes.** `setup_failed` on a deadline (`setup.ts:74`), a stop (`setup.ts:83`), or a non-zero exit (`setup.ts:110`). `setup_dirty` when setup changed files the step would commit (`setup.ts:116`). `setup_secret` when setup left a team secret value in a readable file (`setup.ts:129`).
- **Walk.** It lists directories with `readdir` (`setup.ts:146`).
- **Callers.** `runSetup` is imported by `src/scorers/check-run.ts:15` and called at `check-run.ts:29`. It is also imported by `place.ts:30`.

## place/team.ts

Role: the team place for `workspace: { team }`, a fresh clone of the team repo on the run's branch.

- **Timeouts and identity.** `ORIGIN_TIMEOUT_MS = 120_000` (`team.ts:23`). `TEAMAI` git identity `TeamAI <teamai@localhost>` (`team.ts:25`).
- **Paths.** `teamClonesOf` is `runs/<run>/team` (`team.ts:54-55`). `teamRoot` is that plus `sha256(branch)[0:8]` (`team.ts:58-59`).
- **Removal.** `removeTeamClone` runs `fs.rm` recursive force (`team.ts:64`, `team.ts:77`).
- **Failure codes.** `workspace_base` for a failed clone (`team.ts:87`), no default branch on origin (`team.ts:99`), and a refusal to commit to the default branch (`team.ts:103`).
- **Entry.** `openTeamClone`, `finishTeamClone`, `teamKeyOf` (see `place.ts:31`).
- **Finish.** `finishTeamClone` (`team.ts:252-300`) commits the work, then returns the changes with no push when the branch tree equals the base tree (`team.ts:268`) or when the commit is already what origin has (`team.ts:271`). It refuses with `push_failed` when team files that `teamai pull` would reject exist (`team.ts:272-279`).
- **Push.** The push is `git push --force-with-lease=refs/heads/<branch>:<found>` (`team.ts:286`), where `found` is the clone's `origin/<branch>` (`team.ts:106`). Origin accepts it only while its tip is still `found`, so the push happens only while origin holds the branch as the clone last saw it. On failure, `ls-remote` reads origin's tip (`team.ts:289`). A tip that moved returns `push_failed` and names the branch (`team.ts:292-296`); any other failure returns `push_failed` with git's message (`team.ts:299`).

## place/team-without.ts

Role: makes a commit of a team revision without some paths, through git plumbing in a bare repo.

- **Author.** `MADE_BY = 'teamai <teamai@localhost> 0 +0000'` (`team-without.ts:8`).
- **Message.** `teamai: <revision> without <paths>` (`team-without.ts:30`).
- **Entry.** `commitWithout` (`team-without.ts:16`).
- **Caller.** `src/workflow/place/clone.ts:51` imports it.

## place/worktree-snapshot.ts

Role: snapshots what a step changed in a worktree, and lists the paths git would commit.

- **Entry.** `pathsGitWouldCommit` (`worktree-snapshot.ts:57`), `commitPathsOf` (`worktree-snapshot.ts:62`), `mergeStagedPaths` (`worktree-snapshot.ts:75`), `mergeStagedPathsOf` (`worktree-snapshot.ts:88`), `snapshotWorktree` (`worktree-snapshot.ts:180`), `changedPaths` (`worktree-snapshot.ts:227`).
- **Callers.** `reader.ts:9`, `setup.ts:15`, `writer.ts:7`, `place.ts:33` import from it.

## place/writer.ts

Role: merges the named branches into a writer's copy, reports conflicts to the prompt, and finishes the writer's commit and push.

- **Failure codes.** `workspace_base` on a failed merge (`writer.ts:38`), `merge_conflict` with the conflicting branch and files (`writer.ts:47-49`). `merge_conflict` for unresolved files at finish (`writer.ts:189`). `workspace_base` when nothing was committed because the workspace is not restored (`writer.ts:182`) or is not on the branch (`writer.ts:186`).
- **Conflict record.** `rememberConflicts` writes the conflicts file (`writer.ts:96`). The file is removed by `fs.rm` at `writer.ts:102`.
- **Remaining branches.** The merge error lists the branches still to merge (`writer.ts:53`).
- **Callers.** `place.ts:34` imports `finishWriter`, `mergeBranches`, `rememberConflicts`, and others from it. `src/workflow/steps/runtime-steps.ts:26` mentions `finishWriter` in a comment only.
## discovery/generated-marker.ts

Role: signs and reads the `teamai-generated` marker in workflow-generated `SKILL.md` files.

- **Marker.** `MARKER` matches the line `  teamai-generated: ...` under `metadata:` (`generated-marker.ts:12`). `VALUE` matches `workflow/<name> sha256:<64 hex>` (`generated-marker.ts:13`).
- **Digest.** `digestOf` hashes the content with the marker's value replaced by its own prefix (`generated-marker.ts:16`). A signed skill therefore changes its hash only when the body changes.
- **Sign.** `signGenerated` writes the digest into the marker (`generated-marker.ts:25-26`). `markerLines` gives the two lines a generator adds (`generated-marker.ts:20-21`).
- **Read.** `readGenerated` returns `{ kind: 'theirs' }` when no valid marker exists (`generated-marker.ts:37`). Otherwise it returns `ours` with `name` and `edited` (the stored digest differs from the current one, `generated-marker.ts:39`).
- **Folder check.** `generatedSkillAt` reads `SKILL.md` in a skill directory. A missing file is `theirs` (`generated-marker.ts:43-46`).
- **Unedited check.** `isUneditedGeneratedSkill` is true only when the directory holds exactly `SKILL.md` and the skill reads as generated and unedited (`generated-marker.ts:50-53`).
- **Callers.** `readGenerated`: `src/skill-owned-files.ts:68`. `isUneditedGeneratedSkill`: `src/resources/delivered-copies.ts:378`. `generatedSkillAt`: `src/push.ts:2381`, `src/builtin-skills.ts:19` (import), and `workflow-skills.ts` internally. `signGenerated`: called only inside `discovery/`.

## discovery/render.ts

Role: renders the `SKILL.md` for a workflow an agent may start.

- **Input type.** `AdvertisedWorkflow` (`render.ts:7`).
- **Length limit.** `DESCRIPTION_LIMIT = 400` (`render.ts:20`). `oneLine` flattens control characters and whitespace, drops a final period, and cuts at a word boundary within the limit (`render.ts:23-28`).
- **Suffix.** A workflow from teamai's defaults is described as "teamai's default workflow, which the team can replace"; a team workflow as "A team workflow" (`render.ts:34`). The suffix adds `Alias:` when an alias exists, and the phrase "prefer it over doing the task ad hoc" (`render.ts:35`).
- **Allowed tools.** A tool whose base descriptor sets `skillAllowedTools` gets a pre-approved tools field (`render.ts:37`).
- **Entry.** `renderWorkflowSkill(workflow, tool)` (`render.ts:32`). Its callers are inside `discovery/workflow-skills.ts`.

## discovery/workflow-skills.ts

Role: writes one skill per startable workflow into every tool's skills root, and prunes the skills no longer placed.

- **Prefix and writer.** `WORKFLOW_SKILL_PREFIX = 'workflow-'` (`workflow-skills.ts:89`). `WRITER = 'workflow-skills'` (`workflow-skills.ts:90`), which the recorder receives (`workflow-skills.ts:212`).
- **Plan.** `plan` gathers the cached workflows (`workflow-skills.ts:31`) and each tool's skill target (`workflow-skills.ts:103-119`).
- **Place.** `place` checks each placement against `generatedSkillAt` (`workflow-skills.ts:150-170`). It refuses a skill the team did not generate (`theirs`, `workflow-skills.ts:156-160`) and an edited one. It writes the file with `writeFileAtomic` only when the content changed (`workflow-skills.ts:170`).
- **Prune.** `prune` removes an unedited generated skill that is no longer placed (`workflow-skills.ts:177-194`). It leaves alone a skill with a tracked copy (`workflow-skills.ts:190`). Removal is `fs.rm(file)` (`workflow-skills.ts:191`) and `fs.rmdir(dir)` (`workflow-skills.ts:193`).
- **Entry points.** `deployWorkflowSkills` (`workflow-skills.ts:202`) and `shadowedWorkflowSkills` (`workflow-skills.ts:233`). `mayBeGeneratedSkill` (`workflow-skills.ts:68`) is a name check used by uninstall.
- **Shadow message.** `shadowed` builds the warning for a workflow skill another skill covers (`workflow-skills.ts:129`).
- **Callers.** `deployWorkflowSkills`: `src/recall-toggle.ts:182`, `src/pull.ts:3749` (dynamic imports). `shadowedWorkflowSkills`: `src/doctor.ts:1276`. `mayBeGeneratedSkill`: `src/uninstall.ts:834`, `src/uninstall.ts:3187`.

## conformance/confined.ts

Role: a scenario table for prompt steps confined to a directory (`workspace: { confined }`).

- **Table.** `confinedConformanceScenarios: ConformanceScenario[]` (`confined.ts:78`). Each entry has `name`, `workflowName`, `yaml` and `operations` (example at `confined.ts:78-82`).
- **Shape.** The scenario type is `ConformanceScenario` from `../conformance-interpreter.js` (import at `primitives.ts:2`; the same type is used across the folder).
- **Consumers.** `conformance/run.ts` imports the table (`run.ts:7`) and appends it to `workflowConformanceScenarios` (`run.ts:961`). That combined table (`run.ts:279`) is what `src/__tests__/workflow-conformance.test.ts:8` and `src/__tests__/e2e/workflow-conformance.test.ts:9` run.

## conformance/delivery.ts

Role: a scenario table for delivery cases (pull requests opened or reported) against a fake provider, with a workflow YAML per case.

- **Types.** `DeliveryExpectation` (`delivery.ts:2`), `DeliveryConformanceScenario` (`delivery.ts:25`), `FixCiConformanceScenario` (`delivery.ts:99`).
- **Workflow YAML constants.** `deliveryConformanceWorkflow` starts at `delivery.ts:34`. `fixCiConformanceWorkflow` starts at `delivery.ts:105`.
- **Tables.** `workflowDeliveryConformanceScenarios` (`delivery.ts:50`) and `fixCiConformanceScenarios` (`delivery.ts:128`).
- **Consumers.** `src/__tests__/e2e/workflow-delivery-drivers.test.ts:21` imports `deliveryConformanceWorkflow`, `fixCiConformanceScenarios`, `fixCiConformanceWorkflow` and others.

## conformance/git.ts

Role: scenario table for git-level cases, with a bare origin, a second clone, and the run's base and step commits checked against origin.

- **Types.** `GitConformanceName = 'base.commit' | 'base.ref' | steps.<name>.commit | steps.<name>.branch` (`git.ts:4`). `GitConformanceScenario` (`git.ts:15`).
- **Table.** `workflowGitConformanceScenarios` (`git.ts:182`).
- **Consumers.** `src/__tests__/workflow-git-conformance.test.ts:62` iterates the table. `src/__tests__/e2e/workflow-conformance-git.test.ts:7` imports it, and iterates at `:47`.

## conformance/place.ts

Role: scenario table for place cases, with the checkout files every place scenario shares.

- **Shared files.** `PLACE_CHECKOUT_FILES` maps `README.md` and `AGENTS.md` to fixture text (`place.ts:4`).
- **Table.** `workflowPlaceConformanceScenarios: WorkflowScenario[]` (`place.ts:129`).
- **Consumers.** `src/__tests__/workflow-place.test.ts:12` imports both. It iterates the table at `workflow-place.test.ts:1125` and writes the checkout files at `workflow-place.test.ts:1144`. `src/__tests__/e2e/workflow-conformance-place.test.ts` also uses it.

## conformance/primitives.ts

Role: scenario table for generic workflow keys that no single feature owns, such as `continue_on_failure`.

- **Table.** `primitiveConformanceScenarios: ConformanceScenario[]` (`primitives.ts:53`).
- **Example.** The first scenario is named for `continue_on_failure` on a `for_each` step, with workflow name `build` and `YAML` `JUDGE_EACH` (`primitives.ts:53-57`).
- **Imports.** `controlsYaml`, `ConformanceScenario`, `ScenarioJson` from `../conformance-interpreter.js` (`primitives.ts:2`).
- **Consumers.** `conformance/run.ts` imports the table (`run.ts:8`) and appends it to `workflowConformanceScenarios` (`run.ts:959`), which the two workflow-conformance test files import (see the `run.ts` section).

## conformance/run.ts

Role: scenario table for engine-level runs (reports, loops, approvals, sub-workflows, scoring), each checked against the run's persisted state.

- **Table.** `workflowConformanceScenarios: ConformanceScenario[]` (`run.ts:279`). Each entry has `name`, `workflowName`, `yaml` and `operations` (`run.ts:280-285`).
- **Operations.** Operations use a `kind` such as `next` and `report`, with `expect` blocks (`run.ts:283-284`).
- **Consumers.** `src/__tests__/workflow-conformance.test.ts:8` imports the table and combines it with benchmark scenarios at `:14`. `src/__tests__/e2e/workflow-conformance.test.ts:9` and `:19` do the same.
- **Scope.** The file is 961 lines. Only the table opening and one scenario were read.

## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- The guardian entry point is runFleetGuardian (src/workflow/fleet/guardian-stop.ts:40), which src/cli.ts:13-14 loads when the TEAMAI_FLEET_GUARDIAN variable (FLEET_GUARDIAN_ENV, src/workflow/fleet/guardian-mode.ts:6) is set.
- commitCacheOf(config, repo) at src/workflow/place/clone.ts:131 returns <data home>/benchmarks/objects/<first 16 hex of sha256(repo)>.git; it is re-exported by src/workflow/place/place.ts:50 and called from src/benchmark/trial.ts:189, src/benchmark/start.ts:262 and :632, and src/session-flow/task-candidates.ts:141.

## Team workflow overrides and aliases (gap closure, 2026-12-04)

- Pull's workflow sync is `syncWorkflowDefinitions` in `src/workflow/cache.ts:298`. It validates each `workflows/*.yaml` (or folder `WORKFLOW.yaml`) on its own and writes accepted definitions to `<cache>/<name>.json` (`cache.ts:617-624`). Cache paths: `cache.ts:104-106`.
- Pull does not call `syncWorkflowDefinitions` directly. `pull.ts:3741` `syncWorkflows` calls `syncTeamDefinitions` (`pull.ts:3745-3746`, defined `src/benchmark/suite-cache.ts:38`), which calls `syncScorersThenWorkflows` (`suite-cache.ts:39`), which runs scorers first and then `syncWorkflowDefinitions` (`src/scorers/team-sync.ts:122`).
- `syncWorkflows` is called from `pull.ts:2500` (fast path, unchanged revision) and `pull.ts:3360` (normal path). Its errors are caught and turned into a warning (`pull.ts:3751-3753`). After the sync it calls `deployWorkflowSkills` unless dry-run (`pull.ts:3748-3750`).
- Other callers of the same sync, so a refusal applies there too: `src/push.ts:1218-1219`, `src/doctor-scorers.ts:103`, `src/review-branch.ts:1356`, `src/workflow/cache.ts:986` (`loadWorkflowBundleAt`).
- Team file replaces a default by name: `loadCachedWorkflow` (`cache.ts:173-185`) first reads the team cache entry by name (`cache.ts:175`). Then it looks for a team file whose `alias` equals the name (`cache.ts:179-181`). Only when neither exists does it fall back to teamai's shipped default (`cache.ts:182-184`). The fallback is skipped when a namespace conflict is recorded for that name (`cache.ts:184`, `readConflict` at `cache.ts:143`).
- Defaults are read from the teamai layer, not from the cache: `shippedWorkflows` (`cache.ts:231-237`). Defaults are never written to the team cache (`src/default-workflows.ts:1-20` header comment).
- Listing skips a default that a team file or alias takes: `listCachedWorkflows` (`cache.ts:218-228`, the `taken` set at `cache.ts:221`).
- A project start can use a user-scope team file, except when the name is a guarded default: `resolveStart` (`cache.ts:197-212`), guard at `cache.ts:205-208`.
- A team folder whose name starts with `teamai-` and matches no default is skipped with a warning (`cache.ts:407-412`).
- Refusal rule: a diagnostic with a `code` drops the last kept version of that file (`cache.ts:543-544`; `dropsKeptVersion` at `cache.ts:721-723`). A refused file with no valid version becomes unrunnable (`cache.ts:569-571`). When the name is a shipped default and no conflict applies, the log says the default "stays in effect" (`cache.ts:581-582`).
- Alias parse rules: `alias` must match the token regex (`src/workflow/parse.ts:75`, check at `parse.ts:314-317`, code `bad_alias`). It must differ from the workflow's own name (`parse.ts:318`). It is stored on the header at `parse.ts:374`. `alias` and `invoke` require CLI 0.28.0 or later (`parse.ts:36-39`).
- Alias resolution: a start by alias runs the one team file whose alias equals it (`cache.ts:179-181`). Two team files with the same alias resolve to nothing (`cache.ts:181` plus `cache.ts:184` requires zero aliases). The guard against a default name is only the check in `DefaultWorkflows.overrideProblems` (see the next bullet).
- Alias conflicts are warnings, not refusals: `aliasConflicts` (`cache.ts:700-715`, code `alias_conflict`) is collected at `cache.ts:646` and logged at `cache.ts:648`. The file is still cached. Each file is started by name when it conflicts.
- `startingAlias` (`cache.ts:187-190`) returns the alias a start used. It is used by `src/workflow/engine.ts:1593`, `src/workflow/discovery/workflow-skills.ts:36`, and `src/status.ts:626`. The workflow command envelope exposes `alias` at `src/workflow-commands.ts:595-600`.
- Alias to a guarded default name is refused: `default_override_alias` in `overrideProblems` (`src/default-workflows.ts:142-148`). The only guarded name is `teamai-score` (`default-workflows.ts:129`, `CONTRACTS`). Test: `src/__tests__/score-override.test.ts:146-149`.
- Score contract location: the rules are code in `src/scorers/score-override.ts`, not in the workflow YAML. The YAML is only compared against the shipped `teamai-score` (`score-override.ts:225-233`).
- Score contract entry point: `ScoreOverride` is exported at `src/scorers/score-override.ts:260` as `{ problems, callerWarnings, callerProblems }`. It is registered in `CONTRACTS` at `src/default-workflows.ts:129` and reached through `DefaultWorkflows.overrideProblems` (`default-workflows.ts:142-159`). `DefaultWorkflows` is exported at `default-workflows.ts:171`. It is called per team file at `cache.ts:489-491`.
- The shipped definition is resolved from the teamai layer before the check: `default-workflows.ts:150-152`. The judged name is `SCORE_WORKFLOW = 'teamai-score'` (`src/scorers/judging-workflows.ts:7`). `JUDGING_WORKFLOWS` is at `judging-workflows.ts:15`.
- Score invariants checked for a team `teamai-score` (`score-override.ts:131-218`):
  - Same `inputs`, `defaults.inputs`, `outputs`, and the outputs of inline sub-workflows (`score-override.ts:135-145`).
  - `private: true` (`score-override.ts:155`) and `invoke: deny` (`score-override.ts:157`).
  - Same `setup` as the shipped file (`score-override.ts:159-161`).
  - Only the shipped verbs, with the same `env`, in each step list (`score-override.ts:169-192`).
  - No other workflow step except the inline `score` step (`score-override.ts:201-203`).
  - Prompt steps confined to the directory an earlier step wrote (`score-override.ts:82-94`), with no `scorers:` list (`score-override.ts:96`), and prompts that read `steps.evidence.outputs.rubric` and `schema` (`score-override.ts:99-101`).
  - Publish only as the default does: `teamai score publish`, `deliver: publish`, reports branch, `if: inputs.store` (`score-override.ts:107-123`).
  - Kept steps: `plan`, `score.evidence`, `score.judge`, `score.label`, `score.write`, `score.publish`, `score.settle` (`score-override.ts:21-29`, checked at `score-override.ts:211-218`). `score.check` is also required while a cached scorer has a `check` (`score-override.ts:215`, `:229`).
- Other checks in the same contract: `callerProblems` refuses any team file whose step runs a judging workflow and lists `scorers` (`score-override.ts:250-258`, code `judging_scored`). `callerWarnings` warns on a `teamai-score` step with no `timeout` (`score-override.ts:239-247`). The warning is skipped when the folder inherits teamai's own steps (`cache.ts:499-501`).
- The score contract's codes (`ScoreOverrideCode`, `score-override.ts:16`) are coded diagnostics. A coded refusal drops the kept version (`cache.ts:543-544`), so the default runs. This matches the file's header comment (`score-override.ts:1-7`).
- Scorers sync before workflows, so the score contract sees this pull's scorer cache (`score-override.ts:222-223`, `team-sync.ts:122`).
- Scorer rubric contract is separate: `DefaultScorers` (`src/default-scorers.ts:156`) checks scorer files, not workflow files. It is used by `src/scorers/cache.ts:102` and `:344`.

## Verified names (gap closure, round 2)

- A refused workflow with no kept version falls back to teamai's default: reject logs "teamai's default <stem> stays in effect" when a shipped copy exists and there is no namespace conflict (src/workflow/cache.ts:580-582), and runs() in checkReferences resolves own(workflow) ?? shipped.get(workflow) (src/workflow/cache.ts:1125).
- overrideProblems checks an alias only against CONTRACTS (src/default-workflows.ts:145), so a non-guarded alias such as alias: teamai-share-learnings passes it; loadCachedWorkflow then resolves that alias from team files (src/workflow/cache.ts:181); the only default_override_alias test is src/__tests__/score-override.test.ts:149, and no test for a non-guarded alias was found.
- lineSplitter splits on /\r?\n/ (src/workflow/drivers/local/local-driver.ts:478), so lines it passes on carry no carriage return before the line feed, and writeInfoLine (packages/shared/src/log.ts:59) splits only on newline, so no leftover carriage return before a stream mark arises on that path.
- openRuntime (src/workflow/runtimes/sources.ts:342-348) calls sandboxOptions to read and check the profile's provider options before the sandbox program is found, and the provider field is set from the named profile at src/workflow/runtimes/sandbox-profiles.ts:116.
- takeFleetAttempt (src/workflow/fleet/member.ts:289) first finishes this member's left claims through finishLeftClaims (member.ts:293-295, returning early when one finished), then skips offers its driver cannot run (member.ts:301-317), then takes each run's lock and claims the attempt (member.ts:323-328).

## Workflow cancel: which results stop attempts (run 103 gap closure, 2026-12-04)

Source: /Users/blackened-blue/Desktop/codespaces/teamai-cli at commit 56fabd9e. Read from source only.

**Entry: `workflowCancel`** (`src/workflow-commands.ts:1360`)
- An invalid run id (`!run.success`) returns `cancelRun(...)` directly, with no lock and no stop (`src/workflow-commands.ts:1367`).
- A run id takes the run's driver lock with `takeRunLock(..., { waitMs: 0 })` (`src/workflow-commands.ts:1371`). `takeRunLock` is `src/workflow/store.ts:348`.

**Branch conditions on the result of the locked `cancelRun`** (`src/workflow-commands.ts:1372-1379`)
- `cancelled = cancelRun(..., { heldLock: lock })`.
- `isSettled = 'error' in cancelled && cancelled.error.code === 'run_settled'` (`src/workflow-commands.ts:1373`).
- `stopCancelledAttempts(config, lock, ...)` runs only when `!('error' in cancelled) || isSettled` (`src/workflow-commands.ts:1374`). So it runs:
  - when `cancelRun` returns a success envelope (data), and
  - when `cancelRun` returns error code `run_settled`.
- Any other error code from `cancelRun` (for example `run_not_found`, `invalid_run`, `run_unreadable`, `not_cancellable`, `step_not_found`) does not run `stopCancelledAttempts`. The error is returned as is (`src/workflow-commands.ts:1379`).
- `endRunsPartOfCancelled(config, run.data)` runs after the stop check in every case where the lock is held (`src/workflow-commands.ts:1376`).
- `stopCancelledAttempts` itself returns `undefined` when the run file is missing or corrupt (`src/workflow/runtimes/cancelled.ts:53`). The handler then returns `cancelled` unchanged (`src/workflow-commands.ts:1379`).
- When `takeRunLock` returns `busy` (a live local driver holds the lock), the locked body does not run. The handler falls through to `cancelRun` without `heldLock` and does not call `stopCancelledAttempts` (`src/workflow-commands.ts:1388-1389`). The comment there says the live driver stops the attempts itself.
- When `takeRunLock` throws, `.catch(runRemovalRefusal)` returns an envelope, and no stop runs (`src/workflow-commands.ts:1383`).

**Where the error codes come from** (`src/workflow/run-controls.ts`)
- `cancelRun` is at `src/workflow/run-controls.ts:289`. It returns `run_settled` through `settledRunError` when the run is not `running` (`src/workflow/run-controls.ts:298`), or after reconciling a step-scoped cancel settles the run (`src/workflow/run-controls.ts:307-308`). `settledRunError` is at `src/workflow/run-controls.ts:91-92`.
- `not_cancellable` is at `src/workflow/run-controls.ts:328`. `step_not_found` comes from `missingStepError` (`src/workflow/run-controls.ts:94-96`).
- `run_not_found` is at `src/workflow/engine.ts:200`, and `invalid_run` at `src/workflow/engine.ts:197`.
- A step-scoped cancel that succeeds also triggers `stopCancelledAttempts`. That function reads `state.cancelledAttempts` for the whole run (`src/workflow/runtimes/cancelled.ts:57`), not only the step's attempts.

**Stop of an exec on a step runtime**
- The on_runtime case in `src/workflow/runtimes/cancelled.ts`:
  - `stopLeftInProcess` returns `{ kind: 'on_runtime', left }` when the attempt's placement is neither `in_process` nor `unrecorded` (`src/workflow/runtimes/cancelled.ts:243`). The type is at `src/workflow/runtimes/cancelled.ts:231`.
  - In `stopCancelledAttempts`, `on_runtime` decides whether a login holder that is not in the cancelled set keeps its login (`src/workflow/runtimes/cancelled.ts:117`).
- The stop for an attempt on a runtime is `stopAttempt` (`src/workflow/runtimes/cancelled.ts:343`):
  - It reads the placement, and returns `ended: 'none'` unless the placement is `external` and not `closed` (`src/workflow/runtimes/cancelled.ts:347`).
  - It calls `placed.stopLeftOperation()` (`src/workflow/runtimes/cancelled.ts:368`). If that returns a failure, the attempt is `running` (or released by the person's `--release`). Only after a confirmed stop does it collect and close the place (`src/workflow/runtimes/cancelled.ts:374-379`).
- `stopLeftOperation` is the method at `src/workflow/runtimes/attempt.ts:1428`. It calls `stopLeftRunning(before, handle, left.op)` (`src/workflow/runtimes/attempt.ts:1444`).
- `stopLeftRunning` is at `src/workflow/runtimes/attempt.ts:950`. Its first statement is `await runtime.cancel(op);` (`src/workflow/runtimes/attempt.ts:951`). That is the call that stops the exec on the step runtime. It then polls the runtime for up to `STOP_WAIT_MS` = 15 s (`src/workflow/runtimes/attempt.ts:601`).
- A second function, `stopLeftOperationOnRuntime` (`src/workflow/runtimes/cancelled.ts:421`), does the same `stopLeftOperation()` call. Its caller is `src/workflow/fleet/guardian-stop.ts:56`, not the cancel path.
