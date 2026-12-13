# Completion log: final pass on docs 33 and 35

Commit read: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read, grep and sed only. No repository file, `~/.teamai` or team repo was written, and nothing was committed or pushed. Only `33_Module_Detail_Root_B.md`, `35_Module_Detail_Workflow_Core.md` and this log were changed. Backups taken before the edits were deleted after the check below.

Each edit replaced one partial bullet, located by a unique prefix with an assertion that it matched once. Citations below are the ranges that were read with Read or sed in this pass.

## Document 33 (`33_Module_Detail_Root_B.md`): completed

- `init.ts`: config-file helpers (`src/init.ts:27-200`), helpers between `:260` and `:1560` (role selection, provider and repo resolution, scope context, the self-mode gitignore migration, and the self-mode agent prompt), `reconcileHooksForInit` (`:1196-1240`), `runInitScript` (`:1242-1257`), and the Step 3 clone internals (`:2276-2587`).
- `pull.ts`: Step 2 body (`:2561-2907`), the learnings sync opening (`:2104-2140`), Steps 3.5 to 4.7 (`:3066-3137`), Step 4b and the revision save (`:3140-3240`), and `refreshTeamRepo` with its helpers (`:124-358`).
- `local-agent.ts`: `reportAndSyncLocalAgent` and `syncLocalAgent` (`:6479-6612`), `pullLocalAgentForCwd` (`:7198-7206`), `bindCurrentProject` (`:7685-7721`), the `reconcile*Models` functions (`:9092-9186`), `checkModels` (`:7782-7798`), and `commitWrites` (`:7880-7902`).
- `mcp-reconcile.ts`: `buildDesiredMcpContext` (`:1353-1366`), `desiredMcpForTarget` skip reasons (`:1392-1420`), `claimedByOtherTools` (`:1524-1535`), `judgeTeamaiOnlyMcpConfigs` (`:1953-2000`), `protectLocalAgentMcpConfigs` (`:3121-3138`), `localAgentCredentialFiles` (`:3073-3110`), and `removeLocalScopeMcpServers` with its locked body (`:4613-4657`).
- `push.ts`: `push(options)` (`:1266-1456`), the lock and exit paths, `pushCore` at the cited points (`:1704-1790`, `:1850-1912`, `:2012-2036`, `:2080-2102`, `:2538-2546`, `:2940-3045`), and the helpers `filterExistingTopLevelPaths` (`:66-87`), `warnKeptCopiesTheTeamChanged` (`:387-400`) and `createPrWithFallback` (`:436-470`).
- Header: the coverage sentence now points to this log.

Doc 33 items still open:

- `init.ts`: `initSelfMode` body beyond its writes (`:1565-2047`), `guideWebCreation` (`:2048`), `isSelfModeTeam` (`:2065`), `initHttp` beyond its opening and cited writes, and the `readWorkspaceChildren`, `trustCodexForScope` and `provider` internals (other modules).
- `pull.ts`: the Step 1 and 1b bodies (`:1905-2320`) beyond cited lines, the Step 3 and 3b bodies (`:2908-3060`), and the helpers from `:359` to `:1865` beyond those cited (for example `cleanupTombstonedResources`, `resolvePullEnv`, `checkoutRecordEntry`, `teamDelivery`, `editDeliveryRecord`, `redeployAgentsWithChangedModels`).
- `local-agent.ts`: about 70 exports, including `reportAndSyncFromHook` (`:6813`), `describeLocalAgent` (`:7219`), `initLocalAgentHttp` (`:7006`), `prepareLocalAgentHttpEndpointReplacement` (`:7034`), `syncLocalAgentGitExclude` (`:4196`) and `scanDeliveredModels` (`:9261`).
- `mcp-reconcile.ts`: `judgeUnrecordedMcpEntry` beyond its opening (`:1560` onward), `judgeTeamaiOnlyMcpConfigs` from `:2000`, `desiredMcpForTarget` beyond its skip reasons, `protectProjectMcpConfigs` beyond `:3175`, `leaveLocalScope` (`:4579`), and `buildVarTable`.
- `push.ts`: `resolveNamespaceForNew` (`:294`), `placeNewResources` (`:856`), `pushGroup` (`:996`), `itemsChangedOnDefaultBranch` (`:1505`), `defaultBranchGuard` (`:1623`), and the other `pushCore` ranges.
- Carried over from `_review/completion-log-32-36.md`, not in this pass: `migrate.ts` (`readPartitionState`, `settleOrphanQueue`, `rebasePath`, `retireLegacy`, `drainLegacyQueue`, `mergeDirIntoPartition`, `verifyStaging`), and `openclaw-home.ts` (the packaged descriptor at `packages/tool-openclaw/src/definitions.ts`, read only at its comment).

## Document 35 (`35_Module_Detail_Workflow_Core.md`): completed

- `step-state.ts`: the `engine.ts` call lines for every imported name (`src/workflow/engine.ts:38-40` for the imports; calls at `:386` to `:3715`), read with grep and Read. Transition bodies read: `waitForAnswer` through `release` (`step-state.ts:349-384`), `lease` through `fail` (`:431-482`), `stopAttempt`, `timeOut`, `cancel` and `stopWhere` (`:504-520`, `:510`, `:519`, `:698`), and the state predicates `stopped`, `inProgress`, `cancellable` and `settled` (`:602-690`). Importer count: 36 non-test files; only `engine.ts` was read for its call lines.
- `confined-launch.ts`: the launcher package `@teamai/runtime-tools/confined` (`packages/runtime-tools/src/confined.ts`, `runConfined` at `:494-524`) and what it writes: the temporary directory `teamai-confined-*` (removed in `finally`), the Claude settings file, the OpenCode data and config, the Codex home `tool-home/codex/config.toml` under the attempt directory (`:320-323`), and the process-group record `group-<pid>.json` (`packages/shared/src/process-group.ts:342-345`, from `packages/runtime-tools/src/headless.ts:25`). The login lock question is answered: `holdLoginFrom` (`src/workflow/runtimes/login.ts:471`) takes the login lock `<teamai home>/logins/<tool>.lock` (`login.ts:80-82`, placed by `placeLock` at `:125`). It takes the release lock `<tool>-release.lock` (`login.ts:339-344`) only through `replaceOwnLock` (`:367-368`) when it swaps in its copied login. `releaseLogin` (`:358`) and `endLogin` (`:391`) also use it.
- `parse.ts`: every range of the file is now read. The previously unread ranges were `821-1159`, `1174-1299`, `1316-1383`, `1425-1636`, `1640-1849` and `1852-2282`, plus `1600-1610` (`isAdmittedRole`), which was checked last. Notes on what each range covers are in the section's final bullet.
- `transitions.ts`: partly read. Read: the imports and first rows (`:1-60`, rows R1 to R26 and R31 in full), the types and helpers (`:157-300`, `:341-422`), `readiedRow`, `unreadBeforeClaimRow`, `unattendedRow`, `invokeRow`, `callRow` (`:486-600`), and `takenOver` and `placingRow` (`:1382-1418`). Corrected earlier: `HOST_BACKGROUND` (`:276`) is used only at `transitions.ts:437`.
- Header: the coverage sentence and the note on the **[not verified]** markers are updated. No `[not verified]` marker remains in the body; the one remaining occurrence is the header sentence that describes the removal.

Doc 35 items still open:

- `transitions.ts`: the guard and action text of rows 61 to 153 (only id, state and input were read); the turn and answer types at `:301-340`; `describeRow` (`:423`) and `startRow` (`:456`) bodies; and the bodies of the row functions from `:601` to `:1371` beyond their `return` lines.
- `step-state.ts`: the call lines in the other 35 importers (not read).
- `store.ts`: `440-499` (run schema section) and `600-622` (end of `installOwner`), carried over from `_review/completion-log-35-b.md`.
- The two files `completion-log-35-a.md` could not identify, and the roughly seven unread lines the header names (for example `worktree.ts:715` and the `runtime-steps` caller text).
- `conformance/run.ts`, which doc 36 reads only at its opening, is outside this pass.

## Totals

- Document 33: the five named partial items (`init.ts` helpers, `pull.ts` step bodies, `local-agent.ts`, `mcp-reconcile.ts`, `push.ts` remainders) are read to the ranges listed above. Partial coverage remains and is listed.
- Document 35: `step-state.ts` and `confined-launch.ts` are resolved; `parse.ts` is fully read; `transitions.ts` is partly read. Partial coverage remains and is listed.
