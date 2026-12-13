# Completion log: module detail documents 32, 33, 34 and 36

Commit read: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read, sed, grep and awk only. No repository file, `~/.teamai` or team repo was written. Only the four knowledge documents below and this log were changed.

## 32_Module_Detail_Root_A.md: completed

No open partial note was in the document. The earlier completion log (`completion-log-32-36.md`) already closed all 16 flagged sections.

Change in this pass: the header coverage sentence now states that coverage is per cited range. It names the largest unread files: `doctor-delivery.ts` (3,218 lines), `dashboard-collector.ts` (2,830), `config.ts` (1,557), `codebase-extract.ts` (1,367), `doctor.ts` (1,345), `deep-enrich.ts` (1,337) and `dashboard.ts` (1,065).

Known issue, not changed: a stray `</content>` line remains near line 190.

## 33_Module_Detail_Root_B.md: partial

Ranges added (each with file:line in the document):

- `init.ts`: Steps 0.5 to 7.5 of `init` (`src/init.ts:2180`-`3052`), `initHttp` (`src/init.ts:936`-`1162`, writes, exits and hook reconcile), `initSelfMode` (`src/init.ts:1565`-`1994`, writes, commit without push, reports-branch member write and warning).
- `migrate.ts`: `planMigration` returns and modes (`src/migrate.ts:249`-`312`), `maybeMigrate` (`src/migrate.ts:578`), `queueKeptInCheckout` (`src/migrate.ts:618`-`679`), `retireSupersededInstall` (`src/migrate.ts:837`-`870`), `migrateSelfA1` (`src/migrate.ts:926`-`972`).
- `openclaw-home.ts`: variable names for the `openclaw-state` home kind (`src/tool-registry.ts:142-143`).
- `opencode-version.ts`: probe time limit `timeoutMs: 5_000` (`packages/shared/src/exec.ts:108`) and `probeVersion` scratch folders (`packages/shared/src/exec.ts:122-147`).
- `pull.ts`: Step 1 and the settle of placement records (`src/pull.ts:1905-1977`), exit code (`src/pull.ts:1936`), `rootsSeeded` (`src/pull.ts:2306-2316`), docs-failure revision reset (`src/pull.ts:2734-2742`), Step 3 cleanup (`src/pull.ts:2908-2922`), final state save (`src/pull.ts:3296-3300`), Step 5 and 6 markers (`src/pull.ts:3303-3307`).
- `local-agent.ts`: `writeTokenFile` (`src/local-agent.ts:6854-6856`), `teardownLocalAgentPlugins` (`src/local-agent.ts:7320-7327`), `removeAllAgentHooks` (`src/local-agent.ts:7339-7356`), `removeLocalAgentHttp` (`src/local-agent.ts:7364-7367`), `shutdownLocalAgentHttp` (`src/local-agent.ts:7383-7396`).
- `mcp-reconcile.ts`: `saveMcpManifest` lock and timeout (`src/mcp-reconcile.ts:1745-1812`), `noteManagedMcpHome` (`src/mcp-reconcile.ts:2782-2809`), `writeMcpJson` and `restoreMcpDoc` (`src/mcp-reconcile.ts:1155-1203`).
- `push.ts`: sync lock paths and release (`src/push.ts:1362-1446`), exit codes (`src/push.ts:755`-`1345`), writes and state saves (`src/push.ts:1406`, `1740`, `1890`, `2025`, `2089`).

Ranges still unread:

- `init.ts`: helpers between `src/init.ts:260` and `src/init.ts:1560` beyond the cited entries, `reconcileHooksForInit` body (`src/init.ts:1196`), `runInitScript` (`src/init.ts:1242`), and the Step 3 clone internals (`src/init.ts:2276`-`2587`).
- `migrate.ts`: `readPartitionState` (`src/migrate.ts:344`), `settleOrphanQueue` body (`src/migrate.ts:594`), `rebasePath` (`src/migrate.ts:749`), `retireLegacy` (`src/migrate.ts:790`), `drainLegacyQueue` (`src/migrate.ts:1072`), `mergeDirIntoPartition` (`src/migrate.ts:1150`), `verifyStaging` (`src/migrate.ts:1184`), and the rest of the 1,228-line file.
- `pull.ts`: bodies of Steps 2 (`src/pull.ts:2561`), 3.5 (`src/pull.ts:3066`), 4 to 4.7 (`src/pull.ts:3078-3140`) and 4b; helpers from `src/pull.ts:124` to `src/pull.ts:1865` beyond those cited; and the rest of the 5,245-line file.
- `local-agent.ts`: the other roughly 70 exports, including `reportAndSyncLocalAgent` (`src/local-agent.ts:6479`), `bindCurrentProject` (`src/local-agent.ts:7685`) and the `reconcile*Models` functions (`src/local-agent.ts:9092-9186`), and the rest of the 9,361-line file.
- `mcp-reconcile.ts`: bodies of `buildDesiredMcpContext` (`src/mcp-reconcile.ts:1353`), `claimedByOtherTools` (`src/mcp-reconcile.ts:1524`), `judgeTeamaiOnlyMcpConfigs` (`src/mcp-reconcile.ts:1953`), `protectLocalAgentMcpConfigs` (`src/mcp-reconcile.ts:3121`), `removeLocalScopeMcpServers` (`src/mcp-reconcile.ts:4613`), and the rest of the 5,048-line file.
- `push.ts`: body of `push(options)` (`src/push.ts:1266`) beyond the cited lines, helpers between `src/push.ts:66` and `src/push.ts:2316` that the grep did not show, and the rest of the 3,124-line file.
- `openclaw-home.ts`: the packaged descriptor (`packages/tool-openclaw/src/definitions.ts`) was not read beyond its comment at line 11.

## 34_Module_Detail_Root_C.md: completed

No open partial note was in the document. The earlier completion log recorded 7 callers as completed and no partial sections.

Change in this pass: the header coverage sentence now states that coverage is per cited line. It names the largest files not read end to end: `uninstall.ts` (4,572 lines), `types.ts` (4,364), `workflow-commands.ts` (2,210), `review-branch.ts` (1,983), `source.ts` (1,979), `update.ts` (1,583), `recall.ts` (1,575) and `team-push.ts` (1,356).

Caller lines checked in this pass: `src/index.ts:2178-2179` calls `reviewCmd`, which the document already cites. The completion log's range `2176-2179` is a wider window around the same call.

## 36_Module_Detail_Workflow_Runtime.md: completed

Every open item from the earlier pass was read. Facts are in each file's section.

Ranges added:

- `runtimes/sandbox-profiles.ts`: `pinSandboxProfile` (`sandbox-profiles.ts:227-245`), `pinFolder` (`src/workflow/runtimes/locate.ts:459-486`, copy under the data home, orphan removal, refusals), `folderRevision` (`src/workflow/runtimes/resource-folder.ts:47-60`), and the caller at `sources.ts:386-390`.
- `runtimes/sources.ts`: `openRuntime` body (`sources.ts:336-527`), including the stop recover path and the refusals after `init`.
- `steps/runtime-steps.ts`: `runtimeLauncher` (`runtime-steps.ts:251-270`) and `runtimePrompter` (`runtime-steps.ts:339-494`), including the prompt lease, limits, timers, result write and stop mapping.
- `place/team.ts`: `finishTeamClone` through the push (`team.ts:252-300`), including `--force-with-lease` against `found` (`team.ts:286`) and the `ls-remote` check (`team.ts:289`). The index claim that the push happens only while origin holds the branch is confirmed.
- `place/adopted.ts`: the claim that it never creates or removes a worktree is confirmed (no `git worktree add` or `remove` call; `adopted.ts:129`, `adopted.ts:132`, `worktree.ts:1035-1045`).
- `place/created.ts` and `src/utils/branch-worktree.ts`: the `openWorktree` in `branch-worktree.ts:240` is not exported, and is reached through `ensureWorktree` (`branch-worktree.ts:230`) and two calls in that file.
- `conformance/confined.ts` and `conformance/primitives.ts`: consumers are `conformance/run.ts` (`run.ts:7`, `run.ts:8`, `run.ts:959`, `run.ts:961`), which the two workflow-conformance test files import (`src/__tests__/workflow-conformance.test.ts:8`, `src/__tests__/e2e/workflow-conformance.test.ts:9`).
- `runtimes/host.ts`: `answerCallTool` was already in the section; the unverified list entry was removed.

Ranges still unread: none listed in the earlier pass. The header states that files over about 1,000 lines (`fleet/member.ts`, `runtimes/attempt.ts`, `place/place.ts`, `fleet/owner.ts`) are covered by their exports and states, not line by line. `conformance/run.ts` remains read only at its table opening and one scenario, as its section says.

## Totals

- Completed: 32, 34, 36.
- Still partial: 33 (`33_Module_Detail_Root_B.md`), with the unread ranges listed above.
