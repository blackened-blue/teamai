# Completion log: module detail documents 32 to 36

Commit read: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only. No repository file, `~/.teamai` or team repo was written.

Every citation added in this pass was checked with Read, except where a line is named as found by grep only. A file is **completed** when every open partial note in its section was resolved. A file is **partial** when at least one note remains.

Totals: 36 files completed, 48 still partial (84 sections had open notes).

## 32_Module_Detail_Root_A.md: all 16 flagged sections completed

| Source file | Ranges read and added |
|---|---|
| utils/fs.ts (via agent-skills.ts) | `readFileSafe` 198-204, `readFileIfExists` 206-216 |
| agent-skills.ts | error folding, see above |
| bin.ts | tsup.config.ts 50-56 (entry `index: src/bin.ts`), bin.ts 33 |
| bootstrap.ts | 286-299 (state write and catch), types.ts 4014-4016, config.ts 1035-1050 |
| bridged-team-hooks.ts | 95-128 (team-hook dir and file, read and validate), types.ts 1975-1977 |
| builtin-agents.ts | pull.ts 2401-2404, 3113-3116 (callers) |
| cache-cmd.ts | 50-61 (`parseGcOption`), utils/cache-index.ts 12-13, 96-98, 434-463 |
| claude-hook-host.ts / hooks.ts | claude-hook-host.ts 155-179; hooks.ts 49-50, 68-70, 1246-1251 (callers) |
| code-knowledge-recall.ts | 400-411 (call site), 416, 520-555 (`loadPagesRecursive`) |
| codebase-extract.ts | 890-896 (`indicesDir`), wiki-engine/code-knowledge/code-incremental.ts 122-162 (cache files; catch branches) |
| codebase-wiki-lint.ts / codebase-cmd.ts | codebase-cmd.ts 299-312 (`lintTeamwiki` and report print) |
| codex-trust.ts | 503-513, 586-601, 714-731; hooks.ts 5078-5091 (`readCodexHookTrustForScope`) |
| config.ts | 1035-1050 (`loadStateForScope`, `saveStateForScope`); doctor.ts 786-792; source.ts 6-8; init.ts 6-9 (loader callers) |
| contribute-check.ts | 110-116, 208-214, 250-299 (sweep), types.ts 2008-2011 (state and swept folders) |
| dashboard.ts | 1028-1039 (`server.listen` on 127.0.0.1) |
| digest-failures.ts | whole file, 1-76 (read, print, exit codes) |
| dsh-hooks.ts / uninstall.ts | uninstall.ts 579-585 (`isDshHooksMounted` caller) |

Open after this pass: none in this document. The header states the pass.

Known issue left as is: a stray `</content>` line sits at about line 190, between the `cli` and `bin.ts` sections. Not part of the coverage work.

## 33_Module_Detail_Root_B.md: 5 completed, 8 partial

Completed:
- instruction-targets.ts: `resolveInstructionTargets` 422-478, `instructionHookChannelInstallable` 342-358.
- known-agents.ts: `seedSelfModeToolDirs` 187-209, `detectHomeInstalledAgents` 328-358, `getEffectiveAgents` 360-386.
- launch-registry.ts: session-flow caller 116-124.
- locate.ts: `locate` 357-389 (memo, `locateOn`, `keptInside`, `resolvedPathOn`).
- mcp-cmd.ts: `mcpRemove` 190-213.

Partial (ranges read, and what remains):
- init.ts: read 595-626 (`resolveActiveProjects`), 727-766 (`resolveInitScope`), 2073-2139 (`init` through Step 0). Not read: init steps after Step 0 (2125 onward), `initSelfMode`, `initHttp`, the rest of the file (3,072 lines).
- migrate.ts: read 388-571 (`runMigration`, dry-run and normal move), 201-213 (cited earlier). Not read: `planMigration` body beyond cited lines, `queueKeptInCheckout`, `maybeMigrate`, `retireSupersededInstall`, `migrateSelfA1`, the rest of the file (1,228 lines).
- openclaw-home.ts: `toolHome` chain read in tool-home.ts 282-284, 342-350, 430-432. Not read: the OpenClaw variable names in the shipped descriptor.
- opencode-version.ts: `ASSUMED_OPENCODE_MAJOR = 2` read at packages/tool-core/src/launch.ts 26-29. Not read: the probe's time limit in `probeBinary` (packages/shared/src/exec.ts, after line 122).
- pull.ts: read 1057-1106 (`checkoutKey`, `liveCheckoutRecords`), 1905-1907, 2320-2322, 2561-2563, 2908-2910, 3066-3068, 3077-3078, 3113-3116, 3140-3142, 3303-3307, 3777-3796, 3309-3333 (Step 6). Not read: bodies of Steps 1 to 6 and the helper functions; the rest of the 5,245-line file.
- local-agent.ts (9,361 lines), mcp-reconcile.ts (5,048 lines), push.ts (3,124 lines): not addressed in this pass. Remaining: whole files beyond the sections cited.

## 34_Module_Detail_Root_C.md: 7 completed, 0 partial

Caller lines were located by grep and then checked with Read:
- review-cmd.ts: `src/index.ts:2176-2179` calls `reviewCmd`.
- skill-command.ts: no production caller. A repository-wide search for `executeSkillCommand` finds only the definition (skill-command.ts:248) and the test import (`src/__tests__/skill-command.test.ts:6`). local-agent.ts:305 has its own `skill_slug` field and does not import the module. This is a finding, not only a coverage fix.
- skill-recommend.ts: `src/pull.ts:3311`, `3331-3333`.
- source.ts: `src/index.ts:686-687`, `695-697`.
- stats.ts: `src/stats.ts:258-261` (`showStats`), `src/index.ts:1380-1387`, `src/team-push.ts:1210-1213`.
- todowrite-hint.ts: correction. The earlier text named `src/hook-handlers.ts` as the caller. The real caller of `todoWriteHint` is `src/index.ts:1660-1663`. The hook handler imports only `shouldSkipTodoWriteHint` and `buildHintMessage` (`src/hook-handlers.ts:961-976`).
- webhook.ts: `sendWebhookEvent` (`src/hook-handlers.ts:1301-1328`), called from `src/hook-handlers.ts:596-598` and `src/hook-handlers.ts:1338-1342`.

## 35_Module_Detail_Workflow_Core.md: 7 completed, 32 partial

Completed:
- attempt-result.ts: `removeLeft` caller, attempt.ts 1229-1231.
- confined-step.ts: callers in skill-runner.ts 473-475 and local-driver.ts 1608-1610.
- limits.ts: `idleLimit` 327-339; `timeOut` caller 198-199.
- retention.ts: `ownRunSweptAt` caller, dashboard/workflow-runs.ts 489-490.
- part-of-step.ts: `isPartOf` caller, run-controls.ts 383-384.
- worktree.ts: `ensureWorktree` caller, place/created.ts 60-61.
- drivers/local/local-driver.ts: `needsSandbox`, 1751-1756.

Resolved inside partial sections (the section still has an open item):
- records.ts: queue removal, records.ts 521-539 and 673-676 (`dequeue`). Open: `runRecordStates` callers.
- expression.ts: `parseExpression` catch, 679-690. Open: callers.
- describe.ts: `describeWorkflow` caller protocol.ts 664. Open: other callers.
- confined-place.ts: `decideConfined` caller engine.ts 1952; `checkConfinedDir` at 197-199. Open: confined-step.ts callers.
- workspace.ts: `branchName` 103-110 read. Open: the format tail beyond 110, `deliveryProblem` and `planWorkspace` callers.
- child-brief.ts: result path at 136 (`attemptResultPath`). Open: the literal path.
- journal.ts: caller skill-driver.ts 470; lock at 168. Open: the `busy` branch.
- session-host-profiles.ts: `sessionToolJudge` caller tick.ts 593. Open: the registry call inside `sessionOffers`.
- skill-driver.ts: `parseSkillCall` 379, 386-388. Open: `parseInputsFlag` body (309-343), `parseSkillResume` (344), the rest of `parseSkillCall`.
- step-state.ts, run-location.ts: callers added. Open: other callers.

Still partial, with open notes (no change beyond the header): confined-launch.ts (state paths; `confinedOffers` callers), fan-out.ts, handoff.ts (`publishRun` caller, workspace file 1437 seen by grep only), lease-wire.ts, loop.ts, output.ts, parse-context.ts, parse-hitl.ts, parse-roles.ts, parse.ts (callers), protocol.ts (`inProcessClient` callers), reads.ts, requirements.ts, scope.ts, store.ts (`isRunHere` callers), template.ts, whole-workflow.ts, preflight.ts, transitions.ts (callers).

Large files (`engine.ts`, `parse.ts`, `worktree.ts`, `handoff.ts`, `protocol.ts`, `workspace.ts`, `local-driver.ts`, `transitions.ts`) are still read by their exports and states, not line by line. The header says so.

## 36_Module_Detail_Workflow_Runtime.md: 1 completed, 8 partial

Completed:
- runtimes/host.ts: `answerCallTool` 58-65 read; use site local-driver.ts 1327-1331 (only when a usage limit is held).

Partial:
- runtimes/sandbox-profiles.ts: `pinSandboxProfile` 227-245 read. Open: `pinFolder` and `folderRevision` bodies; `sources.ts:386` caller seen by grep only.
- runtimes/sources.ts: `openRuntime` body. Open.
- steps/runtime-steps.ts: `runtimeLauncher` 251-270 read. Open: `runtimePrompter` (339).
- place/team.ts: `finishTeamClone` 252-281 read. Open: the push after 281, which the index claim depends on.
- place/created.ts and utils/branch-worktree.ts: a same-named `openWorktree` in branch-worktree.ts is found by grep only. Open.
- place/adopted.ts: the claim that it never creates or removes a worktree is not confirmed. Open.
- conformance/confined.ts and conformance/primitives.ts: table-use search. Open (unchanged).
