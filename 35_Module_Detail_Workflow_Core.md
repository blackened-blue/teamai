# 35. Module Detail: Workflow Core (src/workflow)
<!-- search-anchor: Module Detail: Workflow Core (src/workflow), src/workflow/engine.ts, src/workflow-commands.ts, snapshot.ts, src/workflow/run-controls.ts, src/workflow/drivers/local/local-driver.ts, src/workflow/drivers/skill/tick.ts, handoff.ts, src/workflow/parse.ts, src/workflow/drivers/skill/skill-driver.ts, src/workflow/protocol.ts, run_unreadable, updateRun, readRegularFile, withTeamRevision, withRun, sessionOffers, RunState, leaseNext, for_each, readRun, readSkillState, redactJson -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for workflow core and drivers. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Detail reference for [24. Module Index: Workflow Core](./24_Module_Index_Workflow_Core.md). The index gives each file's role; this page gives the data, config, failure, state and caller detail the index does not.

**Scope:** the top-level non-test files of `src/workflow/` (the 59 files the index lists), and `src/workflow/drivers/local/` and `src/workflow/drivers/skill/` (15 files). Excluded: tests, the conformance files, and the subfolders `discovery/`, `fleet/`, `place/`, `runtimes/` and `steps/`, which the index also leaves out.

**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Repo root for citations: `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`.

**Citation format:** `file:line` is repo-relative. `(:N)` inside a section refers to that section's file. About 1,548 distinct cited lines (212 written as full `file:line`, the rest as `(:N)` in their section). Of these, about 1,541 were checked with Read, in windows that cover each cited line. Roughly 7 lines were not Read (for example `worktree.ts:715`, the `preparedClone` name in `protocol.md`, and the `runtime-steps` caller text); where a claim depends on one of them the text says so. After the final pass (`_review/completion-log-final-33-35.md`), the body contains no open marker: the two that earlier passes left (`confined-launch.ts` and `step-state.ts`) are resolved by the reads cited in those sections. Counts are in `_review/detail-log-35.md`, which predates the final pass.

**Not covered:** a line-by-line reading of every file. Large files (`engine.ts`, `parse.ts`, `worktree.ts`, `handoff.ts`, `protocol.ts`, `workspace.ts`, `local-driver.ts`, `transitions.ts`) list their exports and the states they handle, not every line. Completion passes read the ranges cited in the items they resolved. The first pass is in `_review/completion-log-32-36.md`. A later pass (`_review/completion-log-35-a.md`) completed 13 of the first 15 partial files in its list (records, expression, describe, confined-place, workspace, child-brief, journal, session-host-profiles, skill-driver, run-location, fan-out, handoff, lease-wire). The final pass (`_review/completion-log-final-33-35.md`) resolved `step-state.ts` (the `engine.ts` call lines) and `confined-launch.ts` (the launcher package's writes and the login lock). The other partial files are unchanged from `_review/completion-log-32-36.md`. A later pass (`_review/completion-log-35-b.md`) completed the 15 files of the log's second half: loop, output, parse-context, parse-hitl, parse-roles, parse, protocol, reads, requirements, scope, store, template, whole-workflow, preflight and transitions. `parse.ts` is now read in every range. `transitions.ts` is read in part, and its section lists the unread ranges.

## Table of contents

- [`admission.ts`](#admission-ts)
- [`attempt-marker.ts`](#attempt-marker-ts)
- [`attempt-result.ts`](#attempt-result-ts)
- [`cache.ts`](#cache-ts)
- [`cli-start.ts`](#cli-start-ts)
- [`clone.ts`](#clone-ts)
- [`confined-launch.ts`](#confined-launch-ts)
- [`confined-place.ts`](#confined-place-ts)
- [`confined-step.ts`](#confined-step-ts)
- [`delivery-ledger.ts`](#delivery-ledger-ts)
- [`delivery-schema.ts`](#delivery-schema-ts)
- [`describe.ts`](#describe-ts)
- [`driver-name.ts`](#driver-name-ts)
- [`engine.ts`](#engine-ts)
- [`ephemeral-scope.ts`](#ephemeral-scope-ts)
- [`expression.ts`](#expression-ts)
- [`failure-codes.ts`](#failure-codes-ts)
- [`fan-out.ts`](#fan-out-ts)
- [`folder.ts`](#folder-ts)
- [`handoff.ts`](#handoff-ts)
- [`judge-work.ts`](#judge-work-ts)
- [`kept-setting.ts`](#kept-setting-ts)
- [`lease-wire.ts`](#lease-wire-ts)
- [`leftovers.ts`](#leftovers-ts)
- [`limits.ts`](#limits-ts)
- [`loop.ts`](#loop-ts)
- [`member-tools.ts`](#member-tools-ts)
- [`output.ts`](#output-ts)
- [`parse-context.ts`](#parse-context-ts)
- [`parse-hitl.ts`](#parse-hitl-ts)
- [`parse-roles.ts`](#parse-roles-ts)
- [`parse.ts`](#parse-ts)
- [`part-of-step.ts`](#part-of-step-ts)
- [`pr-delivery.ts`](#pr-delivery-ts)
- [`pr-url.ts`](#pr-url-ts)
- [`protocol.ts`](#protocol-ts)
- [`reads.ts`](#reads-ts)
- [`records.ts`](#records-ts)
- [`requirements.ts`](#requirements-ts)
- [`reserved-drivers.ts`](#reserved-drivers-ts)
- [`retention.ts`](#retention-ts)
- [`run-controls.ts`](#run-controls-ts)
- [`run-location.ts`](#run-location-ts)
- [`scope.ts`](#scope-ts)
- [`session-apps.ts`](#session-apps-ts)
- [`shell-command.ts`](#shell-command-ts)
- [`snapshot.ts`](#snapshot-ts)
- [`step-model.ts`](#step-model-ts)
- [`step-path.ts`](#step-path-ts)
- [`step-state.ts`](#step-state-ts)
- [`store.ts`](#store-ts)
- [`team-pin.ts`](#team-pin-ts)
- [`template.ts`](#template-ts)
- [`types.ts`](#types-ts)
- [`usage-limits.ts`](#usage-limits-ts)
- [`whole-workflow.ts`](#whole-workflow-ts)
- [`workspace.ts`](#workspace-ts)
- [`worktree.ts`](#worktree-ts)
- [`writes.ts`](#writes-ts)
- [`drivers/local/local-driver.ts`](#drivers-local-local-driver-ts)
- [`drivers/skill/child-brief.ts`](#drivers-skill-child-brief-ts)
- [`drivers/skill/child-model.ts`](#drivers-skill-child-model-ts)
- [`drivers/skill/engine-replies.ts`](#drivers-skill-engine-replies-ts)
- [`drivers/skill/job.ts`](#drivers-skill-job-ts)
- [`drivers/skill/journal.ts`](#drivers-skill-journal-ts)
- [`drivers/skill/literals.ts`](#drivers-skill-literals-ts)
- [`drivers/skill/preflight.ts`](#drivers-skill-preflight-ts)
- [`drivers/skill/session-host-profiles.ts`](#drivers-skill-session-host-profiles-ts)
- [`drivers/skill/skill-driver.ts`](#drivers-skill-skill-driver-ts)
- [`drivers/skill/skill-runner.ts`](#drivers-skill-skill-runner-ts)
- [`drivers/skill/skill-state.ts`](#drivers-skill-skill-state-ts)
- [`drivers/skill/tick.ts`](#drivers-skill-tick-ts)
- [`drivers/skill/transitions.ts`](#drivers-skill-transitions-ts)
- [`drivers/skill/turn.ts`](#drivers-skill-turn-ts)

## admission.ts

Role: decides whether a candidate workflow bundle may run: a cached workflow, or the bundle a `from` step's output carries.

Exports: `Admitted` (:20), `Candidate` (:29), `admitWorkflow` (:43), `heldSecret` (:228).

- **Data read/written:** none on disk. Pure checks over the in-memory bundle. The `config` parameter is in the signature (:44) and the body never reads it.
- **Pinned paths:** a cached candidate is keyed as `workflows/<name>.yaml` (:48), and an output candidate parses each file as `workflows/<key>.yaml` (:124, :155), so diagnostics name the same paths a pull uses.
- **Config / constants:** `UNATTENDED_NEEDS` (:198) is the refusal text for `permissions: unattended` without a strict sandbox floor. `redactJson` (:226-231) masks secrets for the check.
- **Failure conditions and returns** (the function returns `{ failure }` and never throws):
  - a cached pinned file holds a secret value: `invalid_inputs` (:53).
  - an unattended step with no `isolation: sandbox` floor, cached bundle: `unattended_unsandboxed` (:58, check at :205-225).
  - an output bundle whose field holds a secret: `invalid_output` (:71).
  - an output field that fails `BundleSchema` (:72-77): `invalid_output`.
  - a bundle file that fails `parseWorkflow`, has `finally`, or holds an unrunnable step (`from`, `prompt_file`, `answer_file`): `invalid_output`, via `parseBundle` (:116-178) and `unrunnableStep` (:181-196).
  - a step that cannot be delivered from `base`: `checked` (:92-96) returns `deliveryProblem`'s failure.
- **State paths:** none created or cleared.
- **Callers** (`src/workflow/engine.ts`):
  - `admitWorkflow` in `admitStart` for a cached workflow (engine.ts:1506) [see verification note below].
  - `admitWorkflow` in `reportAttempt` for an output bundle (engine.ts:3509).
  - `heldSecret` in `reconcileRun` or the start path (engine.ts:1465).

## attempt-marker.ts

Role: reads and writes the attempt marker (`<run>/<attempt>`) in the environment, and the evidence that tells a process which attempt or nested run it belongs to.

Exports: `MarkedAttempt` (:14), `markedAttempt` (:20), `attemptEnv` (:28), `commandStepEnv` (:41), `isCommandStep` (:50), `isAttemptRunner` (:57), `AgentEvidence` (:65), `agentEvidence` (:72), `withoutOuterSessionMarkers` (:89), `withoutAgentEvidence` (:97), `Nested` (:108), `nestedCall` (:117), `nestedStart` (:124), `nestedWorkflowError` (:141).

- **Data read/written:** no files. It reads and builds environment maps. `nestedStart` runs git (`symbolic-ref --quiet --short HEAD`, :131) and reads the cwd through `worktreeCheckout` (:128).
- **Env variables used:** `ATTEMPT_ENV`, `STEP_COMMAND_ENV`, `RUN_MODE_ENV`, `RUN_DIR_ENV`, `EPHEMERAL_CONFIG_ENV` (imports :1-5, from `../launch-context.js` and `@teamai/runtime-protocol`); `AGENT_SESSION_ENV` from `../utils/session-id.js` (:5). The `OUTER_SESSION_MARKERS` set holds `CLAUDE_CODE_CHILD_SESSION` (:86).
- **Config and constants:**
  - Marker value must split into exactly one run id and one attempt id (:11, :20-21).
  - `attemptEnv` sets the marker `<run>/<attempt>`, the run mode, the run dir from `runScratchDir`, and `EPHEMERAL_CONFIG_ENV` when the config is ephemeral (:28-32).
  - `commandStepEnv` adds `STEP_COMMAND_ENV` unless an outer attempt marker differs (:43-46).
  - `isCommandStep` requires the command marker to equal the attempt marker (:50-54).
- **Failure conditions and returns:**
  - `markedAttempt` returns `undefined` for an unset or malformed marker (:21).
  - `nestedStart` refuses a start with one of three shapes: the marker (:117-121), a cwd inside `.teamai/workflow-worktrees` (:128-130), or HEAD on a `teamai/<run>/...` branch (:136-138). A git that did not answer gives no refusal (:133-134).
  - `nestedWorkflowError` builds `nested_workflow` failures, one per shape (:141-148).
- **State paths:** none created or cleared.
- **Callers:**
  - `markedAttempt`: `src/contribute.ts:208`, `src/scorers/score-attempt.ts` (import at :14).
  - `attemptEnv`: `src/workflow/fleet/member.ts:759`; `src/workflow/steps/prompt.ts` (import :20).
  - `commandStepEnv`: `src/workflow/drivers/local/local-driver.ts:1537`, `src/workflow/drivers/skill/skill-runner.ts:459`.
  - `isCommandStep`: `src/workflow-commands.ts:2199`, `src/workflow/part-of-step.ts:31` (inside `commandStepPart`).
  - `nestedStart`: `src/workflow-offers.ts:70`, `src/workflow-commands.ts:549`.
  - `nestedCall`: `src/workflow-commands.ts:920`, `src/workflow-commands.ts:1156`.
  - `agentEvidence`: `src/workflow-commands.ts:424`, `src/workflow/run-controls.ts:106`.
  - `withoutOuterSessionMarkers`: `src/workflow/steps/prompt.ts:520`, `src/workflow/runtimes/tool-caller.ts:106`.
  - `withoutAgentEvidence`: `src/hook-handlers.ts:441`.

## attempt-result.ts

Role: writes and masks an attempt's result file so the copy kept on disk carries no run secret.

Exports: `AttemptResultBody` (:15), `AttemptResult` (:60) with `write`, `mask`, `removeLeft`.

- **Data read/written:**
  - `write` creates the parent directory (:19), then writes the body as JSON through `writeJsonAtomic` after `redactJson` (:20).
  - `mask` reads the file with `readRegularFile` (:28). If it is JSON, it rewrites it with `writeJsonAtomic` only when masking changes it (:45-47). If it is not JSON, it masks the text, including a JSON-escaped form of each secret (:36-40), and writes with `writeFileAtomic` only on change (:40).
  - `removeLeft` lstats the file and removes it with `fs.rm` only when it is a regular file (:55-57).
- **Config and constants:** none. Secrets come from the caller as a `Record<string, string>`.
- **Failure conditions and returns:**
  - `mask` returns silently when the file cannot be read (:28-30).
  - `removeLeft` leaves anything that is not a regular file for the reader to refuse (:52, :57).
  - `write` and `mask` reject on filesystem errors; there is no catch in those functions.
- **State paths:**
  - Created: the result file (`attemptResultPath`, `ATTEMPT_RESULT_FILE = 'result.json'`, `src/workflow/store.ts:179-186`).
  - Cleared: `removeLeft` before a tool starts (:51-57), so an attempt reads only its own result.
- **Callers:**
  - `write`: `src/workflow/drivers/local/local-driver.ts:427`, `src/workflow/steps/prompt.ts:722`, `src/workflow/confined-step.ts:173`, and `writeResult` in `src/workflow/runtimes/sources.ts:41`.
  - `mask`: `src/workflow/drivers/local/local-driver.ts:1246`.
  - `removeLeft`: called by `src/workflow/runtimes/attempt.ts:1231` for a tool attempt that is not reconnected, so the result an earlier run left is removed (`src/workflow/runtimes/attempt.ts:1229-1231`).

## cache.ts

Role: syncs the team's workflow files from the pulled checkout into the local workflow cache, and loads cached workflows by name.

Exports: `SyncWorkflowOptions` (:41), `SyncWorkflowResult` (:46), `namespaceConflictOf` (:159), `loadCachedWorkflow` (:173), `startingAlias` (:188), `resolveStart` (:197), `listCachedWorkflows` (:218), `workflowFileNames` (:279), `syncWorkflowDefinitions` (:298), `loadWorkflowTree` (:866), `loadWorkflowBundle` (:964), `loadWorkflowBundleAt` (:984), `teamCommitReach` (:1004), `withTeamRevision` (:1027). `dropsKeptVersion`, `workflowsRunBy`, `loadWorkflowTree`'s types are exported at :721-:773.

- **Data read/written:**
  - Cache file per workflow: `<dataHome>/workflows/cache/<name>.json` (`cacheDir` :93-102, `cachePath` :104-106). In self mode the directory is `<dataHome>/workspaces/<managed id>/workflows/cache/` (:97-98).
  - Written with `writeJsonAtomic` at :549 (re-stamp of a kept entry whose team revision is no longer reachable), :578 (a namespace-conflict marker), and :617 (a validated definition, with `relativePath`, `sourceHash`, `teamRevision`, `files`, `inherited`, `content`, `definition`, `validatedAt`).
  - Read through `readRegularFile` in `readCache` (:120-132), which parses with the `CacheFileSchema` shape (:109-112): `definition.schemaVersion` must be `v1alpha1` and `definition.name` must be present.
  - Team workflow files are read from `knowledgeRoot` via `Resources.survey(RESOURCE_LAYOUTS.workflows, ...)` (:300, :324).
  - `withTeamRevision` clones the team repo into a `mkdtemp` directory under `os.tmpdir()` (:1048) and removes it in `finally` (:1066).
- **Config and constants:**
  - `getDataHome`, `isSelfMode`, `getBusinessRoot` choose the cache directory (:94-98).
  - Workflow name must match `^[A-Za-z0-9][A-Za-z0-9._-]*$` (:174), else `loadCachedWorkflow` returns null.
  - `dryRun` skips every write (:549, :578, :607, :628).
  - Sync reads a manifest through `resolveResourceNamespaces` (:310-322); a manifest that cannot be read falls back to an empty namespace set (:320).
- **Failure conditions and returns:**
  - `loadCachedWorkflow` returns `null` when the name is invalid (:174), when neither the team cache, an alias, nor the shipped default runs (:184), or when two namespaces define the name (:181, :184 via `readConflict`).
  - `readCache` returns `null` on an unreadable file or invalid JSON (:121-131).
  - `syncWorkflowDefinitions` does not throw to the caller: "Nothing here fails the caller" (:296). An invalid file keeps its last cached version, and a never-valid file stays unrunnable (:294-295).
  - `withTeamRevision` returns `{ failed }` when the commit is not present after `git fetch origin` (:1041-1042), or when git cannot answer (:1046); a thrown error inside `use` becomes `{ failed }` (:1063-1064).
  - `teamCommitReach` returns `{ kind: 'missing', ... }` when the fetch fails (:1012) or the commit is still absent (:1014).
  - `dropUnsettled` (:262-276) deletes cache files for names this sync did not settle.
- **State paths:**
  - Created: the cache JSON files (:617) and conflict markers (:578).
  - Cleared: `dropUnsettled` removes unsettled entries at the end of a sync (:628, :274); `withTeamRevision` removes its temp clone (:1066).
- **Callers:**
  - `syncWorkflowDefinitions`: `src/scorers/team-sync.ts:122`; and `loadWorkflowBundleAt` inside `withTeamRevision` (`src/workflow/cache.ts:986`).
  - `loadCachedWorkflow`: `src/workflow/engine.ts:1488`, `src/workflow-commands.ts:587`, `src/workflow/cache.ts:198` (inside `resolveStart`).
  - `resolveStart`: `src/status.ts:625`, `src/workflow-offers.ts:71`.
  - `withTeamRevision`: `src/workflow/team-pin.ts:121`, `src/benchmark/start.ts:602`.

## cli-start.ts

Role: starts a workflow as one of the CLI's own automatic starts (no agent evidence, recorded as started by `cli`).

Exports: `startAsCli` (:11).

- **Data read/written:** none directly; it forwards to `client.start`.
- **Fixed values:** the call passes `caller: { evidence: { kind: 'none' }, confirmed: false, mode }` and `startedBy: 'cli'` (:12). `startedBy` values are defined in `STARTED_BY` (`src/workflow/types.ts:349`).
- **Failure conditions:** none in this file; any refusal comes back as the `WorkflowEnvelope` from `client.start`.
- **State paths:** none.
- **Callers:**
  - `src/workflow-commands.ts:711` (`startAsCli(client, name, { ...start, mode: caller.mode, partOf })`).
  - `src/session-flow/finished-sessions.ts:495` (starts the finished-session workflow).

## clone.ts

Role: Zod schemas for the clone place a step opens with `workspace: { clone }` (commit, team selection, team treatment).

Exports: `CommitSchema` (:8), `TeamSelectionSchema` (:11), `TeamPathSchema` (:27), `CloneTeamSchema` (:47), `ClonePlaceSchema` (:64). Types `TeamSelection` (:21), `CloneTeam` (:52), `InstalledTeam` (:55), `ClonePlace` (:70).

- **Data read/written:** none. Schemas only.
- **Config and constants:**
  - `commit` must be a full 40-character hex commit (:8).
  - `TeamSelectionSchema` is `.strict()` with `primaryRole`, `additionalRoles`, `projects`, `subscribedTags`, `excludedSkills`, `enabledAgents` (:11-19); `enabledAgents` is non-empty when present (:18).
  - `TreatmentSchema` accepts `'pulled'`, `{ without: [paths] }`, or a ref string other than `none` (:41-45).
  - `CloneTeamSchema` accepts `{ treatment: 'none' }` or a revision with selection and treatment; `recall` is optional (:47-50).
  - `ClonePlaceSchema` is `.strict()` with `commit`, optional `repo`, and `team` (:64-68).
- **Failure conditions and returns:** a parse fails when the commit is not 40 hex characters (:8), when a team path contains `\`, `.`, `..` or an empty segment (:27-30), when `without` is empty (:43), or when a ref is `none` (:44). Zod returns the error; this file throws nothing.
- **State paths:** none.
- **Callers:**
  - `ClonePlaceSchema`: `src/workflow/parse.ts:1906` and `src/workflow/workspace.ts:15`.
  - `CloneTeamSchema` has no caller outside this file (grep over `src/`).

## confined-launch.ts

Role: runs a prompt confined to one readable directory on the member's machine: which confined tools are installed, their levels, and the env and home a run gets.

Exports: `isConfinedTool` (:33), `installedConfinedTools` (:38), `confinedEnvNames` (:58), `confinedAccess` (:63), `ConfinedToolLevel` (:67), `confinedToolLevel` (:74), `confinedToolLevels` (:89), `ConfinedOffer` (:96), `confinedOffers` (:106), `ConfinedInput` (:124), `ConfinedRun` (:127), `ConfinedResult` (:136), `runConfined` (:195).

- **Data read/written:** resolves the tool executable through `resolveCliPath` (default in each lookup, :33-106). A run's env is a copy of `process.env` (:139) with `RUN_MODE_ENV` set (:163). Login credentials are checked and may be written back (:177-184).
- **Config and constants:** `ToolLookup` supplies `resolveTool` (default `resolveCliPath`). `confinedEnvNames(tool)` returns the env names the tool needs (:58).
- **Failure conditions and returns:** `runConfined` returns `{ ok: false, code, message }` (never throws to the caller):
  - `confined_tool_unavailable` when the executable is not found (:198) or the tool's home is gone (:206).
  - `login_held` or `login_missing` from the Codex login hold (:177), and `login_not_written_back` from its release (:184); `runConfined` returns them unchanged from the launcher.
  - `login_not_written_back` when the kept login cannot be written back (:184).
  - `confined_failed` when the run throws (:209).
  - Success is `{ ok: true, reply, run }` (:221).
- **State paths:** `runConfined` (`src/workflow/confined-step.ts:150-152`) passes the step's attempt directory as `group`. The launcher, `runConfined` in `packages/runtime-tools/src/confined.ts:494`, runs the tool in a temporary directory under `os.tmpdir()`, named `teamai-confined-*`, that it removes in `finally` (`packages/runtime-tools/src/confined.ts:495`, `:524`). There it writes the prompt and schema, the Claude settings as `claude-settings.json` (`packages/runtime-tools/src/confined.ts:127`), and for OpenCode its data directories, database and config (`packages/runtime-tools/src/confined.ts:203-217`). Under `group` it writes the Codex home `tool-home/codex/config.toml` (`packages/runtime-tools/src/confined.ts:320-323`) and the tool's process-group record `group-<pid>.json` (`packages/shared/src/process-group.ts:342-345`, called from `packages/runtime-tools/src/headless.ts:25`). The Codex login hold: `CONFINED_DEPS.holdCodexLogin` (`src/workflow/confined-launch.ts:169-176`) calls `holdLoginFrom` (`src/workflow/runtimes/login.ts:471`), which reads the member's login in the source home (`login.ts:480`) and takes the login lock `<teamai home>/logins/<tool>.lock` (`login.ts:80-82`), which `placeLock` writes (`login.ts:125`). The login is copied into the run's Codex home with mode 0600 (`login.ts:205-265`). The release lock `<teamai home>/logins/<tool>-release.lock` (`login.ts:339-341`) is taken by `underReleaseLock` (`login.ts:344`), which `releaseLogin` (`login.ts:358`), `replaceOwnLock` (`login.ts:367`) and `endLogin` (`login.ts:391`) use. `holdLoginFrom` takes that release lock only through `replaceOwnLock`, when it swaps in its copied login. Its release (`endLogin`) writes a refreshed login back to the source home, then frees the lock.
- **Callers:** `runConfined`: `src/workflow/confined-step.ts:150`. `confinedOffers`: `src/workflow/drivers/local/local-driver.ts:722` and `src/scorers/judges-here.ts:46`. The skill driver's `sessionOffers` does not call `confinedOffers`; it uses `sessionToolJudge` and `confinedToolLevel` (see `session-host-profiles.ts`).

## confined-place.ts

Role: checks the directory a `workspace: { confined }` step runs in, under `$TEAMAI_RUN_DIR`, and reads the `confined.json` in it that sets the level.

Exports: `CONFINED_FILE` (:19), `ConfinedFileSchema` (:26), `ConfinedFile` (:33), `ConfinedDir` (:40), `ConfinedDirCheck` (:42), `checkConfinedDir` (:125), `confinedCandidates` (:152), `ConfinedDecision` (:161), `ConfinedRequest` (:166), `decideConfined` (:197).

- **Data read/written:**
  - Reads `<dir>/confined.json` through `readRegularFile` (:78), parsed as JSON and checked by `ConfinedFileSchema` (:26-33).
  - Stats the directory and its real path (:102-109), rejecting a symlink (:104), a non-directory (:106), or a path outside the run directory (:109).
- **Config and constants:**
  - `CONFINED_FILE = 'confined.json'` (:19).
  - The level, the tool order, and the reply schema come from `ConfinedFileSchema` (:22-26).
  - `HOW` is the instruction text shown in refusals (:47).
- **Failure conditions and returns:**
  - `checkConfinedDir` returns `{ ok: false, failure }` with code `confined_invalid` for a missing directory, a symlink, a non-directory (:102-106), a missing or non-JSON `confined.json` (:135), or a file that fails the schema (:116).
  - `decideConfined` returns `{ kind: 'fail', failure }` when the check fails (:201), `{ kind: 'hold', held }` when no tool offers the level or resolves the model (:207, :211, :216), or `{ kind: 'grant', lease }` otherwise (:221).
- **State paths:** none written. The directory and `confined.json` are written by an earlier step.
- **Callers:** `decideConfined` is called by `src/workflow/engine.ts:1952`, and it calls `checkConfinedDir` first (`src/workflow/confined-place.ts:197-199`). `checkConfinedDir` has no other caller: `src/workflow/confined-step.ts` calls neither function (a search of `src` found none). The request is built in `src/workflow/engine.ts:1952-1953`, with `runDir` set to `runScratchDir(config, run.id)`.

## confined-step.ts

Role: runs a confined lease of a step on the first of its tools that resolves a model, on a driver or a step runtime that answers confined prompts.

Exports: `ConfinedStepReport` (:29), `ConfinedStepEnd` (:35), `ConfinedStepLease` (:38), `ConfinedStepInput` (:40), `runConfinedStep` (:137), `RuntimeConfinedInput` (:195), `runConfinedStepOnRuntime` (:211).

- **Data read/written:**
  - Reads the reply schema file (`JSON.parse(await readRegularFile(file, 'utf8'))`, :92).
  - Writes the raw reply through `AttemptResult.write` (:173) and a failed report to the attempt result file `attemptResultPath` (:157).
- **Config and constants:** none beyond the lease terms. The lease terms come from `ConfinedStepLease` (:38).
- **Failure conditions and returns:**
  - `kind: 'unresolved'` with a reason when the lease names no usable tool (:142, :217).
  - A schema file that fails to read or parse gives `confined_invalid` (:99).
  - `runConfinedStepOnRuntime` returns a failed report with `runtime_failed` when a runtime finishes a different tool (:268), `confined_failed` when the kept prompt is missing (:274) or the run was stopped (:289), `confined_reply_invalid` when the reply fails the outputs check (:280), and `runtime_lost` when the runtime stops answering (:293).
  - `kind: 'ran'` carries the report in every other case.
- **State paths:** writes the attempt result file through `AttemptResult.write` (:173).
- **Callers:** `runConfinedStep` is called from `runConfinedHere` in `src/workflow/drivers/skill/skill-runner.ts:473-475` and from `src/workflow/drivers/local/local-driver.ts:1610`. The local driver calls `runConfinedStepOnRuntime` instead when a runtime slot is used (`src/workflow/drivers/local/local-driver.ts:1608-1609`).

## delivery-ledger.ts

Role: holds the run's delivery bookkeeping (next delivery, unresolved create, completion) apart from locks and network calls.

Exports: `deliveringStep` (:20), `TeamCheckout` (:31), `nextDelivery` (:46), `unresolvedCreate` (:82), `sameCreate` (:89), `DeliveryApplied` (:110), `completeDelivery` (:124), `resolveCreate` (:151).

- **Data read/written:** mutates the in-memory `RunState` passed in (`deliveries`, `creating`, `steps`, and `copies` reads). No disk and no network.
- **Config and constants:**
  - A step delivers while its status is `delivering` (:56).
  - `recordReceipt` appends to `run.deliveries` once per URL (:102-106).
  - Lookup thresholds in `resolveCreate`: forget a request after 2 empty lookups (`none >= 2`) or 3 failed lookups (`failed >= 3`) (:162).
- **Failure conditions and returns:**
  - `nextDelivery` returns `undefined` unless the run is running (:50), and skips a delivery when a waiting key matches or a leased step writes the branch (:59).
  - A delivery with no checkout or base fails with `deliveryFailure(..., { kind: 'no_checkout' })` (:62-64).
  - `completeDelivery` leaves the job listed when the outcome is a failure, and awaits a `branch_ahead` fault while the branch is unchecked (:139-142).
  - `resolveCreate` returns `{ requeueEnd: false }` when no matching request is listed (:154).
- **State paths:** only the in-memory run. `run.creating` entries are dropped by `forgetCreate` (:94-99) when a receipt is recorded or the lookup thresholds pass.
- **Callers:** `nextDelivery`: `src/workflow/engine.ts:2311`. `completeDelivery`: `src/workflow/engine.ts:2339`. `resolveCreate`: `src/workflow/engine.ts:2344`. `unresolvedCreate`: `src/workflow/engine.ts:2299`, `:2312`. `deliveringStep`: `src/workflow/engine.ts:2259`.

## delivery-schema.ts

Role: Zod schemas for the delivery data a run file and a snapshot keep (commit ids, delivery receipt, unresolved create).

Exports: `CommitIdSchema` (:6), `DeliveryReceiptSchema` (:9), `DeliveryKey` type (:24), `UnresolvedCreateSchema` (:27), `UnresolvedCreate` type (:32), `DeliveryReceipt` type (:17). `DeliveryKeySchema` (:20) is module-private.

- **Data read/written:** none. Schemas only.
- **Config and constants:**
  - `CommitIdSchema` accepts a 40- or 64-character lowercase hex id (:6).
  - `DeliveryReceiptSchema` holds `url` (a `PrUrlSchema` from `pr-url.ts`), `branch`, `base`, `step`, `pass` (:9-15).
  - `DeliveryKeySchema` holds `step`, `pass`, `settledAt`, `branch`, `head` (:20-22).
  - `UnresolvedCreateSchema` extends the key with `target` and `lookups` counters `{ total, none, failed }`, defaulting to zero (:27-30).
- **Failure conditions:** a non-matching commit id or a non-integer `pass` fails the Zod parse (:6, :14, :21). No throws in this file.
- **State paths:** none.
- **Callers:** `src/workflow/snapshot.ts:11` imports all three schemas; it uses `DeliveryReceiptSchema` at :76 and `UnresolvedCreateSchema` at :78.
- **Lease fields in a handover:** `LEASE_RULES` (`src/workflow/snapshot.ts:316`) publishes `attempt` and `revision`, rewrites `driver`, and drops `session`, `unenforced`, `expiresAt`, `leasedAt`, `runMode`, `runtime`, `limits` and `confined`. A lease another machine held is released on handover.

## describe.ts

Role: describes a workflow for a start: its inputs, which steps need an AI tool, and the gates and facts a driver must answer.
Exports: `LocalRoute` (:13), `GateGuards` (:16), `needsAiTool` (:58), `definitionNeedsAiTool` (:63), `WorkflowDescription` (:70), `describeWorkflow` (:159).
- **I/O:** none. **Failures:** none thrown. **Callers:** `describeWorkflow`: `src/workflow/protocol.ts:664, 855, 869`, `src/workflow-published-runs.ts:172`, and `src/workflow/engine.ts:1906` (a `source: 'team'` describe with `ceiling: 1`); `definitionNeedsAiTool` calls it at `src/workflow/describe.ts:66`. The skill driver's describe goes through `context.client.describe` (`src/workflow/drivers/skill/skill-driver.ts:526`), which passes the session's `sessionOffers` as `can.confined`.

## driver-name.ts

Role: parses a driver name from `--driver` or `workflows.driver` into a reserved driver, the host driver, or an external definition.

Exports: `DriverNameSchema` (:11), `DriverName` (:13), `LOCAL_DRIVER` (:16), `LOCAL_DEFINITION` (:19), `HOST_DRIVER` (:25), `Driver` (:28), `parseDriver` (:32).

- **Data read/written:** none.
- **Config and constants:**
  - Name format `^[A-Za-z0-9][A-Za-z0-9._-]*$` (:9).
  - `LOCAL_DRIVER` is `RESERVED_DRIVERS.local` (:16), the default when neither `--driver` nor `workflows.driver` names one (comment :15).
  - `LOCAL_DEFINITION` is the literal `teamai-local` (:19), the definition the local driver runs.
  - `HOST_DRIVER` is `RESERVED_DRIVERS.host` (:25); no file defines it (comment :22-23).
- **Failure conditions and returns** (`parseDriver` never throws):
  - a value that is not a string matching the format returns `{ ok: false, reason }` (:35).
  - `fleet` returns `{ ok: false }` ("no driver of it exists yet") (:45).
  - `local`, `skill`, `none` return the reserved names (:38-43).
  - `host` and every other valid name return `{ external: name }` (:47-48).
- **State paths:** none.
- **Callers:**
  - `parseDriver`: `src/default-driver.ts:25`, `src/workflow-commands.ts:1104`.
  - `LOCAL_DRIVER`: `src/default-driver.ts:51`, `src/doctor-sandboxes.ts:10`.

## engine.ts

Role: the workflow engine's run lifecycle: starts runs, leases steps to drivers, takes their reports and settles runs. Large file (about 3,740 lines); this section covers the exports and the states they handle.

Exports (selection): `SETTLED_ATTEMPTS_LIMIT` (:95), `ReportInput` (:97), `error` (:153), `ok` (:161), `withIgnored` (:169), `withRun` (:191), `finishRun` (:695), `reconcileRun` (:1432), `admitStart` (:1481), `startRun` (:1534), `createRun` (:1577), `leaseNext` (:2367), `reportable` (:3487), `reportAttempt` (:3563). Others: `personSteps` (:477), `parseReads` (:852), `restartQueued` (:1839), `parseResponsePayload` (:2917), `parseReport` (:2958), `parseNextPayload` (:3139), `resumableSessions` (:3302), `continuedConversations` (:3313).

- **Data read/written:**
  - Run file, through `updateRun` in `withRun` (:199-214), `createRun` (:1630) and `leaseNext`'s update (:2255, :2307, :2347). Each write sets `updatedAt` (:211).
  - Scratch `runs/<run>/scratch/` is removed when a run finishes: `fs.rm(runScratchDir(...))` (:714).
  - Run records: `queueRunRecord` at start (:1651) and at finish (:715), then `publishRunRecords` (:1651, :2364). Records are in `records.ts`.
  - Settled evidence is staged before a save when a step succeeded (`stageSettledEvidence`, :210; imported from `place/place.js` at :32).
  - Team pin: `TeamPin.capture(config)` at create (:1594) and `TeamPin.keepPatch` when a local patch exists (:1629).
  - Retention: a run's `retainedUntil` is set at its first end from `resolveRetention` (:697-701).
- **Config and constants:**
  - `SETTLED_ATTEMPTS_LIMIT = 32` (:95), referenced at :3224 in the settled-attempt trimming.
  - Run id format is checked by `isRunId` in `withRun` (:197).
  - Run start fields: `schemaVersion: 'v1alpha1'`, `revision: 1`, `status: 'running'`, `steps` pending (:1598-1620).
- **Failure conditions and returns:**
  - `withRun` returns `invalid_run` for a malformed id (:197), `run_not_found` when the file is missing (:200), `busy` when the lock is held (:220), and `run_unreadable` for a corrupt run (:222).
  - `admitStart` returns `workflow_namespace_conflict` (:1493), `workflow_not_found` (:1495), `invalid_inputs` (:1501), and forwards the tree or admission failure code (:1505, :1509).
  - `createRun` returns `requirement_unmet` (:1585), `invalid_inputs` for a secret in an input (:1588) or an item-limit mismatch (:1591), and `busy` or `run_unreadable` when the run file cannot be written (:1636, :1638).
  - `reportAttempt`'s admission refusals are `invalid_output` (:3521, :3530) and `confined_report_mismatch` (:3549, :3553, :3557).
  - `leaseNext` returns `{ error }` from `claimRun` or `leaseRefusal` (:2377, :2386), except `run_offered`, which keeps the offer and hands out no lease (:2386-2387).
  - `finishRun` returns `{ kind: 'finalizing' }` when a finally scope is entered (:697), else `{ kind: 'settled', queued }` (:716-718).
- **State paths:**
  - Created: run file (:1630); `retainedUntil` on the first end (:697-701); the start record (:1651).
  - Cleared: scratch dir on finish (:714). A grep for `rm(` in this file finds only that call, so run-file removal is not in this file.
  - `leaseNext` with `options.claim` takes the run through `claimRun` and reconciles taken copies first (:2373-2381).
- **Callers:**
  - `startRun`: `src/workflow/protocol.ts:990`.
  - `leaseNext`: `src/workflow/protocol.ts:909`, `src/workflow/protocol.ts:735` (inside a closure).
  - `reportAttempt`: `src/workflow/protocol.ts:1051`, `src/workflow/protocol.ts:947`.
  - `reportable`: `src/workflow/protocol.ts:1050`.
  - `finishRun`: `src/workflow/run-controls.ts:54`.
  - `withRun`: `src/workflow/run-controls.ts:49`.
  - `createRun`: `src/workflow/fleet/member.ts:1082`.
  - `admitStart`: `src/workflow-commands.ts:658`.

## ephemeral-scope.ts

Role: builds a temporary config and data home for a run started where no `teamai init` serves the directory, and removes it when the run ends.

Exports: `EphemeralScope` type (:16), `EphemeralScope` object with `open` (:59).

- **Data read/written:**
  - Creates `teamai-ephemeral-*` under `os.tmpdir()` (:32).
  - Writes `<root>/team/teamai.yaml` when no team repo is given (:43), and `<root>/data/config.yaml` (:38, :46). Both are written with `writeRegularFile`.
  - Reads the team config back with `readEphemeralConfig` and `loadTeamConfig` (:47-48).
- **Config and constants:**
  - The generated team config is `{ team: 'ephemeral', repo: '', provider: 'git', usageReport: false }` (:43).
  - The generated member config is `{ repo: { localPath, remote: '' }, username, scope: 'workspace' }` (:46). The username is `os.userInfo().username`, else `member` (:18-25).
  - A given `teamRepo` is used only when its `teamai.yaml` exists (:36).
- **Failure conditions and returns:**
  - When the written config cannot be read back, or the team config does not load, `open` throws an Error that tells the user to run `teamai init` and retry (:50).
  - Any error after the directory is created calls `close()` and rethrows (:53-55).
- **State paths:**
  - Created: the temp root, at `open` (:32).
  - Cleared: `close` removes the root recursively (:33). The caller invokes it when the run ends (see Callers).
  - Comment at :5-6: a run killed before `close` leaves nothing a later run reads, because each run builds a new scope.
- **Callers:** `src/workflow-commands.ts:871-872` (dynamic import, then `EphemeralScope.open(process.cwd(), teamRepo)`); `close` is called after the run ends (`src/workflow-commands.ts:863` comment).

## expression.ts

Role: the workflow expression language: parses and evaluates `if` conditions and template reads over inputs, steps and items, with JSON type helpers.
Exports (selection): `jsonType` (:27), `parseFields` (:276), `parseExpression` (:679), `typeProblems` (:632), `evaluateExpression` (:829), `expressionPaths` (:871), `resolvePath` (:749), `isTruthy` (:795).
- **I/O:** none. **Failures:** `ExpressionError` is thrown while parsing (19 `throw new ExpressionError` sites, e.g. :200, :216, :264, :268) and caught by `parseExpression`, which returns `{ ok: false, column, message }` for an `ExpressionError` and rethrows any other error (`src/workflow/expression.ts:679-690`). **Callers:** `parseExpression` is called by `src/self-improvement.ts:52`, `src/workflow/parse.ts:450, 538, 941, 961, 1486, 1521, 2161`, `src/workflow/whole-workflow.ts:155`, `src/workflow/engine.ts:780, 864, 882, 891`, and `src/workflow/template.ts:123, 388`.

## failure-codes.ts

Role: the list of every failure code teamai sets on a step or run. A run record keeps a code only when it is listed here.

Exports: `FAILURE_CODES` (:11), `FailureCode` (:112), `isFailureCode` (:115).

- **Data read/written:** none.
- **Config and constants:** `FAILURE_CODES` is a `const` array of about 200 string literals (:11-110). It spreads `LIMIT_FAILURES` from `requirements.ts` (:16). The header comment (:7-9) says the lint rule `teamai/workflow-failure-codes` rejects a code literal under `src/workflow` that is not listed here and not a judge code.
- **Failure conditions and returns:** `isFailureCode` returns false for any string not in the list (:115-117). No throws.
- **State paths:** none.
- **Callers:** `src/workflow/records.ts:45` (`isFailureCode(failure.code)`), with the import at :37.

## fan-out.ts

Role: rules for `for_each` steps: the items a step runs, how item instances are added, and the step's settled result.

Exports: `isItem` (:16), `itemsOf` (:21), `addItems` (:26), `expandItems` (:48), `itemsAfter` (:87), `afterStanding` (:127), `startedItems` (:134), `itemLimit` (:142), `itemLimitMismatch` (:158), `SettledItems` (:173), `itemsSettled` (:183), `keptResults` (:197).

- **Data read/written:** mutates the in-memory `RunState` in `addItems` (:26) through `run.steps`. No disk.
- **Config and constants:** a `for_each` step's limit comes from `itemLimit` (:142-152), which renders `forEach.maxParallel` against `inputs`; a value that is not a whole number from 1 returns `{ ok: false, message }` (:151).
- **Failure conditions and returns:**
  - `expandItems` returns `invalid_items` when the value is not an array (:49).
  - `itemsAfter` returns `invalid_items` for a malformed `after` (:88).
  - `expandItems` returns `item_cycle` when items run after each other in a cycle (:65).
  - `itemLimitMismatch` returns a message string when the limit does not fit (:158).
- **State paths:** item instances are added to `run.steps` in `addItems`. Nothing is cleared here.
- **Callers:** `src/workflow/engine.ts`: `isItem` (:1061, :1084, :1107, :1970), `expandItems` (:1108), `addItems` (:1117), `itemLimit` (:1197), `itemsOf` and `itemsAfter` (:1209-1210), `afterStanding` (:1214), `startedItems` (:1217), `itemsSettled` (:1260), and `itemLimitMismatch` (:996 for a child workflow, :1589 in `createRun`). Also `keptResults`, `itemsOf`, `itemsAfter` and `isItem` in `src/workflow/run-controls.ts:336, 560-595`, `src/workflow/limits.ts:33, 199`, `src/workflow/workspace.ts:630-743` and `src/workflow/scope.ts:280`.

## folder.ts

Role: reads a workflow folder (`workflows/<name>/WORKFLOW.yaml` and its files) as hashed, size-limited text, and pins and prunes stored copies.

Exports (through the `WorkflowFolder` object at :228): `read` (:43), `withinLimit` (:83), `shipped` (:224), `hash` (:109), `dir` (:123), `env` (:131), `named` (:138), `pin` (:160), `prune` (:207). Also `WORKFLOW_MARKER` (:22), `WorkflowFolderFile` (:28), `WorkflowFolderRead` (:35), `MAX_BYTES` (:25).

- **Data read/written:**
  - Reads the folder through `FolderFiles.read(folderDir)` and the git index through `git ls-files -s -z` (:50-52). Non-UTF-8 files make the folder invalid (:77).
  - Stored copies: `<dataHome>/workflows/folders/<sourceHash>` (`dir`, :123-124). Only a 64-hex-character hash is accepted (:120, :124).
  - `pin` writes files into a sibling staging directory `.<hash>.<random>` (:180), creates the files with `writeFile` (:186, mode 0755 or 0644), and `rename`s the staging directory to the target (:190).
  - The lock beside a folder is `.<basename>.lock` (`lockOf`, :148-149), taken with `withFileLock` (:164, :215).
- **Config and constants:**
  - `MAX_BYTES = 1024 * 1024` (:25) per folder, counted over file contents (:84-91).
  - `UNREFERENCED_GRACE_MS = 60 * 60 * 1000` (:200): `prune` keeps a folder stored less than an hour before `now` (:218).
  - `PIN_WAIT = { attempts: 200, delayMs: 50 }` (:153), so a pin waits about 10 s for the lock.
  - `env` sets `WORKFLOW_DIR_ENV` to the folder path with forward slashes (:134).
- **Failure conditions and returns:**
  - `read` returns `{ kind: 'invalid', problem }` for a file that is not UTF-8 (:77), for a total over 1 MB (:87-90), or when `FolderFiles.read` reports problems (:66).
  - `pin` throws when the hash is malformed (:163), or when the lock is not acquired within `PIN_WAIT` (:166-167); the message tells the user to delete the lock file if no teamai process runs.
  - `store` keeps an existing folder and only touches its mtime (:173-177). A failed rename is ignored when the target now exists (:193); otherwise the error is rethrown (:193).
  - `gitModes` returns an empty map when git fails (:59-61).
- **State paths:**
  - Created: `<dataHome>/workflows/folders/<sourceHash>` (:190) and the `.<hash>.lock` file while `pin` or `prune` holds it.
  - Cleared: `prune` removes a stored folder no run references, older than the grace period (:215-219). Staging directories are removed in `finally` (:195).
- **Callers:**
  - `WorkflowFolder.shipped`: `src/default-workflows.ts:45`.
  - `WorkflowFolder.hash`: `src/default-workflows.ts:74`.
  - `WorkflowFolder.read`: `src/scorers/folder.ts:40`, `src/dashboard/layered-resources.ts:259`.
  - `WorkflowFolder.dir`: `src/dashboard/layered-resources.ts:265`.
  - `WorkflowFolder.MAX_BYTES`: `src/dashboard/layered-resources.ts:269`.
  - `WorkflowFolder.pin`: `src/workflow/engine.ts:1545`, `src/workflow/fleet/member.ts:1466`.
  - `WorkflowFolder.prune`: `src/workflow/leftovers.ts:778`.

## handoff.ts

Role: moves a run between installs through teamai-reports: publishes a run's state, claims or takes over an offered run, and reconciles copies taken over. About 1,630 lines; this section covers the refusals and entry points.

Exports (selection): `HandoffError` (:41), `Result` (:71), `publishRun` (:266), `STALE_WINDOW_MS` (:770), `publishRunEnd` (:800), `offerToPerson` (:845), `offeredToPerson` (:857), `claimRun` (:893), `Takeover` (:910), `takeoverFor` (:913), `claimOffered` (:923), `leaseRefusal` (:939), `resumeRun` (:989), `settledSteps` (:1019), `carriedRun` (:1116), `reconcileTakenCopies` (:1143), `takeoverRefusal` (:1341), `handedRun` (:1430), `definitionsOf` (:1450).

- **Data read/written:**
  - Snapshot file on teamai-reports at `workflows/runs/<run>/state.json` (`snapshotPath`, `snapshot.ts:151-154`). Written to a reports worktree with `writeRegularFile` (:492-493) and read with `readReportsOriginFile` (:967).
  - Run file updated under the lock with `updateRun` (:401, :786).
- **Config and constants:** `STALE_WINDOW_MS = 60 * 60_000` (:770) is the age after which a run's write is treated as stale (used at :766).
- **Failure conditions and returns:** each refusal is a `HandoffError` with a code. Codes found in the file include `unsupported_repo` (:113), `reports_unreachable` (:175, :225), `not_owner` (:182, :200), `run_mismatch` (:191), `state_conflict` (:209), `place_kept` (:271), `run_not_found` (:301, :402), `sessions_not_archived` (:484), `records_pending` (:501), `reports_failed` (:509), `commit_missing` (:569, :592, :606), `branch_diverged` (:578, :1160), `origin_unavailable` (:621), `run_offered` (:979), `workspace_base` (:1154).
- **State paths:** the run file on the local machine, and the snapshot on teamai-reports.
- **Callers:** `claimRun`: `src/workflow/engine.ts` (`leaseNext`, :2373-2375). `publishRun`: `src/workflow-commands.ts:1437`, inside `whileNoDriverHere`. `takeOver` (step-state) is called at `src/workflow/handoff.ts:1420`.

## judge-work.ts

Role: lists a run's passes that a judge can judge, and which of them this install judges for the scorers their steps list.

Exports: `ScorablePass` (:13), `settledHere` (:19), `judgeablePasses` (:27), `scoredPasses` (:46).

- **Data read/written:** none. Reads the run in memory through `runPasses` and `stepDefinitions`.
- **Config and constants:** the scorer list is `definition.scorers?.names` (:50). Only prompt and workflow steps count: `agentPassOf` and `agentSucceeded` (:8, :33).
- **Failure conditions and returns:** pure functions, no throws. A `for_each` step counts only for its item passes (:35). A workflow step's owner is its first child pass with a stamp (:54-55).
- **Install rule:** `settledHere` (:19-21) returns true when the pass has no `installId` and the run has no `publication`, else when the pass's `installId` equals `install`.
- **State paths:** none.
- **Callers:** `src/scorers/run-judging.ts:174` (`scoredPasses`), `src/scorers/score-plan.ts:206` and `src/scorers/named-subject.ts:83` (`judgeablePasses`).

## kept-setting.ts

Role: resolves a `workflows` member setting (`retention`, `driver`) across config levels, skipping a wrong value with a warning.

Exports: `KeptValue` type (:12), `resolveKeptSetting` (:15).

- **Data read/written:** reads config files only. No writes.
  - Scope file: `~/.teamai/config.yaml` for the user scope (`getTeamaiHomeDir()`), else `<dataHome>/config.yaml` (:22-23).
  - Machine file `<teamaiHome>/config.yaml`, read through `loadMemberSettings` (:22, :27), for non-user scopes.
  - Team file `<repo.localPath>/teamai.yaml` (:28).
- **Config and constants:** `key` is `'retention' | 'driver'` (:18). Levels are checked in the order scope file, machine file, team file (:25-29).
- **Failure conditions and returns:**
  - A value that `take` rejects (`{ ok: false, warning }`) is passed to `warnOnce` and the next level decides (:37-38).
  - Returns `undefined` when no level sets the key (:41).
  - Does not throw for a bad value; the warning is the only signal.
- **State paths:** none.
- **Callers:**
  - `src/default-driver.ts:24` (key `driver`).
  - `src/workflow/retention.ts:59` (key `retention`).

## lease-wire.ts

Role: Zod schema for the lease `next` answers with, which every driver parses with one schema.
Exports: `ConfinedLeaseSchema` (:17), `LeaseIdSchema` (:22), `LeaseWireSchema` (:25), `ConfinedLease` (:19), `LeaseWire` (:71).
- **I/O:** none. **Failures:** the skill driver's `readLease` returns `undefined` when `LeaseWireSchema` fails (`src/workflow/drivers/skill/engine-replies.ts:16-18`). The local driver parses with `LocalLeaseSchema` (`src/workflow/drivers/local/local-driver.ts:275-276`), which also accepts a lease whose `workspace` is unreadable and stages it with `unreadableWorkspace: true`; a lease that fails both gives `run_unreadable` (`local-driver.ts:1442`, `:1453`). **Callers:** `LeaseWireSchema`: `src/workflow/protocol.ts:556`, `src/workflow/drivers/skill/engine-replies.ts:17`, `src/workflow/drivers/local/local-driver.ts:275`; `ConfinedLeaseSchema`: `src/workflow/protocol.ts:548`; `LeaseIdSchema`: `src/workflow/protocol.ts:912, 941`.

## leftovers.ts

Role: finds and deletes the git branches, worktrees and kept refs a settled run leaves behind, according to `workflows.retention`.

Exports: `warnNotDeleted` (:185), `cleanUpSucceededRun` (:248), `restoreRecordedBranches` (:291), `SettledBranches` (:351), `settledBranches` (:355), `SweptRun` (:372), `Sweep` (:383), `sweepLeftovers` (:679).

- **Data read/written:**
  - Git calls in the checkout: `for-each-ref` (:56), `ls-remote --heads origin` (:62), `worktree list --porcelain` (:71), `merge-base --is-ancestor` (:106), `push --delete` on origin (:130), `update-ref -d refs/heads/<branch>` (:171, :637), `update-ref` to restore a branch (:337), and a push that restores recorded commits (:322).
  - Removes an empty directory with `fs.rmdir` (:594).
  - Writes run state with `updateRun` (:277, :726) and reads runs with `readRuns` (:773).
- **Config and constants:** `resolveRetention(config, team)` supplies the retention (:680). `ownRunSweptAt` decides when a run is due (:691).
- **Failure conditions and returns:**
  - `sweepLeftovers` returns `{ retention, swept }` (:783). A run is skipped when it is not yet due (:691) or was already cleaned for retention (:699).
  - Each run's cleanup runs under `withCleanupLock` (:716, :758). A busy lock skips the run.
  - `restoreRecordedBranches` returns the branches it could not restore (`RunLeftovers['failed']`, :291).
  - `warnNotDeleted` logs a warning for each branch that could not be removed (:185).
- **State paths:**
  - Cleared: branches, worktrees and kept refs past retention (`update-ref -d`, :637; `push --delete`, :130).
  - Recorded: `RunLeftovers` written on the run (`by: 'retention'`, `at`, `revision`, `kept`, :724).
- **Callers:** `sweepLeftovers`: `src/doctor.ts:1140`. `cleanUpSucceededRun`: `src/workflow/engine.ts:2831`, `src/workflow/leftovers.ts:693`, `src/workflow/run-controls.ts:86`.

## limits.ts

Role: computes the deadlines of a run, its steps and their leases, and the token budgets they spend against.

Exports: `ownDeadline` (:32), `spentTokens` (:45), `spentUsage` (:81), `countLateTokens` (:105), `startLimits` (:122), `StartLimits` (:130), `budgetSpent` (:143), `itemsSpent` (:148), `runDeadline` (:156), `leaseDeadline` (:164), `expire` (:179), `Allowance` (:206), `spentAllowances` (:235), `allowanceInUse` (:243), `turnLimits` (:261), `spendAllowances` (:310), `idleLimit` (:327), `budgetLeft` (:347).

- **Data read/written:** in-memory. `countLateTokens` appends `releasedTokens` (:107). `startLimits` records `limitsFrom` (:124).
- **Config and constants:** `spentTokens` counts input and output tokens and not cached input (header :42-43). `idleLimit` reads the run's config (:327). Budgets come from the step's `budget` (see `types.ts`).
- **Failure conditions and returns:**
  - `expire` returns a `WorkflowResult` when a deadline passed (:179); `leaseDeadline` and `runDeadline` return ISO strings or `undefined`.
  - `idleLimit` returns `{}` when `workflows.idle_timeout` is unset, `{ ms }` for a duration, and `{ failure }` with code `tool_unconfigured` when the value is no duration (`src/workflow/limits.ts:327-339`).
- **State paths:** `releasedTokens` and `limitsFrom` are written on the run (:107, :124).
- **Callers:** `expire`: `src/workflow/engine.ts:1433` (`reconcileRun`), `src/workflow/part-of-step.ts:130` (inside `judgeStepAttempt`).

## loop.ts

Role: rules for `loop` on steps and workflows: loop ranges, the loop problems pull rejects, and the round decisions the engine applies.
Exports: `StepLoops` (:13), `LoopProblem` (:26), `ancestors` (:33), `stepLoops` (:53), `firstCycle` (:73), `loopProblems` (:115), `loopSettled` (:187), `decideStepLoop` (:218), `exhaustedAtStart` (:240), `decideRound` (:254), `isUnder` (:285), `archiveUnder` (:290), `archiveSteps` (:298), `runPasses` (:323), `passRange` (:335), `firstSettled` (:348), `passesWithin` (:363), `firstPass` (:383), `passesOf` (:409), `previousPass` (:416).

- **I/O:** none. The functions read and change only the in-memory `RunState` they are given; the engine persists it.
- **Failure conditions and returns:**
  - `loopProblems` (:115-184) returns the problems pull rejects, keyed `for_each` (:126), `loop` (:133, :145, :156), `loop.back_to` (:140), `break` (:168), and `needs` (:179). A wait cycle is reported only when there is no other problem and `needs` alone has no cycle (:171-181).
  - `decideStepLoop` (:218-234): when `while` is false the owner ends its loop (:223). When a step of the range failed `runtime_lost` the owner fails with `runtime_lost` (:225). When `while` is set and the owner has run `max_iterations` times it fails with `loop_exhausted` (:226-227). Otherwise each state of the range is archived and repended (:229-232).
  - `exhaustedAtStart` (:240-245) fails a pending owner that has already run `max_iterations` passes, and returns true (:241-244).
  - `decideRound` (:254-282) returns `'ended'` when `while` is false (:264); a `WorkflowFailure` with `runtime_lost` (:267) or `loop_exhausted` (:270) when the round cannot run again; otherwise it archives and repends each state (:273-276) and returns `'again'` (:281).
  - Messages: `exhausted` (:207-209) and the round message (:270) name `max_iterations`.
- **State paths:** `archiveUnder` and `archiveSteps` (:290-300) call `archiveWhere` (:303-314), which moves states into `run.archive` and removes them from `run.steps`, in memory only.
- **Callers:**
  - `runPasses`: `src/workflow/judge-work.ts:30`, `src/workflow/workspace.ts:571`, `src/workflow/limits.ts:220`, `src/session-flow/session-publish.ts:216`, `src/dashboard/workflow-runs.ts:532`, `src/scorers/scoring-evidence.ts:43`.
  - `firstSettled`: `src/workflow/judge-work.ts:55`. `passesWithin`: `src/workflow/judge-work.ts:55` and `src/workflow/limits.ts:220`.
  - `exhaustedAtStart`: `src/workflow/engine.ts:1316`. `decideStepLoop`: `src/workflow/engine.ts:1395`. `decideRound`: `src/workflow/engine.ts:1413`.
  - `loopProblems`: `src/workflow/parse.ts:1165`. `stepLoops`: `src/workflow/parse.ts:573` (the step's loop range) and `src/workflow/reads.ts:118` (`readScope`).
  - `firstPass`: `src/workflow/fan-out.ts:30`. `isUnder`: `src/workflow/protocol.ts:791`. `archiveUnder`: `src/workflow/run-controls.ts:686`.
  - `passesOf`: `src/workflow/scope.ts:325`. `previousPass`: `src/workflow/scope.ts:298`.
  - Not read, found by grep only: `firstSettled` at `src/scorers/scoring-evidence.ts:60` and `src/scorers/scoring-stages.ts:41` (`runPasses`).

## member-tools.ts

Role: returns the AI tools a member names for a scope, most specific first.

Exports: `MemberToolSource` (:7), `MemberTool` (:10), `memberTools` (:21), `CallErrorKind` (:39), `CallError` (:41), `isOverrideInvalid` (:53).

- **Data read/written:** reads config only. `loadMemberSettings()` for the machine config (:25) and `ownMemberSettings(scope)` for the scope's own config (:24). No writes.
- **Config and constants:**
  - Env `TEAMAI_AI_TOOL` (:22), listed first among the member's own tools. This is not the pick order: `stepTool` (see 36) places it after the runtime default.
  - `ai.tool` in the scope config (:24), named as `ai.tool (project)` (:29).
  - `ai.tool` in `~/.teamai/config.yaml`, named as `ai.tool (machine)` (:25, :30).
  - `CallErrorKind` values: `no_tool`, `override_invalid`, `tool_not_accepted`, `home_gone`, `usage_limited`, `call_failed` (:39).
- **Failure conditions and returns:** `memberTools` returns an array (possibly empty) and does not throw. `CallError` (:41-47) carries `kind` and an optional `tool`. `isOverrideInvalid` (:53-55) is the test a caller uses so a fallback does not hide a bad override.
- **State paths:** none.
- **Callers:**
  - `src/workflow-commands.ts:472` (`aiTools` from `memberTools(loaded.config)`).
  - `src/member-settings-report.ts:408` (first tool).
  - `src/workflow-published-runs.ts:125`.

## output.ts

Role: the output schema shorthand a step declares, and the check that a reported output matches it.
Exports: `BundleSchema` (:7), `OutputSchemaSchema` (:13), `outputMismatch` (:22), `expectedOutput` (:116).

- **I/O:** none.
- **Failure conditions and returns:**
  - `outputMismatch` returns an English message when a value does not fit, such as `${path} must be a string` (:25), `${path} must be one of ...` (:36), `${path} must be an array` (:40), `${path}.${key} is missing` (:54), and `${path} must be an object that holds a workflow definition` (:66). It returns `null` on a match (for example :28, :48, :60). Array items are checked as `${path}[${index}]` (:42-46).
  - `json` only needs the value to be present (:64).
  - `expectedOutput` (:116-120) returns `a short summary of what you did, as a JSON string` when no schema is declared (:118), else a JSON Schema text built by `jsonSchemaOf` (:76-110).
  - `jsonSchemaOf` (:95-103): a `workflow` field is the JSON Schema of `BundleSchema`'s keys, with `definition` required and no extra keys.
- **State paths:** none.
- **Callers:**
  - `outputMismatch`: `src/workflow/parse.ts:1639` (declared inputs), `src/workflow/engine.ts:1449` (`inputsMismatch`), `src/workflow/engine.ts:3627` (a reported output), `src/workflow/runtimes/host.ts:38` (reply schema).
  - `expectedOutput`: `src/workflow/drivers/skill/child-brief.ts:72`, `src/workflow/steps/prompt.ts:518`, `src/workflow/runtimes/host.ts:30` (grep only).
  - `BundleSchema`: `src/workflow/admission.ts:72` (`safeParse` of a step's `workflow` output).
  - `OutputSchemaSchema`: `src/workflow/lease-wire.ts:47` (the lease's `output`).

## parse-context.ts

Role: YAML and diagnostic helpers shared by the parser modules.
Exports: `ParseContext` (:50), `WorkflowFiles` (:59), `Child` (:77), `locate` (:12), `scalarOf` (:33), `scalarString` (:40), `scalarText` (:45), `undeclaredOutput` (:84), `unavailableField` (:100), `undeclaredField` (:129), `position` (:160), `unknownKey` (:167), `valueNode` (:175).

- **I/O:** none. The helpers read the YAML node tree and the `LineCounter` they are given.
- **Failure conditions and returns:**
  - `locate` (:12-24) builds a `WorkflowDiagnostic` with a 1-based line and column from the node's range. A node with no range points at 1:1 (:13-14, :21).
  - `unknownKey` (:167-172) returns a diagnostic with `code: 'unknown_key'` and the message `${file} uses \`${key}\`, which this teamai does not know. Update teamai.`
  - `scalarOf` (:33-38) returns `undefined` for a non-scalar node or a value the schema refuses.
  - `undeclaredOutput` (:84-97), `unavailableField` (:100-117) and `undeclaredField` (:129-145) return a message string, or `undefined` when the read is valid.
  - `WorkflowFiles` (:59-74) is what a sync gives: `runnable`, `cycle`, the declared `roles`, and `isRunByName`. The helpers do not call these.
- **State paths:** none.
- **Callers:**
  - `locate`, `isYamlNode`, `valueNode`: `src/benchmark/suite.ts:743` (benchmark suite diagnostics), `src/workflow/cache.ts:713` (alias conflict).
  - Imports: `src/workflow/parse.ts:12-14`, `src/workflow/reads.ts:5-7`, `src/workflow/parse-hitl.ts:3`, `src/workflow/parse-roles.ts:9`, `src/workflow/cache.ts:23`, `src/workflow/admission.ts:14` (`WorkflowFiles` type).

## parse-hitl.ts

Role: normalizes an `approve` or `choose` declaration into one HITL request, with YAML-key diagnostics.
Exports: `parseHitl` (:7).

- **I/O:** none.
- **Failure conditions and returns:** the function pushes diagnostics to the `ParseContext` and does not throw.
  - `approve` as a string must be non-empty (:17), else the shorthand gives `{ kind, message, options: ['yes', 'no'], required: false }` (:18).
  - A declaration that is not a mapping: `${kind} must be a mapping` (plus `or a non-empty message` for approve) (:24).
  - An unknown key is reported through `unknownKey` (:35). Allowed keys: `message` and `required` for approve, `message`, `options` and `default` for choose (:29).
  - `${kind}.message must be a non-empty string` (:41); `${kind}.required must be a boolean` (:45).
  - `choose.options must contain at least two unique non-empty strings without whitespace` (:53-54); `choose.default must be one of choose.options` (:61).
  - Returns `undefined` when there is no message (:63). Otherwise it returns `{ kind, message, options, required }`, with `default` set when one is given (:64-67).
- **Config and constants:** options default to `['yes', 'no']` (:46); `required` is `true` only for a scalar `true` (:43).
- **State paths:** none.
- **Callers:** `src/workflow/parse.ts:585` (`approve`) and `src/workflow/parse.ts:586` (`choose`).

## parse-roles.ts

Role: checks a workflow file's roles (`defaults.role` and step role): where they reach a copy, with problems reported at the step.
Exports: `roleDiagnostics` (:181).

- **I/O:** none. `manifest/roles.yaml` is named only in messages (:73-74, :279). The declared role ids come in as `ctx.files.roles` (:70, :276), and are undefined when the sync could not read them, so no role is checked against them (:70).
- **Failure conditions and returns:** `roleDiagnostics` returns `WorkflowDiagnostic[]` with code `bad_role` or `bad_session`. `report` drops a repeat of the same field and message (:186-190). Cases:
  - a role source no step takes: `unconsumedMessage` (:198, :383), reported at `defaults.role` or the step's `role` (:447);
  - a role id that `manifest/roles.yaml` does not declare, for a copy that the team pulled now takes (`undeclaredRole`, :69-75; checked at :295-297 and :442-454);
  - a role conflict between a step and the copy it continues (`roleConflictMessage`, :131-178, from `conflictAt`, :254-284);
  - a step with a role that neither opens nor continues a copy (:314-316), or continues a clone (:321-327);
  - `bad_session`: a `session.from` step runs with a different role (:345-357).
- **State paths:** none.
- **Callers:** `src/workflow/parse.ts:367`, called only when the earlier checks found no diagnostic (`parse.ts:366`). The `isRunByName`, `runnable` and `roles` fields of `WorkflowFiles` are read at :311, :398 and :276.

## parse.ts

Role: parses a workflow YAML file into a definition or diagnostics, including its folder files and its expression reads. About 2,410 lines. Every range of the file was read across the completion passes; the bullet at the end of this section lists the last ranges read.

Exports (selection): `INVOKE_ALIAS_SINCE` (:39), `STEP_ROLE_SINCE` (:45), `workflowFolderName` (:101), `formatDiagnostic` (:107), `parseWorkflow` (:236), `workflowField` (:1303), `promptFileDiagnostics` (:2288), `resolveFolderFiles` (:2350), `stepField` (:2389).

- **`prompt_file` and `answer_file` path rules:** in a folder workflow each path must be relative and stay inside the folder, with no `..` (`src/workflow/parse.ts:675-677`). In a flat-file workflow each must start with `prompts/`. An output may not use `prompt_file` or `answer_file` (`src/workflow/admission.ts:185-189`). Path checks are in `isFolderFilePath` and `isPromptFilePath` (`src/workflow/parse.ts:2398-2410`).
- **Data read/written:** no file I/O. `parseWorkflow` parses the text it is given with `parseDocument` and `LineCounter` (:248-250). `workflowFolderName` derives the folder name from the file path through `markerFolderOf` (:101-104). `resolveFolderFiles` takes the folder's files as an argument and replaces each `prompt_file` and `answer_file` with the file's text (:2378-2385).
- **Config and constants:**
  - `INVOKE_ALIAS_SINCE = '0.28.0'` (:39) and `STEP_ROLE_SINCE = '0.29.0'` (:45) are version gates.
  - Key sets: `HEADER_KEYS` (:47), `STEP_KEYS` (:49), `CONFINED_STEP_KEYS` (:62), `ANSWER_STEP_KEYS` (:68), `FINALLY_STEP_KEYS` (:71).
  - A header `workspace` must be `new` (:345-349). `name` must match the folder name (:297-298) or the file name (:299-300). `invoke` must be `allow`, `ask` or `deny` (:310-313). `private` must be a boolean (:320-323).
- **Failure conditions and returns:** `parseWorkflow` never throws. It returns `{ ok: false, diagnostics }` for:
  - empty content: `workflow file is empty` (:244-245);
  - YAML errors, with field `(document)` (:252-265);
  - a non-mapping root (:269-271), an unknown header key (:278-280), `schemaVersion` not `v1alpha1` (:286-288), a bad or mismatched name (:295-301), an empty description (:306-308);
  - any diagnostic collected (:369).
  `withheldEnvRequired` (:365) and `roleDiagnostics` (:367) run only when no diagnostic exists yet. Diagnostic codes in the parts read: `bad_alias` (:317-318), `bad_delivery` (:277), `bad_invoke` (:313), `bad_loop` (:91-92, :455; :1168, :1451 by grep only), `bad_template` (:2318, :2323; :880-912 by grep only), `bad_workspace` (:348, :818; :825-840 by grep only), `dotted_name` (:113), `missing_needs` (:528), `undeclared_output` (:2205, grep only). `formatDiagnostic` (:107-109) joins file, line, field and message.
- **State paths:** none.
- **Callers:**
  - `parseWorkflow`: `src/default-workflows.ts:60`, `src/review-branch.ts:1425`, `src/benchmark/arm-workflow.ts:174`, `src/workflow/admission.ts:155` (with `files`) and `src/workflow/admission.ts:124` (grep only), `src/workflow/cache.ts:474`, `:670`, `:1171`, `:1199`.
  - `resolveFolderFiles`: `src/default-workflows.ts:67`, `src/workflow/cache.ts:1263`.
  - `promptFileDiagnostics`: `src/workflow/cache.ts:1183`, `:1352`.
  - `stepField`: `src/workflow/cache.ts:1182`, `:1330`.
  - `workflowField`: `src/workflow/engine.ts:3506`, `:3636`.
  - `INVOKE_ALIAS_SINCE` and `STEP_ROLE_SINCE`: `src/review-branch.ts:1435`, `:1447`.
- **Read in the final pass:** `parse.ts` 821-2282, covering the step body checks (`:821-1159`, including the `bad_workspace`, `bad_template`, `bad_role`, `bad_delivery`, `bad_session` and `bad_loop` diagnostics), `parseInline` and `stepReads` (`:1188-1229`), `sessionProblems` (`:1248`), `fromProblems` and `producerIn` (`:1314-1372`), `declaredType` (`:1373`), `childrenOf` (`:1420`), `parseLoop`, `parseForEach`, `parseModel` and `parseStepModel` (`:1445-1597`), `isAdmittedRole` (`:1598-1609`), `parseDefaultRole` and `parseDefaultInputs` (`:1611-1647`), `parseDefaults` (`:1648`), `parseBatch`, `parseDefaultScorers`, `parseScorers`, `parseSampling` and `parseRequires` (`:1691-1849`), `withheldEnvRequired` and `withheldKeys` (`:1841-1883`), `publishProblem` (`:1885`), `parseStepWorkspace` and `parseSetup` (`:1900-1955`), `parseTimeout`, `parseOnLimit`, `parseBudget` (`:1956-2032`), `parseWrites`, `parseEnv`, `parseEnds`, `parseOutputs` and `outputDiagnostics` (`:2033-2217`), `graphDiagnostics` (`:2218`), and `withReadProblems` (`:2272`). Not read: none of the file's ranges remain unread. Ranges read in earlier passes are listed in `_review/completion-log-35-b.md`.

## part-of-step.ts

Role: records a run started inside a `command` step's attempt as part of that step, so stopping the attempt also finds the run.

Exports: `commandStepPart` (:30), `recordPart` (:40), `partsOf` (:47), `isPartOf` (:61), `StepAttempt` (:66), `judgeStepAttempt` (:116), `stoppedFailure` (:140).

- **Data read/written:**
  - Parts directory: `<attemptDir>/parts/` (`partsDir`, :20-21). `attemptDir` is `store.ts:122`.
  - `recordPart` creates the directory and writes an empty file named by the run id (:41-43).
  - `partsOf` reads the directory names, keeps those that parse as run ids (:47-57).
  - `judgeStepAttempt` reads the outer run with `readRun` (:117) and works on a `structuredClone` of it (:128); `expire` is applied to the copy only (:130).
- **Config and constants:** `isCommandStep` and `markedAttempt` from `attempt-marker.ts` decide whether a process is a command step (:31).
- **Failure conditions and returns:**
  - `commandStepPart` returns `undefined` unless the process is a command step whose attempt directory is in this scope (:31-36).
  - `partsOf` returns `[]` on ENOENT and rethrows other errors (:48-51).
  - `judgeStepAttempt` returns `{ kind: 'ended', failure }` when the run is missing or corrupt, with a `cancelled` failure (:119-125), or when the attempt is no longer leased (:133).
  - `endedFailure` returns code `cancelled` with a message naming the attempt or step (:104-108).
- **State paths:**
  - Created: `<attemptDir>/parts/<runId>` (:43).
  - Read by `partsOf` on a stop; removed with the attempt directory by the owner, not in this file.
- **Callers:**
  - `commandStepPart`: `src/workflow-commands.ts:708`.
  - `recordPart`: `src/workflow/engine.ts:1647`.
  - `partsOf`: `src/workflow/run-controls.ts:357` (`endRunsPartOf`).
  - `judgeStepAttempt`: `src/workflow/engine.ts:2499`, `src/workflow/part-of-step.ts:141` (inside `stoppedFailure`).
  - `stoppedFailure`: `src/workflow/run-controls.ts:388`.
  - `isPartOf`: called by `src/workflow/run-controls.ts:384`, which returns no entries when the part-of step does not match.

## pr-delivery.ts

Role: pull request delivery for a step: reads the branch and host, creates or finds the PR, and returns the outcome without writing to the run.

Exports: `DeliveryJob` (:17), `DeliveryFault` (:38), `DeliveryOutcome` (:60), `CreateGate` (:68), `DELIVERY_TIMEOUT_MS` (:71), `deliverPr` (:89), `reportedPrMismatch` (:195), `findDelivered` (:214), `deliveredCi` (:229), `deliveryFailure` (:322).

- **Data read/written:** git calls in the run's checkout (`ls-remote` and `config --get remote.origin.url`, :246, :275) and a network call to the host through the origin provider (`findOpen` :201, :221; `pullRequests.checks` :238). No run file is written here; the header (:1-10) says the outcome is returned for the caller to apply.
- **Config and constants:**
  - `DELIVERY_TIMEOUT_MS = 30_000` (:71) for every host call and the git timeout (:74, :142, :171, :201, :221).
  - `ORIGIN_GIT` sets `credential.interactive=false` (:275).
- **Failure conditions and returns:**
  - `deliverPr` returns `'busy'` when the create gate is busy (:157), else `{ ok: true, pr }` or `{ ok: false, fault }`.
  - `deliveryFailure` maps each fault kind to a failure code: `delivery_failed` for most (:330-399), and `protected_path` (:340) for a protected path.
  - `deliveredCi` returns `{ kind: 'read' }` with the check status (:238), or a fault for an unreadable commit (:288, :301).
- **State paths:** none written.
- **Callers:** `deliverPr`: `src/workflow/engine.ts:2330`.

## pr-url.ts

Role: Zod schema for a pull request URL that is safe to store: https, no credentials, no query or fragment, at most 512 characters.

Exports: `PrUrlSchema` (:9), `PrUrl` type (:21), `sanitizePrUrl` (:45).

- **Data read/written:** none.
- **Config and constants:** `MAX_LENGTH = 512` (:3). `sanitize` (:23-41) reads the URL with `new URL`, requires `https:`, rejects username or password, and clears `search` and `hash` (:31-38).
- **Failure conditions and returns:**
  - a value over 512 characters: reason `exceeds 512 characters` (:24).
  - a string that `new URL` rejects: `is not a valid URL` (:29).
  - a non-https protocol: `must use HTTPS` (:31).
  - credentials in the URL: `contains credentials` (:33).
  - `PrUrlSchema` adds a Zod issue and returns `z.NEVER` (:12-14). `sanitizePrUrl` does not throw and returns `{ reason }` for a non-string (:48).
  - The header comment says a sanitized value parses to itself (:6-7).
- **State paths:** none.
- **Callers:**
  - `sanitizePrUrl`: `src/workflow/pr-delivery.ts:267`, `src/workflow/engine.ts:3565`.
  - `PrUrlSchema`: `src/workflow/step-state.ts:141`, `src/outcomes.ts:14`, `src/session-outcomes.ts:226`.

## protocol.ts

Role: the workflow protocol in process: the calls behind `workflow start`, `next`, `report`, `respond`, `retry` and `cancel`, for every driver. About 1,160 lines. The whole file was read; this section lists the refusals, the state each call touches, and the callers.

Exports (selection): `StartedRunSchema` (:44), `RespondVia` (:52), `WorkflowClient` (:74), `ResumeClaim` (:170), `InvokeCaller` (:212), `InvokeAct` (:224), `invokeRefusal` (:277), `resumeRefusal` (:332), `continuedAttempt` (:356), `workflowNotFound` (:391), `Judging` (:404), `SessionHostPlaceRequest` (:458), `preparedPlace` (:597), `inProcessClient` (:653), `managedReport` (:996), `commandEnd` (:1120), `isRefusal` (:1139).

- **Data read/written:** runs are read with `readRun` (:357, :486, :560, :714, :781, :824, :905) and changed under `withRunLock` (:743, :1040). `describe` reads the cached workflow and its tree (:656-661) and the checkout's HEAD (:662). `commandOutputs` parses a command's stdout as JSON and keeps it only when it parses (:1144-1156). `settleManaged` removes the staged pass evidence of a pass that did not succeed (`fs.rm`, :1083, :1088).
- **Config and constants:** `INPUT_REJECTED_EXIT = 65` (:1099), the status of input that is wrong. `commandEnd` maps status 0 to `success`, 65 to `input_rejected` and any other non-zero status to `command_failed` (:1120-1131). `commandExitMessage` gives `command exited with status N` (:1102-1104).
- **Failure conditions and returns:**
  - `invokeRefusal` (:277-323) returns `invoke_denied` for `invoke: deny` (:293), `unattended_denied` (:298, :303), `confirm_needed` (:299, :307, :308), or nothing when the caller may start or continue (:281-282, :291). An attempt caller gets `nestedWorkflowError` (:284).
  - `resumeRefusal` (:332-348) returns the carried-run error (:341), a takeover refusal (:343-345), or the result of `invokeRefusal` (:347).
  - `workflowNotFound` (:391-393) returns `workflow_not_found`. `describe` (:655-675) returns `{ error }` for it (:658) and for a tree that fails to load (:661).
  - `leasedPlace` (:555-575) returns `workspace_base` for an unreadable lease (:558) and for a run without a checkout (:567, :891-893), `run_unreadable` (:562) and `wrong_attempt` (:565).
  - `prepareAttempt` (:901-927) returns `run_unreadable` (:907) and `wrong_attempt` when the run no longer leases the attempt to the driver (:920, :923).
  - `prepareLeased` (:936-979) returns `run_unreadable` for an unreadable lease (:943), `adopt_mismatch` (:961), and `busy` (:963). A failed prepare reports the attempt `failed` through `reportAttempt` and returns its error (:947, :966, :972).
  - `giveUp` (:780-811) returns `run_unreadable` (:783) and `not_cancellable` (:794). It cancels with `confined_unoffered` or `cancelled` (:646-650).
  - `next` (:729-752) returns `invalid_json` for a payload that does not parse (:732). `report` (:753-762) returns `invalid_report` (:756). `settleManaged` returns `invalid_report` for a report that already carries `changes` or `read` (:1058).
  - `respond` (:763-777) returns `nested_workflow` (:770) and `invalid_json` (:773).
  - `resume` (:812-860) returns `not-here` (:813), `not-owner` (:819-820), `failed` with `run_unreadable` (:826), or `ready` (:859).
  - `isRefusal` (:1139-1141) tells a refusal string from a parsed payload.
- **State paths:**
  - `resume` releases the leases this machine's local driver held and stops the attempts it left running (:829-849; `stopLeftInProcess` at :836 and :848), then reconciles taken copies (:851).
  - `preparedPlace` abandons the place when the check preparation fails (:606-611).
  - `settleManaged` releases the place on `cleanup` (:1090) and finishes, keeps or releases it through `finishPlace`, `keepPlace` and `releaseUnlaunchedPlace` (:1063, :1077).
  - `otherLeases` reads the run's stopped attempts (:619-628).
- **Callers:**
  - `inProcessClient`: `src/score-drain.ts:286`, `src/hook-handlers.ts:449`, `src/workflow-commands.ts:202`.
  - `workflowNotFound`: `src/workflow-commands.ts:590`, `:898`.
  - `invokeRefusal`: `src/workflow-commands.ts:639`, `src/workflow-published-runs.ts:190`.
  - `resumeRefusal`: `src/workflow-commands.ts:1204`, `:1546`, `:1583`, `src/workflow/drivers/skill/tick.ts:434`, `:624`.
  - `invokeDeniedMessage`: `src/workflow/drivers/skill/skill-driver.ts:534`. `unattendedReason`: `src/workflow/drivers/skill/preflight.ts:89`.
  - `preparedPlace`: `src/workflow/drivers/local/local-driver.ts:333`. `unreadablePlace`: `src/workflow/drivers/local/local-driver.ts:298`.
  - `managedReport`: `src/workflow/drivers/local/local-driver.ts:1252-1253`.
  - `commandEnd`: `src/workflow/drivers/local/local-driver.ts:426`, `:457`, `src/workflow/drivers/skill/skill-runner.ts:507`.
  - `commandOutputs`: `src/workflow/drivers/local/local-driver.ts:449`, `src/workflow/fleet/member.ts:953`, `src/workflow/conformance-interpreter.ts:683`.
  - `continuedAttempt`: `src/workflow/drivers/skill/skill-runner.ts:213`.
  - `isRefusal`: `src/workflow-commands.ts:1184`.
  - `INPUT_REJECTED_EXIT`: `src/index.ts:1980-1981`.

## reads.ts

Role: parse-time diagnostics for what each `if` and template reads, checked against the declared inputs, the steps it needs and the declared output fields (`readDiagnostics`, with its doc comment at lines 129 to 132).
Exports: `conditionDiagnostics` (:19), `expressionSite` (:40), `readScope` (:107), `readDiagnostics` (:133), `splitReads` (:256), `endDiagnostics` (:300).

- **I/O:** none.
- **Failure conditions and returns:**
  - `conditionDiagnostics` (:19-37) returns the `false_if` diagnostic for an `if` with no path that is always false (:26-29), so the step never runs. Other `if`s are queued as sites (:33).
  - `readDiagnostics` (:133-233) returns messages for: a read of an input the workflow does not declare (:155-156); `item` outside a `for_each` (:164-170); a step the site does not need (:173-184); a field the step does not expose (:187-192); an output field not declared (:194-199, code `undeclared_output`); a type mismatch (:209-211); a `choice` outside the step's options (:213-219); an `end` no child declares (:221-229, code `undeclared_end`).
  - `endDiagnostics` (:300-335) returns messages, without a code, for a step that needs an end-only step (:311-315), an `end` the step names that `ends` does not declare (:317-323), and an `ends` entry no step ends with (:325-332).
- **Config and constants:** `readScope` (:107-127) takes the ancestors from `needs` (:117), the previous-pass steps from `stepLoops(steps).previous` (:118), and the `for_each` and `deliver: pr` step sets (:120-121). A site may read its ancestors, the steps it reads in their previous pass, and its own step once it has run (`afterRun`, :145-147).
- **State paths:** none.
- **Callers:**
  - `conditionDiagnostics`: `src/workflow/parse.ts:1155` (grep only).
  - `splitReads`, `readDiagnostics`, `readScope`: `src/workflow/parse.ts:1161-1163`, `src/workflow/parse.ts:2334-2337` (in `promptFileDiagnostics`).
  - `endDiagnostics`: `src/workflow/parse.ts:1172`.
  - `expressionSite`: `src/workflow/parse.ts:453` (loop `while`), `:2325` (prompt file).

## records.ts

Role: builds and publishes privacy-preserving run records on teamai-reports, one per run at start and at end, from an allowlist of fields.

Exports: `WorkflowRunRecord` (:49), `CurrentWorkflowRunRecord` (:131), `RECORDS_DIR` (:139), `recordPath` (:142), `BENCHMARK_RECORDS_DIR` (:147), `benchmarkRecordPath` (:150), `buildStartRecord` (:163), `buildEndRecord` (:218), `RunRecordFieldsSchema` (:299), `pullRequestBranches` (:307), `mergeRecord` (:321), `RecordState` (:341), `queueRunRecord` (:355), `publishRunRecords` (:386), `runRecordState` (:395), `runRecordStates` (:400), `queueBenchmarkRecord` (:438), `pendingBenchmarkRuns` (:450), `enqueueRecord` (:479), `removeQueuedEndRecord` (:489), `pendingRecords` (:494), `publishPendingRecords` (:560).

- **Data read/written:**
  - Records directory in the reports checkout: `workflows/runs/<run>.json` (`RECORDS_DIR` :139, `recordPath` :142-143) and `benchmarks/runs/<run>.json` (:147-151).
  - Local pending queue: `<dataHome>/workflows/pending/<run>.<phase>.json` (`pendingPath`, :419-420), and `pending/benchmarks/<run>.json` (`pendingBenchmarksDir`, :424-425; written with `fs.rename` from a `.tmp` file, :442-444).
  - Reads report files with `readRegularFile` (:477-479) and lists the reports tree with `git ls-tree` (:491).
- **Config and constants:** `RECORDS_DIR` and the schema `RunRecordFieldsSchema` (:299) bound which fields are kept. Recording is off with usage reporting off (`isRecordingEnabled`, used at :403; the message at :349-351).
- **Failure conditions and returns:**
  - `queueRunRecord` returns `false` and logs a warning when the record cannot be queued (:370-374). It never fails the run.
  - `publishRunRecords` returns `'pending'` when publication fails (:386-390 and the header :381-384).
  - `pendingBenchmarks` leaves a file it cannot read for its next write (:454-455 comment).
- **State paths:** queue files under `workflows/pending/`; records under the reports checkout. Queued files are removed on a successful publish: `publishPendingRecords` calls `dequeue` for each queued record when the publish outcome is `published` or `already-present` (`src/workflow/records.ts:673-676`), and `dequeue` removes the file only while its phase and end time still match (`src/workflow/records.ts:521-539`).
- **Callers:** `queueRunRecord`: `src/workflow/engine.ts:715`, `:1651`, `:2354`. `publishRunRecords`: `src/workflow/engine.ts:1651`, `:2364`, `:2823`. `runRecordStates`: `src/workflow/records.ts:396` (`runRecordState`, one run), `src/dashboard/workflow-runs.ts:366` (the run list) and `:504` (one run's detail). It returns an empty map when recording is off or no run has `endRecordQueued` (`records.ts:403`); otherwise it reads the pending queue once and maps each queued run to `pending` or `published` (`records.ts:404-406`).

## requirements.ts

Role: the `requires:` block on steps and in `defaults`, and the negotiation that matches a step's needs to a driver's offer.
Exports: `RequirementsSchema` (:24), `LIMIT_FAILURES` (:222), `UnenforcedSchema` (:239), `SetupSchema` (:109), `mergeRequirements` (:307), `lackedLabels` (:338), `negotiate` (:509), `envScopeOf` (:494), `requiredEnvKeys` (:664), `heldFor` (:685).

- **I/O:** none. The file reads no file and runs no process. Its only input is the offer, the driver's `can`, the member's `allow`, and the `EnvFacts` the caller resolved first.
- **Config and constants:**
  - `RequirementsSchema` keys: `network`, `isolation`, `env`, `labels`, `strict`, `host` (:24-31).
  - `ENFORCEMENT` (:118-160) classifies each requirement as strict or best-effort. `network` and `isolation` are best-effort by default (`src/workflow/requirements.ts:122-123`); a policy refusal (`:524`) or a strict floor makes them strict, and otherwise a driver that cannot enforce them records the gap as unenforced.
  - `SANDBOX_WITHHELD_ENV` (:95-97) is the list a strict sandbox strips from every process of a step.
  - `DRIVER_ENV_REACH` (:192) is `[false, 'commands', true, 'member']`.
  - `AllowSchema` (:211-214) is the member's `workflows.allow` ceiling.
- **Failure conditions and returns:**
  - `negotiate` (:509-591) returns `grant` with `terms` (:590), `hold` with a `missing` list (:555), or `fail` with a `WorkflowFailure`.
  - `fail` cases: `env_conflict` when an `env` key shadows a team secret or a run `requires.env` (:515-517); `env_unavailable` and `missing_env` from `envUnavailable` (:628-642), with the English advice from `envAdvice` (:598-615).
  - `hold` cases (:524-551): `policy.network` (:524) and `policy.env` (:526), which `workflows.allow` refuses; then driver gaps such as `tools`, `unattended`, `isolation`, `prepare`, `role`, `hitl`, `exec`, `workflow`, `host`, `prompt`, `commands`, `setup`, `env`, `tokens` and `labels` (:531-551).
  - `heldFor` (:685-693) builds the `wait.held` entry, with a reason that names the policy refusal (:688-689) or the missing capability (:690).
  - `reportedUnenforced` (:268-290) returns a message when a driver names `max_turns` or `budget` that the step did not set (:274, :278).
- **State paths:** none.
- **Callers:**
  - `negotiate`: `src/workflow/describe.ts:215`, `:336`, `src/workflow/engine.ts:1731`.
  - `requiredEnvKeys`: `src/workflow/describe.ts:163`, `src/workflow/engine.ts:2427`.
  - `heldFor`: `src/workflow/engine.ts:465`, `:2701`.
  - `mergeRequirements`: `src/workflow/parse.ts:1851`, `src/workflow/scope.ts:12` (import), `src/workflow/whole-workflow.ts:11` (import).
  - `envScopeOf`: `src/workflow/fleet/member.ts:173`, `:1321`.
  - `lackedLabels`: `src/workflow-published-runs.ts:306`.

## reserved-drivers.ts

Role: the driver names teamai keeps for its own use, written in one place.

Exports: `RESERVED_DRIVERS` (:7), `ReservedDriverName` (:9), `HostDriverName` (:12), `isReservedDriver` (:17).

- **Data read/written:** none. The module imports nothing (header :4-5), so any reader can import it.
- **Config and constants:** `RESERVED_DRIVERS = { local, skill, none, fleet, host }` (:7). `RESERVED` is a set of its values (:14).
- **Failure conditions and returns:** `isReservedDriver` returns a boolean, exact match (:17-19). No throws.
- **State paths:** none.
- **Callers:** `src/workflow/runtimes/definitions.ts:34` (`isReservedDriver(name)`). Other callers of `RESERVED_DRIVERS` are in `driver-name.ts` (:16, :25).

## retention.ts

Role: `workflows.retention`: how long a settled run's leftovers stay, and the value resolved across config levels.

Exports: `DEFAULT_RETENTION` (:13), `Retention` (:16), `parseRetention` (:19), `ResolvedRetention` (:31), `retentionEnds` (:34), `runRetainedUntil` (:42), `ownRunSweptAt` (:50), `resolveRetention` (:58).

- **Data read/written:** none directly. Levels are read through `resolveKeptSetting` (`kept-setting.ts`).
- **Config and constants:**
  - `DEFAULT_RETENTION = '14d'` (:13).
  - A value is `never` or a duration parsed by `durationMs` from `../utils/duration.js` (:24-27).
  - Levels, in order: this scope's config, `~/.teamai/config.yaml`, the team's `teamai.yaml`, then the default (header :4-5; `resolveKeptSetting` :22-29).
- **Failure conditions and returns:**
  - `parseRetention` returns `undefined` for a non-string or a value that is neither `never` nor a duration (:22, :27).
  - A wrong level value gives a warning `Ignoring workflows.retention in <file>: ...` and the next level decides (:62).
  - `resolveRetention` throws only if `DEFAULT_RETENTION` fails to parse (:69), which the code treats as impossible.
  - `ownRunSweptAt` returns `undefined` for `never` (:50-54).
- **State paths:** none. The time values are arithmetic on `retainedUntil` and `updatedAt`.
- **Callers:**
  - `resolveRetention`: `src/member-settings-report.ts:317`, `src/dashboard/workflow-runs.ts:488`.
  - `ownRunSweptAt`: `src/dashboard/workflow-runs.ts` (imported at :32; called at `src/dashboard/workflow-runs.ts:490`).

## run-controls.ts

Role: answers a HITL question, cancels a run, retries a step and ends runs that are part of an attempt, for callers that supply provenance. About 970 lines.

Exports: `CallerProvenance` (:100), `callerProvenance` (:105), `Via` (:110), `respondProvenance` (:178), `ResponseInput` (:181), `respondToHitl` (:217), `cancelRun` (:289), `endRunsPartOf` (:356), `restartCommand` (:694), `retriedRunsAgain` (:846), `retryStep` (:851).

- **Data read/written:** run files through `withRun` (:49) and `withCleanupLock` (:72). Attempt stops through `stopLeftAttempt`, `stopLeftInProcess`, `stopCancelledAttempts` (:30) and `runnerAlive` (:23).
- **Config and constants:** `callerProvenance` reads `stdin.isTTY` and the agent evidence (:105-106).
- **Failure conditions and returns:**
  - `cancelRun` returns `not_cancellable` when a step cannot be cancelled (:328).
  - `retryStep` returns `not_retryable` for a step that already reached a terminal state (:633), and a refusal for an isolated run (:715) or a finally run (:718).
  - `endRunsPartOf` logs a warning and ends nothing when the part list cannot be read (:360).
- **State paths:** cancelled attempts are recorded on the run (`cancelledAttempts`, :313, :344). A retry stops attempts before it changes the run (`retryDiscards`, :423).
- **Callers:** `withRun`: `src/workflow/run-controls.ts:49` (engine's `withRun` imported). `finishRun`: `src/workflow/run-controls.ts:54`. `cleanUpSucceededRun`: `src/workflow/run-controls.ts:86`. `stoppedFailure`, `partsOf`: `src/workflow/run-controls.ts:388`, `:357`.

## run-location.ts

Role: finds a run's config and an attempt's run across this machine's project partitions.

Exports: `projectPartitions` (:19), `partitionConfig` (:45), `existingCheckout` (:56), `findRunConfig` (:63), `findAttemptRun` (:112).

- **Data read/written:**
  - Lists `projectsRootDir(memberHome())` (:20-21). For each directory, reads `config.yaml` with `readRegularFile` (:30), parses it with `LocalConfigSchema` (:35), and keeps only `scope: 'project'` entries, with `dataHome` set to that directory (:37).
  - `partitionConfig` reads a partition's config through `readConfigFrom(..., { dryRun: true, selfHeal: false })` (:48).
  - `findRunConfig` reads each candidate's run through `readRun` (:71, :87) and anchors project configs to the run's checkout (:92-93).
  - `existingCheckout` stats the run's checkout (:59).
- **Config and constants:** `ATTEMPT_ENV` (:5) names the marker that `findAttemptRun` reads through `markedAttempt` (:113).
- **Failure conditions and returns:**
  - `projectPartitions` skips an unreadable or invalid config silently (:38) and a missing root (:23).
  - `findRunConfig` returns `{ error }` with `invalid_run` for a malformed id (:64), `ambiguous_run` when more than one scope has the run (:101), `run_not_found` when none does (:103), and `run_unreadable` for a corrupt run (:105).
  - `findAttemptRun` returns `invalid_arguments` when the marker is unset (:116), propagates `findRunConfig`'s error (:122), and returns `wrong_attempt` when the attempt is not a leased step (:125).
- **State paths:** none created or cleared.
- **Callers:**
  - `projectPartitions`: `src/workflow-offers.ts:80`.
  - `findRunConfig`: `src/workflow-commands.ts:396`, `src/session-flow/finished-sessions.ts:144`, `src/scorers/score-labels.ts` (import at :12).
  - `findAttemptRun`: `src/contribute.ts:232`, `src/benchmark/start.ts:131`.
  - `partitionConfig`: called only from this file (`run-location.ts:74`). `existingCheckout`: `run-location.ts:74, 90`, `src/workflow/run-controls.ts:795`, and `src/workflow/runtimes/cancelled.ts:89, 494`. `run-controls.ts:795` and `cancelled.ts:89` fall back to `process.cwd()`.

## scope.ts

Role: the workflows inside a run and the step instances directly in each: the `Scope` type, top and child scopes, and step definitions.
Exports: `Scope` (:15), `GrantedAllowance` (:51), `topScope` (:69), `finallyScope` (:85), `childScope` (:117), `stepDefinitions` (:145), `privateSteps` (:172), `workflowBatch` (:192), `openPrivateStep` (:211), `statesIn` (:238), `insertChildren` (:259), `localId` (:273), `contextOf` (:286), `locateStep` (:331), `leaseContext` (:355).

- **I/O:** none. The file reads the `RunState` it is given and builds scopes from it.
- **Scope fields:**
  - `budget` is the smallest budget that applies, and `budgeted` is true when this or an outer scope has one (`budgetOf`, :107-111).
  - `requires` merges the enclosing scope's requirements, the step's own and the file's `defaults.requires` (:124, :135).
  - `folder` is the sourceHash of the folder that defines the steps, taken from `run.folders` for a named workflow (:137).
- **Failure conditions and returns:**
  - `childScope` (:117-139) returns `undefined` for a workflow file the run did not keep, and for a step that runs no workflow (:132-138).
  - `locateStep` (:331-352) returns `undefined` when a path segment has no step (:338), when a child scope cannot be built (:347), or when the path is empty (:351).
  - `leaseContext` (:355-360) returns `undefined` when the path has no located step or no state (:359).
  - `openPrivateStep` (:211-215) returns the id of the first private step that has not settled, else `undefined`.
  - `workflowBatch` (:192-208) returns the `defaults.scorers.batch` in effect at a step, or `undefined` when none is set.
- **State paths:** none written. `insertChildren` (:259-270) replaces `run.steps` with the new array in memory and moves the scope index with it.
- **Callers:**
  - `stepDefinitions`: `src/benchmark/result.ts:278`, `src/benchmark/run-plan.ts:43`, `src/workflow/protocol.ts:784`.
  - `locateStep`: `src/workflow/protocol.ts:360`, `:374`, `:384`, `src/dashboard/workflow-runs.ts:465`.
  - `privateSteps`: `src/session-flow/session-publish.ts:214`, `src/workflow/snapshot.ts:367`, `:376`, `src/scorers/score-labels.ts:300`.
  - `workflowBatch`: `src/scorers/score-plan.ts:242`.
  - `openPrivateStep`: `src/workflow/handoff.ts:145`, `:159`. The publish refusal for an open private step is `privateUnpublishable` (`src/workflow/handoff.ts:140`, checked at `:306`).
  - `leaseContext`: `src/workflow/fleet/owner.ts:637`, `:723`.
  - `topScope`: `src/workflow/engine.ts:1433`, `src/workflow/limits.ts:160`, `:349`.
  - `finallyScope`: `src/workflow/engine.ts:776`, `:1433`, `src/workflow/limits.ts:349`.
  - `childScope`: `src/workflow/engine.ts:1079`, `:1773`, `:3333`, `src/workflow/limits.ts:364`.
  - `insertChildren`: `src/workflow/engine.ts:1030`.
  - `statesIn`: `src/workflow/run-controls.ts:570`, `src/workflow/workspace.ts:664` (grep only).
  - `contextOf`: `src/workflow/engine.ts:282`, `:332`.

## session-apps.ts

Role: the coding-agent apps (Paseo, T3 Code) whose sessions can start a workflow on the app's own driver, and how to detect one from env.

Exports: `SESSION_APPS` (:6), `SessionApp` (:12), `sessionAppOf` (:15).

- **Data read/written:** reads `process.env` values passed in (`sessionAppOf(env)`, :15-16). No writes.
- **Config and constants:**
  - `PASEO_AGENT_ID` maps to driver `paseo` (:8).
  - `T3CODE_THREAD_ID` maps to driver `t3` (:9).
  - Order matters: Paseo first, because a Paseo daemon started from a T3 terminal inherits the T3 variable (:7).
- **Failure conditions and returns:** returns `undefined` when neither variable is non-empty (:16). No throws.
- **State paths:** none.
- **Callers:** `src/workflow-commands.ts:468` (`sessionAppOf(process.env)`).

## shell-command.ts

Role: runs a command step's shell command in its own process group, with timeout and signal handling, and reports how it exited.

Exports: `CommandExit` (:7), `STOPPED_EXIT_CODE` (:19), `shellArgv` (:22), `runShellCommand` (:33), `GroupedCommandExit` (:90), `GroupedCommand` (:98), `startGroupedCommand` (:115).

- **Data read/written:** no files. Spawns a child with `spawn` (:45, :117) through `commandShell(env)`.
- **Config and constants:**
  - `OUTPUT_KEPT = 800` characters of output (:16, :50, :54).
  - `STOPPED_EXIT_CODE = 130` (:19).
  - The shell is `cmd.exe /d /s /c` on Windows and `/bin/sh -c` elsewhere (:23).
  - A process group is used on non-Windows (`detached`, :44). Stop sends SIGTERM and then SIGKILL after five seconds (header :28; the stop comes from `stopProcess`, `@teamai/shared/process-group`).
  - The timer is skipped above `MAX_TIMER_MS` (:71-74).
- **Failure conditions and returns:**
  - `runShellCommand` returns `{ kind: 'timeout' }` without spawning when `expiresAt` already passed (:43).
  - A spawn error resolves `{ kind: 'spawn_failed', message }` (:59). A signal exit gives `{ kind: 'signal' }` (:60).
  - `startGroupedCommand` resolves exit code 127 on a spawn error, with the message appended to stderr (:127).
  - Neither function throws.
- **State paths:** none on disk. The process group is recorded with `recordGroup` (:119) for `stopRecordedGroup`.
- **Callers:** `runShellCommand`: `src/scorers/check-run.ts:53`. `startGroupedCommand`: `src/workflow/drivers/local/local-driver.ts:1542`, `src/workflow/drivers/skill/skill-runner.ts:62`, `src/workflow/fleet/member.ts:807`. `STOPPED_EXIT_CODE`: `src/workflow/steps/runtime-steps.ts:130`.

## snapshot.ts

Role: the run state one install hands to another on teamai-reports: its schema, parser, projection and definition hash.
Exports: `HandoffOwner` (:28), `RunDefinitionSchema` (:94), `runDefinition` (:99), `Handoff` (:118), `RunSnapshot` (:141), `SnapshotError` (:143), `SNAPSHOTS_DIR` (:151), `snapshotPath` (:153), `snapshotText` (:158), `definitionHash` (:163), `parseSnapshot` (:178), `projectRun` (:404), `firstUnfit` (:457).
- **Data read/written:** the path `workflows/runs/<run>/state.json` (`snapshotPath`, :153-154). No disk I/O inside the module; the handoff writes it.
- **Failure conditions:** `SnapshotError` variants `snapshot_unsupported` (:144, :214), `secret_detected` (:145), `local_path_detected` (:146). **Callers:** `snapshotPath` and `snapshotText` in `src/workflow/handoff.ts:491-493`.

## step-model.ts

Role: resolves which model a prompt step runs on: its own `model`, the tool's deployed agent model, `defaults.model`, or the tool default.

Exports: `StepModelSchema` (:26), `StepModel` (:28), `StepModelChoice` (:34), `StepModelRequest` (:40), `ModelOrigin` (:60), `stepModelUnavailableText` (:74), `chooseStepModel` (:94), `loadDeployedAgent` (:143).

- **Data read/written:** reads the deployed agent file `path.join(agents, <name><ext>)` in `loadDeployedAgent` (:157). No writes.
- **Config and constants:** `StepModelSchema` requires a non-empty `name` and optional `effort` (:26). `ModelOrigin` is `step` or `defaults` (:60).
- **Failure conditions and returns:**
  - `stepModelUnavailableText` builds the message (:74).
  - `chooseStepModel` returns `{ ok: false, failure }` with code `model_unavailable` (:81), otherwise a chosen model (:94).
- **State paths:** none.
- **Callers:** `chooseStepModel`: `src/workflow/drivers/skill/child-model.ts` (import at :4; call at :52). `loadDeployedAgent`: `src/workflow/drivers/skill/child-model.ts:31`.

## step-path.ts

Role: parses a step instance path such as `a.b[2].c` into its segments.

Exports: `StepPathSegment` (:2), `INDEX` (:8), `parseStepPath` (:15).

- **Data read/written:** none.
- **Config and constants:** `INDEX = '0|[1-9][0-9]*'` (:8), an index with no leading zero. `ITEM` (:9) matches `<id>[<n>]`.
- **Failure conditions and returns:** a segment that does not match `ITEM` is read whole as an id (:12-14, :19). No throws. A malformed index is not rejected here.
- **State paths:** none.
- **Callers:** `src/workflow/engine.ts:1154` (`parseStepPath(path)`), `src/scorers/named-subject.ts:68`, `src/scorers/score-attempt.ts:93`.

## step-state.ts

Role: schemas for a step's state inside a run file, and the transitions that lease, start, succeed, fail, cancel or settle a step.
Exports (selection): `TokenUsageSchema` (:14), `StoppedAttemptSchema` (:37), `FailureSchema` (:41), `StepPassSchema` (:175), `StepStateSchema` (:288), `StepCheckpointSchema` (:295), `visibleOutcome` (:329), `waitForAnswer` (:349), `answerHitl` (:354), `resetPending` (:359), `skip` (:368), `release` (:373), `takeOver` (:384), `timeOut` (:510).
- **I/O:** none. **Failures:** `timeOut` takes a `WorkflowFailure` with code `timeout` (:510). The message is `Step "<id>" passed its timeout at <time>` (`src/workflow/limits.ts:194`). **Callers:** `timeOut`: `src/workflow/limits.ts:199`, for a running or leased step, with the failure the limit check built. `visibleOutcome`: `src/workflow/records.ts:264` and `src/workflow/scope.ts:305`. `answerHitl`: `src/workflow/run-controls.ts:265`. `resetPending`: `src/workflow/run-controls.ts:661, 927`. `takeOver`: `src/workflow/handoff.ts:1420`. `endLoop` and `exhaust`: `src/workflow/loop.ts:223-242`; `repend`: `src/workflow/loop.ts:231, 275`. `agentSucceeded`: `src/workflow/judge-work.ts:33`. `src/workflow/engine.ts` imports these names at `:38-40` and calls them at: `answerHitl` (`engine.ts:386`, `:389`, `:449`); `fail` (`:623`, `:1058`, `:1072`, `:3713`); `succeed` (`:1075`, `:1338`, `:1345`, `:3715`); `startDelivery` (`:1066`, `:3714`); `start` (`:1017`, `:1116`); `lease` (`:2730`); `release` (`:2774`, `:3711`); `skip` (`:957`, `:1229`, `:1297`, `:1332`); `stopAttempt` (`:2762`, `:2773`, `:2783`); `stopWhere` (`:1191`, `:1201`, `:1288`, `:1382`, `:1980`, `:2502`); `stopped` (`:933`, `:1228`, `:1404`); `settled` (`:924`, `:3273`, `:3341`); `inProgress` (`:1422`); `waitForAnswer` (`:1326`). `ReadSchema` and `ConfinedRunReportSchema` parse the records at `:3081` and `:3116`. Of the 36 non-test files that import this module, only `engine.ts` was read for its call lines; the other 35 were not.

## store.ts

Role: the run store on disk: run ids, the paths of run, attempt and lock files, and reading and updating run state under a lock.

Exports (selection, with lines): `RunIdSchema` (:31), `AttemptIdSchema` (:36), `generateRunId` (:41), `runsDir` (:49), `runFilePath` (:58), `runLockPath` (:62), `withCleanupLock` (:74), `deliveryLockPath` (:87), `runsRemovalLockIn` (:96), `driverLockPath` (:102), `runScratchDir` (:107), `attemptDir` (:122), `skillStatePath` (:127), `placeRecordPath` (:132), `attemptStdoutPath` (:148), `keepAttemptStdout` (:161), `attemptResultPath` (:186), `attemptOutcomesPath` (:194), `appendAttemptOutcome` (:203), `readAttemptOutcomes` (:213), `isRunHere` (:283), `runsDrivenIn` (:301), `takeRunLock` (:348), `withRunLock` (:398), `withRunnerLock` (:423), `readRun` (:504), `readRuns` (:522), `updateRun` (:558).

- **Data read/written** (all under `<dataHome>/workflows/runs/`, the directory `runsDirIn` builds at :54-55):
  - Run file `<run>.json` (`runFilePath`, :58-59), read by `readRun` (:504-520) and written by `updateRun` (:581).
  - Run lock `<run>.lock` (:62-63); cleanup lock `<run>.cleanup.lock` (:75); delivery lock `<run>.delivery.lock` (:88).
  - Driver lock `<run>/driver.lock` (:103).
  - Scratch `<run>/scratch/` (`$TEAMAI_RUN_DIR`, :107-108).
  - Attempts `<run>/attempts/<attempt>/`, with `place.json` (:133), `out/` (:141), `stdout.log` (:149), `runner.lock` (:416), and `result.json` under `out/` (:179, :187).
  - Skill state `<run>/skill.json` (:128).
  - Outcomes `<run>/outcomes/<attempt>.jsonl` (:195), appended by `appendAttemptOutcome` (:207).
  - Removal lock `<dataHome>/.places-lock` (:97).
  - Install id `<dataHome>/workflows/owner.json` (`installOwner`, :591-597), created once.
  - `readRuns` lists the runs folder and keeps the runs whose file reads (:522-528). `isRunHere` checks the run file and the run folder (:283-287).
- **Config and constants:**
  - `RUN_ID = /^r[0-9a-f]{8}(?:[0-9a-f]{8})?$/` (:25). `generateRunId` makes 16 hex digits (:42).
  - `LOCK_ATTEMPTS = 40` and `LOCK_WAIT_MS = 25` (:530-531) for `updateRun`; `RUNS_REMOVAL_LOCK_WAIT = { attempts: 50, delayMs: 200 }` (:100).
  - `STDOUT_LINES = 200` (:153); `keepAttemptStdout` writes mode `0600` (:168).
  - `PINNED` keeps `definition`, `workflows`, `admitted` unmasked (:544); `maskedRun` masks the other fields (:547-551).
  - Lock primitives `acquireLock`, `releaseLock`, `lockState`, `withFileLock` come from `src/update.ts` (:11).
- **Failure conditions and returns:**
  - `readRun` returns `'missing'` when the file is absent (:507) and `'corrupt'` when the JSON fails `isRunState` or `RunProgressSchema` (:512-517).
  - `updateRun` returns `{ status: 'busy' }` after 40 failed lock tries (:567-573), `{ status: 'corrupt' }` for a corrupt run (:578), and writes nothing when `change` returns no `write` (:581).
  - `takeRunLock` returns `{ kind: 'busy', error: { code: 'driver_running' } }` when a live process holds `driver.lock` after `waitMs` (:352-359). `tryDriverLock` throws `RunRemovedError` when the run or its data home is gone (:387) and `RunsRemovalLockTakenError` when the removal lock stays taken (:391).
  - `withRunLock` maps a removal refusal to `run_not_found` or `busy` (`runRemovalRefusal`, :272-277).
  - `withRunnerLock` returns `'held'` when a live process holds the runner lock (:426). `runnerAlive` tests that lock without taking it (:436-438).
  - `appendAttemptOutcome` returns `'unknown_run'` when the run file is missing (:204).
  - `keepAttemptStdout` returns `undefined` on no output or a write failure, with a warning (:164, :169-172).
- **State paths:**
  - Created: run file (:581), locks (:77, :568, :384), attempt directories (through callers), `outcomes/` (:206), `owner.json` (:596-597).
  - Cleared: `withCleanupLock` and `updateRun` release their locks in `finally` (:82, :585); `takeRunLock` releases `driver.lock` in `finally` (:367).
  - `runsDrivenIn` lists live drivers: a `driver.lock` or a `runner.lock` that `lockState` reports `live` (:329-335).
- **Callers:**
  - `updateRun`: `src/workflow/engine.ts:199`, `:2255`, `src/workflow/leftovers.ts:277`, `src/workflow/handoff.ts:401`.
  - `withRunLock`: `src/workflow/protocol.ts:743`, `:1040`, `src/workflow/drivers/local/local-driver.ts:513`.
  - `takeRunLock`: `src/workflow-commands.ts:1371`, `src/workflow/run-controls.ts:391`, `:784`, `src/workflow/fleet/member.ts:323`.
  - `withRunnerLock`: `src/workflow/drivers/skill/skill-runner.ts:95`.
  - `withCleanupLock`: `src/workflow/run-controls.ts:72`, `src/workflow/leftovers.ts:260`.
  - `isRunHere`: `src/workflow/runtimes/attempt.ts:1111` and `:1119` (inside the removal lock), and `src/workflow/store.ts:379`, `:382`.
  - `appendAttemptOutcome`: `src/contribute.ts:236`. `readAttemptOutcomes`: `src/workflow/engine.ts:3568`.
  - `keepAttemptStdout`: `src/workflow/drivers/local/local-driver.ts:430`, `src/workflow/fleet/member.ts:954`.
  - `runsDrivenIn`: `src/uninstall.ts:3972`.
  - `readRun`: called across `src/workflow` (for example `src/workflow/run-location.ts:71`).
- **Not read (remaining):** `store.ts` 440-499 (the run schema section) and 600-622 (the end of `installOwner`). Lines 1-270 are covered by the citations above.

## team-pin.ts

Role: the team revision a run starts from (the newest pushed team commit, plus a patch for local edits), so the run reads team files at a fixed pin.

Exports: `TeamPin` type (:20), `PinRead` (:23), `TeamPin` object (:80) with `capture` (:85), `keepPatch` (:102), `withTree` (:111).

- **Data read/written:**
  - Patch file `<runs>/<run>/team-pin.patch` (`patchPath`, :26-27), written by `keepPatch` with `writeFileAtomic` (:103) and read in `withTree` (:115).
  - `changesPast` copies the member's git index to a `mkdtemp` directory under `os.tmpdir()` (:54), runs `git add -A` and `git diff --cached` against a copy (:58-68), and removes the directory in `finally` (:74).
  - `withTree` clones the pinned revision through `withTeamRevision` (`cache.ts`), then runs `git apply --binary` with the patch on stdin (:121-126).
- **Config and constants:** `repositoryRoot` is the business root in self mode, else `repo.localPath` (:31-33). `teamPathspec` is the knowledge dir relative to the root, or `.` (:36-38). The pin schema is `TeamPinSchema` from `store.ts`.
- **Failure conditions and returns:**
  - `capture` returns `undefined` when the checkout is not a git repo, has no HEAD commit, or is not the repository top (:91). A failed diff is logged as a warning and the pin keeps only the revision (:95-98).
  - `withTree` returns `{ ok: false, failed }` when the patch is gone or its hash differs from `teamPin.patch` (:117-118), when the patch does not apply (:125), or when `withTeamRevision` fails (:131).
  - `changesPast` returns `{ failed }` on a git error (:65, :70).
- **State paths:**
  - Created: `team-pin.patch` (:103), when `capture` finds changes (:98).
  - Cleared: the temp index directory (:74).
- **Callers:** `TeamPin.capture`: `src/workflow/engine.ts:1594`. `TeamPin.keepPatch`: `src/workflow/engine.ts:1629`. `TeamPin.withTree`: `src/scorers/run-scorers.ts:58`.

## template.ts

Role: parses and renders `{{ ... }}` templates in prompts, env values and every string inside a `with` value, reading inputs, steps, with, run and item.
Exports (selection): `parseTemplate` (:143), `renderValue` (:262), `renderText` (:241), `renderLeaseText` (:249), `templateExpressions` (:190), `stepRoleSpec` (:207), `confinedTemplateErrors` (:315), `modelTemplateErrors` (:323), `writesTemplateErrors` (:336), `maxParallelTemplateErrors` (:346), `stepExpressions` (:371), `stepPaths` (:385), `renderStrings` (:406).

- **I/O:** none.
- **Failure conditions and returns:**
  - `parseTemplate` (:143-187) returns `{ ok: false, errors }` when a template does not parse. Messages come from `readOf` (:109-126), including `WITH_MESSAGE` (:95) for a `with` read that is not one path.
  - `renderLeaseText` (:249-259) returns `{ code: 'invalid_template', message }` when the text does not parse (:255), else the rendered text.
  - `renderText` renders a missing value as `''` (`textOf`, :234-236).
  - `renderStrings` (:406-426) returns `{ ok: false, error }` at the first template that does not parse (:412, :421).
  - `confinedTemplateErrors` (:315-317), `modelTemplateErrors` (:323-330), `writesTemplateErrors` (:336-339) and `maxParallelTemplateErrors` (:346-359) return `TemplateError[]` for a read outside the roots each field allows.
- **Config and constants:** `PATHS` (:71) names the roots `inputs`, `steps`, `with` and `run`. `item` is a root only where an item is bound (:73-80). `ANY_BRACES` (:87) and `ESCAPED` (`\{{`, :93) define what is a template and what is a literal `{{`.
- **State paths:** none.
- **Callers:**
  - `renderValue`: `src/workflow/workspace.ts:1344`, `src/workflow/fan-out.ts:147`.
  - `renderText`: `src/workflow/engine.ts:345` (in `renderLeaseText`), `src/workflow/fleet/record.ts:478`, `src/default-scorers.ts:98`, `:100`.
  - `parseTemplate`: `src/default-scorers.ts:84-85`, `src/workflow/fan-out.ts:146`, `src/workflow/parse.ts:2314`.
  - `renderStrings`: `src/workflow/engine.ts:286`, `:989`, `src/workflow/whole-workflow.ts:168`.
  - `stepPaths`: `src/workflow/engine.ts:817`, `src/workflow/whole-workflow.ts:158`.
  - `templateExpressions`: `src/workflow/parse.ts:2325`.

## types.ts

Role: the workflow and run type definitions: `WorkflowDefinition`, `RunState`, `WorkflowFailure` and the admitted-workflow types. The file header calls it the "v1alpha1 local-driver subset", which this pass did not check against current code.
Exports (selection): `DriverIdentity` (:21), `OutputSchema` (:27), `StepHitl` (:43), `WorkflowStep` (:77), `Budget` (:184), `ForEach` (:189), `StepLoop` (:213), `TeamPlace` (:225), `ConfinedPlace` (:233), `STEP_ACTIONS` (:241), `hasAction` (:244), `StepWorkflow` (:256), `stepWorkflow` (:262), `isWorkflowFile` (:271), `workflowRunBy` (:280), `WorkflowDefaults` (:315), `STARTED_BY` (:349), `INVOKE_VALUES` (:354), `WorkflowDefinition` (:358), `WorkflowDiagnostic` (:398), `StepLease` (:442), `WorkflowFailure` (:470), `RunState` (:489), `AdmittedWorkflow` (:639).
- **I/O:** none. **Failures:** `WorkflowFailure` is the shape `{ code, message }` (:470). **Callers:** type imports across `src/workflow`.

## usage-limits.ts

Role: handles a step that stops on its tool's usage limit: the capped wait for the reset, the book of kept limits, and handing the run on.

Exports: `LimitedOn` (:146), `KeptLimitSchema` (:152), `KeptLimit` (:165), `WhenIdle` (:168), `UsageLimitBook` (:174), `UsageLimits` (:294).

- **Data read/written:** no disk. The book is held in memory and kept in the run as `kept` limits (`KeptLimitSchema`, :152-165).
- **Config and constants:**
  - `WAIT_CAP_MS = 6 * 3_600_000` (:17): an unattended run waits for a reset up to this cap.
  - `FIRST_TRY_MS = 60_000` (:20) and `LONGEST_TRY_MS = 30 * 60_000` (:21): a limit with no reset time is retried at doubling intervals from the first to the longest.
  - `resetOf` parses the reset from the tool's text, Claude Code and Codex formats (:103-126).
- **Failure conditions and returns:**
  - A reset already in the past is spaced like no reset (:247-249).
  - `open` takes `capMs` and `zone` defaults and returns a book (:194). The messages at :211-225 say whether the run waits, moves on, or is offered.
  - The driver hands the step back with `usage_limited` in its message (header :5-13).
- **State paths:** kept limits are stored in the run through the `kept` argument (:194).
- **Callers:** `UsageLimits.open`: `src/workflow/drivers/local/local-driver.ts:1188`, `src/workflow/drivers/skill/tick.ts:90`. `UsageLimits.memberZone`: `src/workflow/steps/runtime-steps.ts:83`.

## whole-workflow.ts

Role: decides whether a `workflow:` step can go to one runtime whole as one attempt, and which of its steps run a command or prompt.
Exports: `WholeRun` (:17), `wholeFit` (:27), `wholeRunDefinition` (:71), `inlineReads` (:154), `wholeInputs` (:167), `WholeEndSchema` (:181), `WholeEnd` (:190).

- **I/O:** one read-only check. `wholeFit` calls `DefaultWorkflows.isShipped` (:51), which tests with `fs.existsSync` whether teamai ships a workflow of that name (`src/default-workflows.ts:94-100`). Nothing is written.
- **Failure conditions and returns:**
  - `wholeFit` (:27-57) returns `{ unfit }` with the reason when the step runs no workflow this run kept (:30, "it runs no workflow this run kept"), when `notWhole` names a reason (:31-33), or when a step is pinned to this machine (:52-54, "step X runs only on this machine"). Otherwise it returns `{ child, runs }` (:56).
  - `notWhole` (:91-129) gives these reasons: a `from` step (:93); a clone, a team repo or a confined directory as the step's workspace (:101); `workspace: new` in its workflow (:104); its own `setup` (:106); `on_limit: end_turn` (:109). For each inner step: neither a command, prompt, answer nor gate (:115); a workflow (:117); interactive (:119); its own copy (:121); a team role (:123); `deliver` (:125).
  - `readAround` (:136-148) returns a reason when an inline workflow reads an item or a step outside it.
  - `wholeInputs` (:167-175) returns `{ error }` when `with` does not render (:170) or is not JSON (:174).
  - `wholeRunDefinition` (:71-83) sets the budget to the smallest of the step's own budget (not a `for_each` step's), the workflow's, and `budgetLeft` (:74-75). The model is the workflow's, else `defaultModel` (:76).
  - `WholeEndSchema` (:181-188) parses what a whole run's exec answers: `outcome` `succeeded` or `failed`, an optional `end`, `outputs`, `failure` and `tokens`.
- **Config and constants:** `inShippedWorkflow` comes from `DefaultWorkflows.isShipped` (:51); `isPinnedToHost` comes from `requirements.ts` (:52).
- **State paths:** none.
- **Callers:**
  - `wholeFit`: `src/workflow/engine.ts:1138`, `:1774`.
  - `wholeRunDefinition`: `src/workflow/fleet/member.ts:1416`.
  - `inlineReads`: `src/workflow/fleet/record.ts:424`.
  - `wholeInputs`: `src/workflow/fleet/record.ts:523`.
  - `WholeEndSchema`: `src/workflow/drivers/local/local-driver.ts:449`.
  - `WholeEnd` (type): `src/workflow/fleet/owner.ts:27` (import).

## workspace.ts

Role: plans a step's workspace (branch names, copy and clone contracts, which steps write which branch). Runs no git; a driver creates the worktree.

Exports (selection): `WorkspaceMode` (:19), `StepChanges` (:22), `WorkspaceContract` (:36), `CopyContract` (:39), `CopyContractSchema` (:63), `TeamContractSchema` (:66), `WorkspaceContractSchema` (:68), `SessionRef` (:75), `LeaseSession` (:81), `WorkspacePlan` (:85), `runBranchPrefix` (:98), `branchName` (:103), `resolveMode` (:120), `cloneOf` (:165), `confinedOf` (:177), `isIsolated` (:194), `worksInTeam` (:203), `deliveryProblem` (:241), `deliveryTarget` (:532), `sessionOf` (:823), `planWorkspace` (:895), `cloneBranchOf` (:1167).

- **Data read/written:** none. Pure planning; the header says a driver creates the worktree.
- **Config and constants:** `CopyContractSchema` and `TeamContractSchema` define the `workspace:` shapes (:63-68). `branchName` (:103-112) builds `teamai/<run>/<steps>/p<pass>`: a step segment keeps its id when that is alphanumeric, else a dash-readable form with `-x<hex of the id>` appended; an indexed segment adds `-<index>`; segments join with `-`.
- **Failure conditions and returns:**
  - `deliveryProblem` returns `bad_delivery` for a `deliver: pr` step without a writable branch (:259-267) and `no_base_branch` (:284).
  - `sessionOf` returns `bad_session` for a session that cannot be resumed (:838-876).
  - `planWorkspace` returns `workspace_base` when a clone or copy cannot start from the base (:677, :935, :938).
- **State paths:** none.
- **Callers:** `deliveryProblem`: `src/workflow/admission.ts:93` (through `checked`) and `src/workflow/protocol.ts:668`. `planWorkspace`: `src/workflow/engine.ts:1813, 2609, 2661, 2754, 3288, 3582` and `src/workflow/workspace.ts:1412`.

## worktree.ts

Role: git worktrees and git calls for workflow steps under `.teamai/workflow-worktrees`: ensures a step's worktree, commits and pushes its work. About 2,230 lines; this section covers the entry points.

Exports (selection): `AGENT_PATHS` (:19), `DELIVERY_ONLY_PATHS` (:46), `protectedPaths` (:55), `GitResult` (:65), `GIT_NOT_STARTED` (:75), `GIT_STOPPED` (:78), `git` (:157), `boundedGit` (:174), `UNTRUSTED_CONFIG` (:183), `untrustedGit` (:195), `remoteGit` (:361), `worktreePath` (:597), `stepCheckout` (:604), `worktreeCheckout` (:609), `gitPath` (:619), `removeWorktreeSetup` (:662), `runWorktreesOf` (:773), `removeRunWorktree` (:854), `hooksPath` (:866), `headCommit` (:871), `ensureWorktree` (:891), `setupUnfinished` (:935), `markSetup` (:941), `offBranch` (:954).

- **Data read/written:**
  - Worktrees at `<main>/.teamai/workflow-worktrees/<branch>-<hash>` (`worktreePath`, :597-601).
  - Hooks path `hooksPath(main)` (:866) and an empty hooks directory (header :2-4).
  - Local git exclude block with `.teamai/workflow-worktrees/` and `.teamai/workflow-hooks/` (:627), written under the member's exclude file (:634-639).
  - Temporary neutral clone directory `teamai-remote-*` under `os.tmpdir()` (:365) with an `alternates` file written (:371) and removed in `finally` (:386).
  - Git config keys: `extensions.worktreeConfig`, owned-config key, and `branch.tea...` upstreams (:694-715).
- **Config and constants:** `GIT_NOT_STARTED = 127` (:75), `GIT_STOPPED = 124` (:78). `UNTRUSTED_CONFIG` disables hooks and `fsmonitor` and replace refs (:183-184). `AGENT_PATHS` and `DELIVERY_ONLY_PATHS` decide which paths a delivery may change (:19, :46).
- **Failure conditions and returns:** git calls return `GitResult`; `unstartedGit` and `stoppedGit` build results for a missing binary or a timeout (:92, :101). `unansweredGit` builds an `Error` when git did not answer a yes-or-no question (:117). `protectedPaths` returns the changed paths a delivery may not touch (:55).
- **State paths:** worktrees under `.teamai/workflow-worktrees`, removed by `removeRunWorktree` (:854) and `removeWorktreeSetup` (:662, which also clears the exclude block and the config keys at :694-715).
- **Callers:** `ensureWorktree` (this file): called by `src/workflow/place/created.ts:61`. A same-named function also exists in `src/utils/branch-worktree.ts:225` (found by grep, not read). `protectedPaths`: `src/workflow/pr-delivery.ts` (import at :13). `git`: used across `src/workflow` (for example `src/workflow/pr-delivery.ts`, `src/workflow/cache.ts`).

## writes.ts

Role: checks a command step's `writes` paths, so changes under them in a read-only checkout are kept instead of failing with `read_only_dirty`.

Exports: `Writes` (:56), which bundles `isCheckoutPath` (:10), `isRenderedPath` (:18), `inCheckout` (:26), `keeps` (:48).

- **Data read/written:** `fs.realpathSync` in `inCheckout` (:29) resolves paths. No writes.
- **Config and constants:** none beyond path rules. A checkout path is not empty, not absolute, has no drive letter, and does not leave with `..` (:14).
- **Failure conditions and returns:** `realpathSync` errors are caught and the raw path is used (:28-31). The functions return booleans or string arrays and throw nothing.
- **State paths:** none.
- **Callers:**
  - `Writes.isRenderedPath`: `src/workflow/engine.ts:307`.
  - `Writes.isCheckoutPath`: `src/workflow/parse.ts:2045`.
  - `Writes.inCheckout`: `src/workflow/place/reader.ts:64`.
  - `Writes.keeps`: `src/workflow/place/reader.ts:67` (inside the `filter` on changed paths).

## drivers/local/local-driver.ts

Role: the local driver: runs a workflow on this machine by leasing steps, launching their commands, prompts and runtimes, and reporting back. About 1,870 lines; this section covers the entry points and the states they handle.

Exports: `STOP_SIGNALS` (:54), `_setDriverPollMs` (:63), `LocalHitl` (:117), `LocalDriverOptions` (:193), `DriverRuntimes` (:226), `runLocalDriver` (:491), `withDriverLock` (:504), `localStrictCan` (:549), `personAnswers` (:633).

- **Data read/written:**
  - Takes `runs/<run>/driver.lock` through `withRunLock` with `waitMs: 0` (:513; `store.ts:398-409`). Run state is written through `next`, `report` calls to the engine (`updateRun`, `store.ts:558`).
  - Removes an attempt's runtime file with `fs.rm(attemptRuntimePath(...), { force: true })` (:376).
  - Signal handlers: `process.on` for `STOP_SIGNALS` (`SIGINT`, `SIGQUIT`, `SIGTERM`, `SIGHUP`, :54) are installed only in parallel mode (:1155, :1177), and the driver aborts its prompts when a signal arrives (:1167-1175).
- **Config and constants:**
  - `STOP_SIGNALS` (:54).
  - `localStrictCan` sets `network: false`, `env: true`, and `isolation` to `sandbox` only when `isSandbox(config, options)` (:549-550).
  - `personAnswers(mode)` is the default for HITL questions (:697).
- **Failure conditions and returns** (each returns `{ error: { code, message } }`, not a throw):
  - `invalid_run` for a malformed id (:511).
  - `busy` when `updateRun` cannot take the lock (:675), `run_unreadable` for a corrupt run (:677).
  - `runtime_failed` when the host or tool runtime is not ready (:726, :742).
  - `run_unreadable` when the engine returns a lease the driver cannot run (:1453); `driver_stuck` when an attempt was leased again before it was reported (:1456).
  - `runtime_protocol` for a step leased whole on a runtime that does not take it (:1533).
  - `interrupted` when a signal stops the drive (:1323), or a question closes without an answer (:1325, :1787, :1707).
  - `confined_pending` when only confined steps remain that no tool here can run (:1671).
  - `usage_limited` when a step's tool stopped on its usage limit (:1696).
  - `busy` with a message held in the variable `needsSandbox` (:1754). The variable is true when this machine is not a sandbox and a held wait lacks the isolation requirement (`src/workflow/drivers/local/local-driver.ts:1752`).
  - A lock held by another live process is `driver_running` from `withRunLock` (`store.ts:408`), not from this file.
- **State paths:**
  - Holds `driver.lock` for the length of the drive (:513).
  - Runtime files, removed by `fs.rm` (:376).
  - Signal listeners, added at :1155 and removed in `handle([])` (:1152).
- **Callers:**
  - `runLocalDriver`: `src/workflow-commands.ts:208`, `src/workflow-drive.ts:20`, `src/workflow-drive.ts:27`.
  - `withDriverLock`: `src/workflow-commands.ts:1577`, `src/workflow-commands.ts:1823`, and `src/workflow/drivers/local/local-driver.ts:497`.
  - `localStrictCan`: `src/workflow-commands.ts:702`, `src/workflow/drivers/local/local-driver.ts:723`.
  - `personAnswers`: `src/workflow-commands.ts:839`, `src/workflow/drivers/local/local-driver.ts:697`.

## drivers/skill/child-brief.ts

Role: writes the brief a child agent works one prompt step from, and reads the result it leaves for the attempt's report.

Exports: `ChildResult` (:39), `writeChildBrief` (:46), `readChildResult` (:135).

- **Data read/written:**
  - Writes `<attemptDir>/brief.md` (:125) with `redact(brief, { envSecrets: secrets, patterns: false })` through `writeFileAtomic` (:129).
  - Reads the child's result file with `readRegularFile` (:137). The path is `attemptResultPath` (`src/workflow/store.ts:186-187`): `<attemptDir>/out/result.json`, with `attemptDir` = `runs/<run>/attempts/<attempt>/` (`store.ts:122-123`, `:140-141`) and `result.json` from `ATTEMPT_RESULT_FILE` (`store.ts:179`). The brief names the same path to the child (`src/workflow/drivers/skill/child-brief.ts:116`).
- **Config and constants:** the expected result shape is `ChildResultSchema` (:27-39), with `changed` paths parsed by `ChildChangedSchema` (:27).
- **Failure conditions and returns:** `readChildResult` returns `{ kind: 'failure', failure: { code: 'tool_failed' } }` when the child wrote no file (:140), when it is not JSON (:148), or when it is not a result (:153).
- **State paths:** `brief.md` is created per attempt (:125). The result file is read only.
- **Callers:** `writeChildBrief`: `src/workflow/drivers/skill/skill-runner.ts:343`. `readChildResult`: `src/workflow/drivers/skill/tick.ts:725`.

## drivers/skill/child-model.ts

Role: picks the model the child of a prompt step runs on, for the session's tool.

Exports: `pickChildModel` (:13).

- **Data read/written:** reads the deployed agent through `loadDeployedAgent` (:31); no writes.
- **Config and constants:**
  - An exact `model` that matches `StepModelSchema` is used as `by: 'step'` (:25-28).
  - Agent files and aliases apply only when `agentFormatOf(tool)` is defined (:30).
  - The step's agent definition skips `defaults.model` when it cannot be read (:32, :33).
- **Failure conditions and returns:** returns `{ ok: false, failure }` with `model_unavailable` when the model is asked for but no session tool is named (:37-39), or when teamai resolves no model for that tool (:41-43). It forwards a failure from `chooseStepModel` (:52-54). No throws.
- **State paths:** none.
- **Callers:** `src/workflow/drivers/skill/skill-runner.ts:333`.

## drivers/skill/engine-replies.ts

Role: parses the engine's envelopes (answers to `next`, `respond` and `report`) into the reply each transition row takes, and reads a lease.

Exports: `readLease` (:16), `engineReply` (:90), `respondReply` (:141), `reportReply` (:152), `startedOf` (:169).

- **Data read/written:** none.
- **Failure conditions and returns:**
  - `engineReply` returns `{ reply: { kind: 'error', error: { code: 'run_unreadable', ... } } }` when the `next` answer is not a reply this teamai can read (:95), and again for a leased step it cannot read (:133, "Update teamai").
  - `respondReply` and `reportReply` pass an error envelope through with its code (:142, :153) and map an unreadable answer to `run_unreadable` (:147, :156).
  - `readLease` returns `undefined` for an unreadable lease (:16).
- **State paths:** none.
- **Callers:** `engineReply`: `src/workflow/drivers/skill/tick.ts:301`, `src/workflow/drivers/skill/tick.ts:343`. `readLease`: `src/workflow/drivers/skill/job.ts:9` (import) and `src/workflow/drivers/skill/engine-replies.ts:130`.

## drivers/skill/job.ts

Role: saves and reads each runner's job file: its attempt's lease, masked, kept beside the attempt.

Exports: `Job` (:16), `readJob` (:25), `writeJob` (:37).

- **Data read/written:** `<attemptDir>/job.json` (`jobPath`, :21-23; `attemptDir` is `store.ts:122`). `writeJob` creates the attempt directory (:39) and writes `{ lease: raw }` through `redactJson` and `writeJsonAtomic` (:40). `readJob` reads with `readRegularFile` (:27).
- **Config and constants:** `JobSchema` holds one optional `lease` field (:13). `readLease` (`engine-replies.ts:16`) parses it.
- **Failure conditions and returns:** `readJob` returns `undefined` for a missing file, a schema mismatch, or an unreadable lease, and never throws (:25-33). `writeJob` rejects on filesystem errors.
- **State paths:** created by `writeJob` (tick), read by the runner. Not removed in this file.
- **Callers:** `writeJob`: `src/workflow/drivers/skill/tick.ts:115`. `readJob`: `src/workflow/drivers/skill/skill-runner.ts:235`.

## drivers/skill/journal.ts

Role: appends the `runs/<run>/journal.jsonl` line for each skill-driver call a session makes, holding ids and codes only.

Exports: `journalCall` (:151).

- **Data read/written:**
  - File: `journal.jsonl` beside `skill.json` (`journalPath`, :46-48).
  - Reads the file with `readRegularFile` (:127) and appends with `appendRegularFile` (imported :16).
  - Lines are passed through `redactJson` with the run's secrets before writing (:143).
- **Config and constants:** `journalCall` runs under the run lock through `context.locks.take(run, ...)` (:168). Each asked action is keyed by `askedKey` (:51-59) so a repeated turn adds no duplicate line.
- **Failure conditions and returns:** `journalCall` returns `void`. The header (:147-148) says that when the lock stays busy only the call's own line is written, and the next turn shows the rest. Its caller is `src/workflow/drivers/skill/skill-driver.ts:470`. The lock is taken with `context.locks.take(run, ...)` (`src/workflow/drivers/skill/journal.ts:168`); on `busy` (`src/workflow/drivers/skill/journal.ts:186-188`) it appends only the call's own line.
- **State paths:** appended to `journal.jsonl`; removed with the run directory, not in this file.
- **Callers:** `src/workflow/drivers/skill/skill-driver.ts:470`.

## drivers/skill/literals.ts

Role: every command line the skill driver prints, built only in this module, and the permission patterns that pre-approve them.

Exports (selection): `INVOCATIONS` (:13), `Invocation` (:15), `invocationOf` (:18), `generatedStartPatterns` (:26), `describeLiteral` (:31), `startLiteral` (:54), `localStartLiteral` (:71), `appStartLiteral` (:79), `resumeLiteral` (:89), `nextLiteral` (:118), `pollLiteral` (:130), `reportLiteral` (:154), `runnerArgs` (:172).

- **Data read/written:** none.
- **Config and constants:** `INVOCATIONS = ['teamai', 'npx teamai-cli']` (:13). Each literal is validated with `LiteralSchema.parse` (:155, :168), so a malformed command throws.
- **Failure conditions and returns:** `LiteralSchema.parse` throws a Zod error on a malformed literal (:155, :168). Other builders return strings.
- **State paths:** none.
- **Callers:** `startLiteral`: `src/workflow/drivers/skill/preflight.ts:418`, `:421`; `localStartLiteral` and `appStartLiteral`: `src/workflow/drivers/skill/preflight.ts:431`. `runnerArgs`: `src/workflow/drivers/skill/skill-runner.ts:46`.

## drivers/skill/preflight.ts

Role: before a run starts: what `describe` asks the person, and whether a start carries every answer it needs.

Exports (selection): `StartAnswer` (:18), `needsTool` (:24), `HITL_MODES` (:33), `StartCheck` (:37), `neededAnswers` (:42), `localReason` (:55), `attendedReason` (:88), `personClauses` (:93), `isLeft` (:105), `checkStartAnswers` (:110), `listOf` (:138), `Proposed` (:389), `localPromptTool` (:397), `askFor` (:409), `ceilingOf` (:494).

- **Data read/written:** none. Config and the tool list arrive as arguments.
- **Config and constants:**
  - `HITL_MODES = ['person', 'recommend', 'auto-approve']` (:33).
  - `SKILL_MAX_CHILDREN = 3` (:491) is the default ceiling for steps run at once. `ceilingOf` returns `config.workflows?.max_parallel`, else 3 (:494-496).
  - `localPromptTool` reads `config.workflows?.tools.default` (:399) and the member's `aiTools` (:397-402).
- **Failure conditions and returns:**
  - `checkStartAnswers` (:110-135) returns `confirm-needed` with the `missing` answers (from `neededAnswers` and `needsTool`, :123) and `outOfRange` when `parallel` is above the ceiling (:124, :126-131). Otherwise it returns `{ kind: 'ok', parallel: answers.parallel ?? 1, hitl: answers.hitl ?? 'person' }` (:134).
  - `localReason` (:55-81) returns the English reason a local driver is needed: a step that runs as a team role (:58-60), a benchmark that needs a sandbox (:62-64), or a local route with the copy `run` or `step` (:66-80).
  - `attendedReason` (:88-90) returns `unattendedReason` for `invoke: ask`, else `undefined`.
  - `askFor` (:409-470) returns a `DescribeAsk` of kind `start` (:418), `start` with inputs for `unattended` (:419-424), `tool` (:426-429), `local` (:431), `denied` (:433), `background` (:434-455) and `ask` (:457-462). `closingOf` (:473-477) writes the question's last line.
- **State paths:** none.
- **Callers:**
  - `checkStartAnswers`: `src/workflow/drivers/skill/skill-driver.ts:558`.
  - `askFor`: `src/workflow/drivers/skill/skill-driver.ts:555`. `localPromptTool`: `src/workflow/drivers/skill/skill-driver.ts:555`, `:567` (grep only).
  - `ceilingOf`: `src/workflow/drivers/skill/skill-driver.ts:488`, `:525`, `src/workflow-published-runs.ts:173`.
  - `localReason`: `src/workflow/drivers/skill/skill-driver.ts:530`, `src/workflow-published-runs.ts:188`.
  - `attendedReason`: `src/workflow/drivers/skill/skill-driver.ts:537`, `:560`.
  - `needsTool`: `src/workflow/drivers/skill/tick.ts:428`, `src/workflow/drivers/skill/skill-driver.ts:541`.
  - `neededAnswers`: `src/workflow/drivers/skill/skill-driver.ts:540`.
  - `isLeft`: `src/workflow-published-runs.ts:187`.
  - `skill-driver.ts:35` re-exports `ceilingOf`, `isLeft`, `listOf`, `localReason` and `personClauses`, so `src/workflow-published-runs.ts` imports them from the skill driver.

## drivers/skill/session-host-profiles.ts

Role: the session host question's options, and the profile each host runs steps with (children, who makes places, child agents).

Exports: `SESSION_HOST_CHOICES` (:12), `SessionHostChoice` (:14), `SessionHostProfile` (:17), `SESSION_HOST_PROFILES` (:41), `SESSION_HOST_QUESTION` (:62), `canFor` (:65), `sessionJudgeTool` (:70), `confinedCan` (:79), `ConfinedJudge` (:92), `sessionOffers` (:102), `sessionToolJudge` (:112).

- **Data read/written:** none on disk. `sessionOffers` (:102-108) returns no offer without a tool; with one it offers the session tool at `verified` when `sessionToolJudge` finds it confined-capable (:104-106), else the tool at `best-effort` with `read` access (:107-108). `sessionToolJudge` (:112) returns `undefined` for a tool teamai cannot run confined, and otherwise calls `confinedToolLevel` (`src/workflow/confined-launch.ts:74-87`), which returns `undefined` when the executable is not on PATH or the tool's recorded home is gone (`confined-launch.ts:81`). **Callers:** `sessionToolJudge`: `src/workflow/drivers/skill/tick.ts:593`. `sessionOffers`: `src/workflow/drivers/skill/tick.ts:420` and `src/workflow/drivers/skill/skill-driver.ts:526`. `sessionOffers` does not call `confinedOffers`.
- **Config and constants:** `SESSION_HOST_CHOICES = ['h1', 'h2', 'h3', 'h4']` (:12). `SESSION_HOST_PROFILES` maps each choice to a profile (:41).
- **Failure conditions and returns:** `canFor(undefined)` returns the default decided capabilities (:65). No throws in the parts read.
- **State paths:** none.
- **Callers:** `canFor`: `src/workflow/drivers/skill/tick.ts:15` (import), `src/workflow-published-runs.ts:173`. `SESSION_HOST_PROFILES`: `src/workflow/drivers/skill/tick.ts:570`. `sessionOffers`: `src/workflow/drivers/skill/skill-driver.ts:526` (via `describe`), `src/workflow/drivers/skill/tick.ts:420` (imported).

## drivers/skill/skill-driver.ts

Role: entry of the skill driver: parses each `workflow start`, `next` and `report --driver skill` call and runs it against the run.

Exports: `canFor`, `ceilingOf`, `isLeft`, `listOf`, `localReason`, `personClauses` (re-exports at :33-35), `SkillCall` (:38), `RunnerJob` (:67), `CommandRun` (:75), `Runners` (:83), `SkillContext` (:97), `skillContext` (:132), `sessionDrivesRun` (:157), `isSkillRunnerHolding` (:172), `whileNoDriverHere` (:185), `drivesUndoneRun` (:205), `parseInputsFlag` (:309), `parseSkillResume` (:344), `parseSkillCall` (:371), `runSkillCall` (:460).

- **Data read/written:** reads `skill.json` through `readSkillState` at :158, :173, :187, :212; writes through `context.locks.take(run, ...)` with `writeSkillState` (:584). Journal append through `journalCall` (:470).
- **Config and constants:** `runners` is built by `detachedRunners(config)` (:148), so spawning, `alive`, `command`, `stopLeft` and `sleep` come from `skill-runner.ts`.
- **Failure conditions and returns:**
  - `parseInputsFlag` (:309-317) returns `{ inputs }` for any text that `JSON.parse` accepts and `{ error }` with `invalid_json` (:315) when it does not; it checks nothing else.
  - `runSkillCall` answers each call as a `SkillAnswer`; `poll` and `foreground` handle the wait and the non-wait forms (:494-510).
  - `parseSkillCall` (:371) returns `invalid_arguments` for a name that is not a workflow name (:379) and passes a `parseInputsFlag` error through with `next: null` (:386-388). `hitlOf` (:334-338) refuses `--hitl person` in an unattended run with `NOBODY_ANSWERS` (:327). `next` maps to `takeover` (:426), `choose`, `ack`, `adopt` (with `path.resolve(adopt)`), or a plain `next` with `wait` (:434). `report` is a `runner` when `isAttemptRunner` matches its attempt (:450), else an `agent` that carries `modelUnavailable` (:452).
  - `parseSkillResume` (:344) gives `claim` `offered` for `next`, `any` for `claim`, and `lacking` otherwise; `confirmed` is `confirmed === true`; `tools` becomes `tool`.
- **State paths:** `skill.json` and `journal.jsonl` (`journal.ts:46-48`), both under the run directory.
- **Callers:**
  - `skillContext`: `src/workflow-commands.ts:470`.
  - `runSkillCall`: `src/workflow-commands.ts:477`.
  - `parseSkillCall`: `src/workflow-commands.ts:453`.
  - `parseInputsFlag`: `src/workflow-commands.ts:626`.
  - `parseSkillResume`: `src/workflow-commands.ts:1622`.
  - `sessionDrivesRun`: `src/contribute.ts:213`, `src/workflow-commands.ts:1202`, `src/workflow-commands.ts:1546`.
  - `drivesUndoneRun`: `src/workflow-offers.ts:83`.
  - `whileNoDriverHere`: `src/workflow-commands.ts:1437`.

## drivers/skill/skill-runner.ts

Role: the detached runner of one attempt. It prepares the attempt's place, runs its command or offers its prompt, reports it, and holds `runner.lock` for its life.

Exports: `detachedRunners` (:39), `runRunner` (:94). Internal stages are typed by `Stage` (:72-91).

- **Data read/written:**
  - Holds `attempts/<attempt>/runner.lock` for the whole run through `withRunnerLock` (:95; `store.ts:423`).
  - Reads `skill.json` through `readSkillState` (:168) and the job file through `readJob` (:235).
  - Writes `skill.json` after each step (:182, :268, :307, :321, :371, :393) and `output.log` for the command's output (:464).
  - Spawns the runner as a detached `process.execPath` child running the CLI entry, with `attemptEnv(config, run, attempt, mode)` in its env (:46-47).
- **Config and constants:**
  - `RUNNER_POLL_MS` (10 s) between checks (:142; `tick.ts:44`).
  - `WAIT_BOUND_MS` for the lock wait in `locked` (:149; `tick.ts:32`).
  - `STALE_WINDOW_MS` from `handoff.ts` for a silent orchestrator (:406).
  - `RUNNER_POLL_MS` or less, so one check falls on `expiresAt` (:376-380).
- **Failure conditions and returns:**
  - `detachedRunners.spawn` throws when the entry script is unknown (:44) or the runner cannot start in its checkout (:52-55), with a message that tells the user to restore the checkout or run `teamai workflow cancel <run>`.
  - `runRunner` returns `{ data: { runner: { attempt, status: 'held' } } }` when another live runner holds the lock (:97).
  - `runAttempt` loops until the attempt is reported or gone (:100-143). Setup failures call `setupFailed` or `fail`, which send a failure report (:107-108, :199-203, :274-282).
  - `refuseDirtyAdoptedCommand` may refuse a command and report it (:120-125).
  - `locked` retries while another process holds the run lock (:146-163).
- **State paths:**
  - Created: `runner.lock` (:95), `output.log` (:464), `skill.json` updates.
  - Cleared: the runner lock is released by `withRunnerLock` when the body ends (`store.ts:423`).
- **Callers:** `runRunner`: `src/workflow/drivers/skill/skill-driver.ts:510`. `detachedRunners`: `src/workflow/drivers/skill/skill-driver.ts:148`.

## drivers/skill/skill-state.ts

Role: reads and writes `runs/<run>/skill.json`, the skill driver's state between calls.

Exports: type aliases `ReportBody` (:49), `ModelPick` (:60), `Dispatch` (:87), `AttemptState` (:145), `TurnEvent` (:173), `Gate` (:195), `SkillState` (:260); functions `childTitle` (:93), `newSkillState` (:269), `scoringSkillState` (:290), `drivesRun` (:322), `readSkillState` (:326), `writeSkillState` (:341), `removeSkillState` (:346).

- **Data read/written:**
  - `runs/<run>/skill.json` at `skillStatePath` (`store.ts:127-129`), read by `readSkillState` (:327) and written with `writeJsonAtomic` after `redactJson` (:342).
  - `removeSkillState` deletes it with `fs.rm(..., { force: true })` (:347).
- **Config and constants:** the `SkillStateSchema` validates the file on read (:332). `STOP_REASONS` (:102) lists the stop reasons.
- **Failure conditions and returns:**
  - `readSkillState` returns `{ kind: 'missing' }` when the file is absent (:329), `{ kind: 'unreadable', reason }` when the JSON or schema fails (:334-336). It does not throw.
  - `writeSkillState` and `removeSkillState` take a `RunLock` and must only be called by a holder (comments :340, :345). The lock type is checked by the type system, not at runtime.
  - `drivesRun` is true only when the session equals `orchestrator.session` (:322-324).
- **State paths:** created by `writeSkillState`, removed by `removeSkillState` (called from `tick.ts:439` and `tick.ts:447`).
- **Callers:** `readSkillState`: `src/workflow/drivers/skill/skill-runner.ts:168`, `src/workflow/drivers/skill/skill-driver.ts:158`, `src/workflow/drivers/skill/tick.ts:165`. `writeSkillState`: `src/workflow/drivers/skill/skill-runner.ts:182`, `src/workflow/drivers/skill/tick.ts:124`. `removeSkillState`: `src/workflow/drivers/skill/tick.ts:439`.

## drivers/skill/tick.ts

Role: the shell around the skill driver's transitions: takes the run lock, reads and saves `skill.json`, calls the protocol for each effect, and feeds answers back.

Exports: `WAIT_BOUND_MS` (:32), `WAIT_POLL_MS` (:35), `WAIT_GRACE_MS` (:38), `TICK_LOCK_WAIT_MS` (:41), `RUNNER_POLL_MS` (:44), `traced` (:48), `applyEffects` (:62), `runTick` (:149), `plannedState` (:222), `ForegroundCall` (:513), `foreground` (:636), `agentReport` (:716), `poll` (:763).

- **Data read/written:**
  - Reads and writes `skill.json` through `readSkillState` (:165, :384, :620, :686) and `writeSkillState` (:124, :168, :497, :606, :656, :662).
  - Writes the job file through `writeJob` (:115) for a lease the engine sent.
  - Reads a child's result through `readChildResult` (:725).
  - Removes `skill.json` through `removeSkillState` (:439, :447) on the rows that end the driver's state.
- **Config and constants:**
  - `WAIT_BOUND_MS = 100_000` (:32), `WAIT_POLL_MS = 2_000` (:35), `WAIT_GRACE_MS = 5_000` (:38), `TICK_LOCK_WAIT_MS = 30_000` (:41), `RUNNER_POLL_MS = 10_000` (:44). `GRACE_CHECK_MS = 250` (:45).
  - The scoring tick takes each scored run's lock with a zero wait (`context.locks.take(run, ..., 0)`, :171); a busy run waits for the next tick (:173).
- **Failure conditions and returns:** the file exposes effects and rows rather than throws. A busy scored run is skipped (:173). `J9` and `J10` drop a run once it is done or its tick fails (header :156-158).
- **State paths:** `skill.json` is written at every tick and removed on the end rows; `job.json` is written for each lease (:115).
- **Callers:** `poll` and `foreground`: `src/workflow/drivers/skill/skill-driver.ts:494-510`. `runTick`: `src/workflow/drivers/skill/skill-runner.ts:392`, `src/workflow/drivers/skill/tick.ts:167`. `applyEffects`: `src/workflow/drivers/skill/skill-runner.ts:181`.

## drivers/skill/transitions.ts

Role: the skill driver's state machine as rows: each row takes one kind of input and returns the new state and the effects to apply.

Exports (selection): `TransitionRow` (:25), `TRANSITIONS` (:35), `RowId` (:154), `ReadLease` (:157), `EngineReply` (:171), `RespondReply` (:185), `ReportReply` (:188), `judgedBy` (:211), `Effect` (:233), `Refusal` (:252), `HOST_BACKGROUND` (:276), `startRow` (:456), `readiedRow` (:501), `callRow` (:590), `tickRow` (:688), `scoringTickRow` (:735), `scoredRow` (:743), `chooseRow` (:779).

- **Data read/written:** none. Pure functions and a constant table.
- **Table:** `TRANSITIONS` (:35) holds 116 rows, each with `id`, `state`, `input`, `guard`, `effects`, `next` and `action` (`TransitionRow`, :25-33). Row ids follow a family letter: `R` for run start and resume, `D` for drive, `C` for runner, `J` for judging, `X` for done, `S` for the call path. Rows named by earlier passes and not re-read here: `R8` (:49), `R28` (:54), `D1` (:70), `J8` (:143). The rest of the table is described by its row text.
- **Failure conditions and returns:**
  - `startRow` (:456-480) returns `{ row: 'R29', error: invoke_denied }` (:457), `{ row: 'R8', refusal: needs_local_driver }` (:459), `{ row: 'R25', error: unattended_denied }` (:461), `{ row: 'R9', refusal: confirm_needed }` (:463-471, with `outOfRange` at :468), or `{ row: 'R10', start }` (:473-479).
  - The `Refusal` union (:252-270) lists the codes a skill call can return: `needs_local_driver`, `confirm_needed`, `not_skill_run`, `tool_needed`, `not_owner`, `run_not_found`, `orchestrator_active`, `choice_pending`, `unknown_choice`, `unknown_offer`, `unknown_attempt`, `not_dispatched`, `driver_running`.
  - `describeRow` (:423-453) returns the background verdict with `on: HOST_BACKGROUND` for an AI-free attended start (:434-437); `denied` for an unattended run that needs a person (:432) or has an undeliverable run (:428); `local` (:425, :430); `background` on an app's driver (:440-443); `tool` (:446); `unattended` (:448); `ask` (:450); `start` (:452).
- **Config and constants:** `HOST_BACKGROUND` (:276) is the built-in `host` driver's name and step text.
- **State paths:** none. Each row's `effects` text names the writes that `tick.ts` applies.
- **Callers:**
  - `judgedBy` (:211-226; `here` or `session` judging gives its tool, `none` and `elsewhere` give undefined): `src/workflow/drivers/skill/preflight.ts:333`, `src/workflow/drivers/skill/skill-driver.ts:540`, `:559`.
  - `startRow`: `src/workflow/drivers/skill/skill-driver.ts:561`.
  - `readiedRow`: `src/workflow/drivers/skill/tick.ts:412`, `:426`.
  - `callRow`: `src/workflow/drivers/skill/tick.ts:461`.
  - `tickRow`: `src/workflow/drivers/skill/tick.ts:278`.
  - `scoringTickRow`: `src/workflow/drivers/skill/tick.ts:163`. `scoredRow`: `src/workflow/drivers/skill/tick.ts:176`.
  - `chooseRow`: `src/workflow/drivers/skill/tick.ts:570`.
  - `HOST_BACKGROUND`: used only at `src/workflow/drivers/skill/transitions.ts:437`.
  - `TRANSITIONS`: used only inside the file (`RowId`, :154).
- **Read in the final pass:** `transitions.ts` 1-60 (the imports, `TransitionRow`, and the full text of rows R1 to R26 and R31), 157-300 (`ReadLease`, `EngineReply`, `RespondReply`, `ReportReply`, `DescribeInput`, `judgedBy`, `StartInput`, `Effect`, `Refusal`, `HOST_BACKGROUND`, `DescribeVerdict`), 341-422 (`withEvent`, `withAttempt`, `baseOf`, `stopReason`, `released`, `reportedByAgent`, `waitsForAgent`, `shownTo`, `openAttempt`, `unseenEvents`), 486-600 (`sessionHostOf`, `readiedRow`, `unreadBeforeClaimRow`, `unattendedRow`, `invokeRow`, `callRow`), and 1372-1418 (`takenOver`, `placingRow`). For the rest, the row table was read as id, state and input only for rows 61-153, and each row function from 600 to 1371 was read through its `return` lines and refusal codes (`awk` over `row:` and `code:`). Not read: `TransitionRow` guard and action text for rows 61-153; the turn and answer types at `:301-340`; `describeRow` (`:423`) and `startRow` (`:456`) bodies; and the bodies of the row functions from `:601` to `:1371` beyond their return lines. The rows' effects are described by the table and by `tick.ts`.

## drivers/skill/turn.ts

Role: what the skill driver prints: a describe reply, a turn, or an error that names the literal to run instead.

Exports (selection): `DescribedInput` (:21), `DescribeAsk` (:24), `DispatchAction` (:53), `PlaceAction` (:85), `StopAction` (:100), `GateAction` (:115), `PersonAction` (:127), `HandoffAction` (:142), `OfferedAction` (:155), `Action` (:163), `RunningEntry` (:179), `Waiting` (:191), `Turn` (:198), `SkillError` (:217), `errorOf` (:230), `SkillAnswer` (:343), `scoringWaits` (:425), `turnOf` (:498).

- **Data read/written:** none.
- **Failure conditions and returns:** `errorOf` builds a `SkillError` for an `Answer`, naming the literal to run next (:230). `turnOf` builds a `Turn` from `SkillState` and events (:498).
- **State paths:** none.
- **Callers:** `turnOf`: `src/workflow/drivers/skill/tick.ts:483`. `errorOf`: `src/workflow/drivers/skill/tick.ts:322`, `:372`, `:404`.

## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- refuse (src/workflow-commands.ts:298) calls writeEnvelope (src/workflow-commands.ts:58), which writes the JSON envelope to process.stdout and sets process.exitCode to 1 for an error.
- `settledRunError` at src/workflow/run-controls.ts:91 returns error code `run_settled` with the text `Run <id> already settled with outcome <status>`, and it is called from src/workflow/run-controls.ts:219, 229, 298 and 308.
- `workflowControl(runId, operation)` is defined at src/workflow-commands.ts:1267, and the answer path calls `respondToHitl` inside its callback at src/workflow-commands.ts:1337 (the enclosing answer command's name was not read); other callers of `respondToHitl` are src/dashboard/workflow-runs.ts:614, src/workflow/protocol.ts:765 and 776, and src/workflow/drivers/local/local-driver.ts:1795.
- `retryRefusal(run, step, retention, now)` is defined at src/workflow/run-controls.ts:706 and returns an error envelope (`run_expired` past workflows.retention, `not_retryable` for an isolated run, and others) or undefined; it is called by `prepareRetry` (src/workflow/run-controls.ts:818) and by `retryStep` (src/workflow/run-controls.ts:873, exported at 851).
- The local driver obtains leases through `leaseNext` (src/workflow/engine.ts:2367) inside the `ask` closure at src/workflow/drivers/local/local-driver.ts:1336 in `driveRun` (src/workflow/drivers/local/local-driver.ts:682); it imports from engine.js and protocol.js, not from src/workflow-commands.ts, so it does not pass through the CLI `workflowNext` (src/workflow-commands.ts:1150).
- The CLI `teamai benchmark report` (src/index.ts:1042) calls `benchmarkReport` (src/workflow-commands.ts:2013), which calls `reportBenchmark` (src/benchmark/report.ts:49); inside it the order is: find the attempt run, validate COMPARE, require `run.finalizing`, `planOfRun`, `TrialVerdicts.of`, write the record file via a `.tmp` file then rename, `queueBenchmarkRecord`, `publishPendingRecords`, build the text, and run `regressionAgainstPublished` only when COMPARE is 'true'.
- Refusal code isolated_run at src/workflow/handoff.ts:311 reads: Run <id> has a step in the team workspace, whose clone is on this machine only, so it cannot be published. Start the workflow again on the other machine.
- respondToHitl (src/workflow/run-controls.ts:217) stores the optional note as HitlAnswer.note (run-controls.ts:259-262), and it is called from src/workflow-commands.ts:1337.

## Workflow run publish rules (gap closure, 2026-12-04)

### 1. Entry points

- `workflow publish <run>` is registered at `src/index.ts:972-976`. Its action imports and calls `workflowPublish` (`src/workflow-commands.ts:1414`), with `--sessions` passed through as `options.sessions`.
- `workflowPublish` refuses nested calls, reads the run config, then calls `publishRun(loaded.config, run.data, { checkout: process.cwd(), sessions: ... })` inside `whileNoDriverHere` at `src/workflow-commands.ts:1437`. A driver of the same run on this machine blocks the publish.
- `publishRun` is defined at `src/workflow/handoff.ts:266`. It calls `offerRun` (`handoff.ts:282`), which closes this machine's held places through `closedForOffer` first. If a place cannot close, nothing is published and the result is `place_kept`.
- `offerRun` calls `publishSnapshot` (`handoff.ts:320`) when the run is closed. That function is the one that builds and writes the snapshot.
- `publishRunEnd` (`handoff.ts:800`) is the second caller of `publishSnapshot` (`handoff.ts:804`). Callers of `publishRunEnd` are `src/workflow/run-controls.ts:80`, `src/workflow/leftovers.ts:693`, and `src/workflow/engine.ts:2820`. It republishes how a run ended after the first publish, and only when `publication` is already set and the run is not `running` (`handoff.ts:802-803`).
- In `publishSnapshot`, the body is built with `projectRun(stored, secrets)` at `handoff.ts:327`. Secrets come from `knownSecrets` (`handoff.ts:326`), which is `resolveWorkflowEnv(...).secrets` (`src/env-resolution.ts:405-407`). The secrets include the team-declared and personal secrets merged at `src/env-resolution.ts:507`.
- Before the write, `publishSnapshot` drains queued run records with `publishPendingRecords` (`handoff.ts:352`). A pending record refuses the publish (`recordsPending`).
- The write is `writeSnapshot` (`handoff.ts:490`), which writes `workflows/runs/<id>/state.json` (`src/workflow/snapshot.ts:151-155`). The decision is made in `decidePublish` (`handoff.ts:650`), which calls `projectRun` again at `handoff.ts:654`.
- The end-of-run record is a separate file, `workflows/runs/<id>.json` (`src/workflow/records.ts:139-144`). It is queued by `queueRunRecord` (`records.ts:355`), which returns without queuing when `run.definition.private` is set (`records.ts:355-363`).

### 2. Which run and step fields are published, dropped, or rewritten

- The rule tables are `RUN_RULES` (`src/workflow/snapshot.ts:270`), `STEP_RULES` (`:279`), `PASS_RULES` (`:289`), `ARCHIVED_RULES` (`:297`), `PRIVATE_STEP_RULES` (`:301`), `PRIVATE_PASS_RULES` (`:302`), `PRIVATE_ARCHIVED_RULES` (`:303`), `ANSWER_RULES` (`:305`), `PRIVATE_ANSWER_RULES` (`:310`), `FAILURE_RULES` (`:313`), `LEASE_RULES` (`:316`), `COPY_RULES` (`:320`), and `FINALIZING_RULES` (`:322`). Each is a map of `publish`, `drop`, or `rewrite`.
- The rule tables are typed with `satisfies FieldRules<...>` (`snapshot.ts:260-265`). Every key of `RunState`, `StepState`, `StepPass`, `StepLease`, and the other types must be listed, or the code does not compile. The comment at `snapshot.ts:260-264` says this is so a new field must be classified before it can leave the machine.
- `handed()` (`snapshot.ts:384-398`) copies only fields marked `publish` and whose value is not undefined. Fields marked `rewrite` are replaced by the output of a handler in `RUN_REWRITES` (`:359`), `STEP_REWRITES` (`:346`), `PASS_REWRITES`, and the other rewrite tables.
- Run-level fields dropped: `driver`, `takesWhole`, `isLeasedUnderLock`, `nestedIn`, `partOf`, `folder`, `folders`, `admitted`, `endRecordQueued`, `checkout`, `driveOptions`, `stoppedAttempts`, `publication`, `leftovers` (`snapshot.ts:270-277`).
- Run-level fields rewritten: `id` (the header names the run), `definition` (replaced by `definitionHash`), `workflows` (dropped), `steps`, `archive`, `copies`, `failure`, `finalizing`, `settledAttempts` (dropped), `settledCount`, `cancelledAttempts` (`snapshot.ts:359-381`).
- Run-level fields published as-is: `name`, `alias`, `revision`, `status`, `end`, `timeout`, `inputs`, `sourceHash`, `teamRevision`, `teamPin`, `runMode`, `origin`, `startedBy`, `awaits`, `round`, `base`, `deliveries`, `creating`, `sessionContinuations`, `releasedTokens`, `createdAt`, `limitsFrom`, `updatedAt`, `retainedUntil` (`snapshot.ts:270-277`).
- Step fields dropped: `message`, `progress` (`snapshot.ts:279-287`). Pass fields dropped: `message`, `progress` (`:289-296`).
- Step fields published, including outputs and results: `outputs`, `results`, `pr`, `end`, `item`, `inputs`, `changes`, `read`, `tokens`, `cost`, `session`, `model`, `tool`, `agent`, `delivery`, `runtime` (`snapshot.ts:279-287`). Pass fields match (`:289-296`).
- Private steps: a step of a private workflow (`privateSteps`, `src/workflow/scope.ts:172-184`) has `item`, `inputs`, `outputs`, and `results` dropped (`snapshot.ts:301`). Its passes drop `outputs` and `results` (`:302`), and its archived passes drop `item`, `outputs`, and `results` (`:303`). A private step's HITL answer drops `note` (`:310`).
- The private-step rule is chosen per step inside `RUN_REWRITES.steps` and `archive` (`snapshot.ts:359-380`), using `privateSteps(run)`.
- Lease fields: `attempt` and `revision` are published. `driver` is rewritten to `driverKind` (`snapshot.ts:316` with the rewrite at `LEASE_REWRITES`). `session`, `unenforced`, `expiresAt`, `leasedAt`, `runMode`, `runtime`, `limits`, and `confined` are dropped (`snapshot.ts:316`).
- Copies (workspace branches): `commit` and `from` are published. `owner`, `used`, `kind`, and `base` are dropped (`snapshot.ts:320`).
- Failure messages: `FAILURE_RULES` sets `message` to `rewrite` (`snapshot.ts:313`). The handler (`FAILURE_REWRITES`, `snapshot.ts:324`) replaces it with the fixed text "The details stay on the machine that ran this step." (`snapshot.ts:254`). Failure codes are published.
- Handoff header: `repository` (the `host/owner/repo` of the business checkout) and `offered.at` are published beside the state (`snapshot.ts:113-116`, `handoff.ts:736` onward). The owner id and team username are published in `OwnerSchema` (`snapshot.ts:26`).
- End-of-run records (`workflows/runs/<id>.json`): `buildEndRecord` states in a comment that "Message, outputs, results, and session ids never cross" (`src/workflow/records.ts:228-229`). The driver workspace and hostname are not published (`records.ts:67-69` comment). I did not verify each `StepEntry` field against that comment.
- Session transcripts are a separate path. `shareSessions` (`handoff.ts:440`) archives them through `archiveSessions` with `knownSecrets` and `rewriteLocalPaths: true` (`src/session-flow/archive.ts:169`). Local paths are rewritten there (`src/session-flow/agent-session.ts:470`). This is not applied to run state.

### 3. Secret and absolute-path checks before publish

- Secrets are masked by `redact` (`packages/shared/src/redact.ts`, `redact()` with the secret patterns and the `envSecrets` values). `redact` masks the value, but publish does not write a masked value. It refuses instead: `firstUnpublishable` (`src/workflow/snapshot.ts:496`) returns `secret_detected`, which names the field and the secret label, never the value (`snapshot.ts:505-511`). The run stays on this machine.
- Absolute paths are checked by `holdsLocalPath` (`src/workflow/snapshot.ts:440-441`), using these patterns:
  - `ROOTED_PATH` (`snapshot.ts:431`): a Windows drive path, a UNC path, `~/` or `~\`, or `file://`.
  - `SLASH_PATH` (`snapshot.ts:434`): a POSIX absolute path. It counts only when its first directory exists on the machine that publishes. The check is `fs.existsSync(path.join('/', first))` (`snapshot.ts:441`). So `/Users/...` is caught on a Mac, but on a host without a `/Users` directory the same string passes. `/api/v1` is not caught on any host because `/api` does not exist.
- `firstUnfit` (`snapshot.ts:457`) walks every key and string of a value and returns the first secret or path hit. `firstUnpublishable` (`snapshot.ts:496`) runs it over the projected body, so dropped and rewritten fields are not checked. It is called from `projectRun` (`snapshot.ts:404-411`), which is used by `publishSnapshot` (`handoff.ts:327`) and `decidePublish` (`handoff.ts:654`).
- A path refusal is `local_path_detected` (`snapshot.ts:514-517`). Its message tells the member to continue on this machine or to restart with repository-relative paths.
- The same `firstUnfit` is reused for fleet records (`src/workflow/fleet/record.ts:351-370`).
- Run records (`queueRunRecord` and `enqueueRecord`, `records.ts:355`, `:479-485`) and benchmark records (`queueBenchmarkRecord`, `records.ts:438-445`) pass through `redactJson` only. That masks known secret values and no shape patterns (`packages/shared/src/redact.ts:197-206`). They have no path check. `records.ts` does not import `firstUnfit`.

## Verified names (gap closure, round 2)

- The StepEntry literal at src/workflow/records.ts:243-253 sets only step, answer (choice, channel, agent), pass, agent, tool, model, outcome, tokens, unenforced, runMode and outcomes, and AgentObservation (src/agent-observation.ts:61-73) has no message, output, result or session-id field, so the comment at src/workflow/records.ts:228-229 holds.
- An unchanged publish writes no snapshot: publishRun returns 'unchanged' without a write at src/workflow/handoff.ts:343-345 when origin already holds the run, and decideLocked returns it at handoff.ts:675-679, where the local publication record is rewritten only when a pending write is set.
- Every run publish goes through publishSnapshot (src/workflow/handoff.ts:320), reached from offerRun (handoff.ts:289) and publishRunEnd (handoff.ts:804), and it calls projectRun at handoff.ts:327 before writing; closedForOffer (src/workflow/runtimes/cancelled.ts:313) only returns a reason that decides whether the publish proceeds (handoff.ts:287).
