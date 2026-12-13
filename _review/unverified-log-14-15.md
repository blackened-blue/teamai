# Unverified-marker log: documents 14 and 15

Code read at teamai-cli commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` (read only; no repository or team-repo writes; nothing executed).

## Markers before

- `14_Uncovered_Modules_Design.md`: 30 markers (lines 92-96, 132-134, 167-170, 194, 202-205, 248-250, 271-272, 292-294, 336-340).
- `15_Additional_Modules_Design.md`: 26 markers (lines 96-99, 137-140, 184-188, 218-220, 257-259, 292-293, 295, 316, 328-330).
- Total: 56. The scope notes at line 20 of each document name the tag without being a marker; they are unchanged.

## Markers resolved: 51

- Document 14: 28
- Document 15: 23

## Markers still open: 5

- `14_Uncovered_Modules_Design.md` line 336: `fse.remove` and symlinks. The checkout has no `node_modules`, so the locked fs-extra 11.3.4 is not on disk. A globally installed teamai-cli has fs-extra 11.4.1, whose `remove` is `fs.rm(..., { recursive: true, force: true })`. Node's `fs.rm` behaviour for a symlink is outside the repository and was not checked.
- `14_Uncovered_Modules_Design.md` line 340: refusal behaviour of the unlisted `removeDelivered` call sites. Searched `src/pull.ts` (lines 467, 559, 829, 878, 3008, 3046) and the `src/resources/` list in the document; none of the unlisted sites was opened.
- `15_Additional_Modules_Design.md` line 140: `0o600` on Windows. The code applies the mode with no platform branch (`src/secret-store.ts`:196-198; `src/utils/fs.ts`:413-415). What Windows enforces is outside the repository; no Windows run was made.
- `15_Additional_Modules_Design.md` line 219: workspace child resolution. `src/workspace-children.ts` bodies for `readWorkspaceChildren`, `climb`, `walk`, `readChildConfig`, `anchorOfGitFile` and `mainCheckoutOf` were not read.
- `15_Additional_Modules_Design.md` line 316: stale-scorer removal at runtime. The code path is cited (`src/scorers/cache.ts`:268-282, 396); the marker is runtime, and no verify-world run was made.

## One line per resolved marker

Document 14 (`14_Uncovered_Modules_Design.md`):

- L92 `publishRunEnd` and `HandoffError` codes. Read `src/workflow/handoff.ts`:41-66, 800-810.
- L93 `withCleanupLock` and `withFileLock` internals. Read `src/workflow/store.ts`:74-84; `src/update.ts`:451-461, 729, 845-873.
- L94 `WorkflowFolder.prune` and pinned folders. Read `src/workflow/folder.ts`:160-169, 200, 207-221.
- L95 `removeRun` and `keptRefs`. Read `src/workflow/leftovers.ts`:579-585, 608-655.
- L96 `fetchMissingCommits` and `sessionHostKept`. Read `src/workflow/worktree.ts`:1058-1072; `src/workflow/leftovers.ts`:117-178.
- L132 `withFileLock` held and stale-lock handling. Read `src/update.ts`:451-461, 729, 845-873.
- L133 Where the checkout role value comes from. Read `src/workflow/types.ts`:142-148; `src/workflow/workspace.ts`:1223-1233; `src/workflow/place/clone.ts`:655, 680-681; `src/workflow/place/role-copy.ts`:358.
- L134 Whether an uncleared copy keeps its role entry. Read `src/checkout-roles.ts`:46-51, 68, 93, 105-121.
- L167 Temporary clone removal in `withTeamRevision`. Read `src/workflow/cache.ts`:1027-1068.
- L168 `remotelyReachableRevision` body. Read `src/utils/team-revision.ts`:17-43.
- L169 Callers of `teamCommitReach`. Read `src/workflow/cache.ts`:1004-1020; `src/workflow/handoff.ts`:1458, 1511; `src/workflow/fleet/member.ts`:1350.
- L170 `headCommit` edge cases. Read `src/workflow/worktree.ts`:871-885.
- L194 Whether `digest --json` writes a file. Read `src/digest-failures.ts`:50-56; `src/dashboard/scorers.ts`:377-380; `src/utils/reports-branch.ts`:116; `src/self-improvement.ts`:167-177.
- L202 `ScorerResults.failures` internals. Read `src/scorers/results.ts`:352-362, 735, 752-777.
- L203 `FailureLinks.read`, `taskOf`, `learningsOf`. Read `src/scorers/failure-links.ts`:32-75.
- L204 `rubricLabelsOf`. Read `src/dashboard/scorers.ts`:214-259, 266-303.
- L205 `SelfImprovement.plan`. Read `src/self-improvement.ts`:167-177, 217-240.
- L248 `resolveAnchors` and `realFilePath` internals. Read `src/utils/git.ts`:1821-1833; `src/git-exclude.ts`:285-303.
- L249 App-server transport and `CodexTrust` variants. Read `src/codex-trust.ts`:28-40, 299, 428.
- L250 Enclosing function of `src/hooks.ts`:5363. Read `src/hooks.ts`:5275, 5326-5342, 5362-5363.
- L271 Unlisted command handling `--dry-run`. Read `src/__tests__/dry-run-guard.test.ts`:20-26; `src/dry-run-guard.ts`:197-220; `src/index.ts`:155-158.
- L272 `preAction` hook context. Read `src/index.ts`:133-158.
- L292 Message for `kind: 'unknown'` driver. Read `src/workflow-commands.ts`:1102-1106, 1122-1123; `src/workflow-drive.ts`:44-46.
- L293 `invalid` helper text. Read `src/workflow/runtimes/definitions.ts`:112-114.
- L294 Team `fleet` directory versus `definitionName`. Read `src/workflow/runtimes/definitions.ts`:225, 239-247.
- L337 Where `save` runs in each pull path. Read `src/pull.ts`:1651-1652, 1694-1695, 1758-1772, 2425-2427, 2438-2440, 3234, 3300.
- L338 Whether `teamai remove` saves the record. Read `src/remove.ts`:302-304; `src/resources/skills.ts`:1671; `src/resources/rules.ts`:790; `src/resources/agents.ts`:1255.
- L339 Whether `forgetUninstalledToolPaths` saves, and its order. Read `src/uninstall.ts`:2796-2863, 4125, 4297.

Document 15 (`15_Additional_Modules_Design.md`):

- L96 `queryCodeKnowledge` internals and BM25 scale. Read `src/code-knowledge-recall.ts`:52-53, 107-116, 637-672, 685, 717; `src/recall.ts`:1369.
- L97 `recordRecallQuality` and the hook-side join. Read `src/recall-quality.ts`:114-144; `src/recall.ts`:1535; `src/contribute-check.ts`:9; `src/recall-adoption.ts`:141, 346, 679; `src/hook-handlers.ts`:796.
- L98 `tokenize` rules and `QUERY_STOP_TOKENS`. Read `src/utils/tokenizer.ts`:24, 28-85; `src/utils/search-index.ts`:1371-1378, 1402-1404.
- L99 v1 vote-file path in `readIndexVoteFiles`. Read `src/votes.ts`:648-720; `src/utils/search-index.ts`:443-448.
- L137 Whether `env set` stores a reserved key that is never exported. Read `src/env-commands.ts`:89-91, 117, 139, 171-173; `src/env-resolution.ts`:215-216, 432.
- L138 Values of `PATH_VARIABLES` and `WORKFLOW_DIR_ENV`. Read `src/resources/delivered-folders.ts`:44-49; `packages/runtime-protocol/src/protocol.ts`:120; `src/launch-context.ts`:100.
- L139 How `env.sh` writes secret values. Read `src/env-resolution.ts`:129, 135, 425-434; `src/pull.ts`:994, 1002, 2643, 2669; `src/resources/env.ts`:788-797.
- L184 Per-tool file paths and targets in `resolveMcpTargets`. Read `src/mcp-reconcile.ts`:490-502, 646-739.
- L185 `TOOLS` entries for MCP paths. Read `src/tools.ts`:67-93; `packages/tool-claude/src/definitions.ts`:31-39; `packages/tool-codex/src/definitions.ts`:27-30.
- L186 `writeJsonKeepingComments` internals. Read `src/utils/fs.ts`:353-368.
- L187 Codex TOML splice edge cases. Read `src/mcp-reconcile.ts`:1220-1233, 1241-1262.
- L188 `.git/info/exclude` writes in `protectResolvedMcpConfigs`. Read `src/mcp-reconcile.ts`:3143, 3207, 3230-3231; `src/mcp-git-exclude.ts`:164-174; `src/git-exclude.ts`:1089-1109.
- L218 `judgeRemoval` and the delivered-copy ledger. Read `src/resources/delivered-copies.ts`:66-125, 716-749.
- L220 How `stepRole` is set. Read `src/checkout-roles.ts`:105-121; `src/config.ts`:141-146, 272; `src/benchmark/team-without.ts`:157.
- L257 Gating of `allowsSkillDirectory`. Read `src/skill-directory.ts`:21-64.
- L258 `gitTracks` behind `keepsTrackedCopy`. Read `src/git-exclude.ts`:363-377; `src/resources/delivered-copies.ts`:761-772.
- L259 Backup-directory choice of callers. Read `src/builtin-skills.ts`:72-83, 145-146, 191-192, 361-362; `src/uninstall.ts`:3188; `src/resources/skills.ts`:1654; `src/skill-owned-files.ts`:252.
- L292 `publishLearningsMaintenance` internals and status values. Read `src/utils/learnings-publish.ts`:384-420; `src/utils/branch-worktree.ts`:66-70.
- L293 `writePromotion` internals. Read `src/maintenance/promote.ts`:181-216.
- L295 The `teamai-promote-learning` workflow file. Read `workflows/teamai-promote-learning/WORKFLOW.yaml`:10-101.
- L328 `readScorer` and `parseScorer`. Read `src/scorers/cache.ts`:248-258; `src/scorers/definition.ts`:124-145.
- L329 `loadCachedScorer` and stale entries. Read `src/scorers/cache.ts`:122-131, 268-282.
- L330 Workflow-level handling of an unknown scorer. Read `src/scorers/team-sync.ts`:125-132; `src/doctor-scorers.ts`:111; `src/review-branch.ts`:1372-1382; `src/benchmark/suite-cache.ts`:306.
