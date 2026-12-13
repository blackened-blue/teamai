# K4 E2E validation, run 78

Method: answered from the knowledge base only. Started at README.md, followed its routing rules, and read only the documents it routed to (the CLI behaviour documents 17, 18, 19 and 20, the module-detail and module-index documents for the named source files, and the Deployment Architecture document). No file in the teamai-cli source repository was read. Source citations below are the knowledge base's own `path:line` citations at baseline commit 56fabd9e.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md §7 (doctor); 32_Module_Detail_Root_A.md (doctor.ts) | Partial: the module is src/doctor.ts, `--json` is at doctor.ts:1158-1160 and the report object is built near doctor.ts:1306, but the KB names no function for the stdout write or the object assembly; the named entries are resolveDoctorContext (:787), buildChecks (:857) and runChecks (:1120). | not checked | pending |
| 2 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.2 (recall); 34_Module_Detail_Root_C.md (recall.ts) | Partial: the RELEVANT or NOT_RELEVANT line is written at src/recall.ts:1103-1134 and the thresholds are at :1109-1111, but the KB names no function for the line or the verdict; the only named export is recall(query, options) at :1094-1102. | not checked | pending |
| 3 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4 (ci write, table row); 37_Module_Detail_WikiEngine_Benchmark_CI.md (ci/read-rejections.ts) | Partial: the reader is src/ci/read-rejections.ts (readRejections :274, shouldWrite :301), called from the write verb of src/ci/extract-mr.ts (:333 and :351); the GitLab award rule (thumbsdown or thumbsdown_tone prefix) is at :28-30 and the GitLab award read is at :229-251, but the KB names no function that makes the award decision. | not checked | pending |
| 4 | 2 (call relationships) | 19_CLI_Behaviour_Workflows_and_Scoring.md §5 (score); 34_Module_Detail_Root_C.md (score-commands.ts); 40_Module_Detail_Scorers_Resources_Utils.md (label-store.ts, reports-branch.ts) | Partial: the path runs scoreCommand (score-commands.ts:252), then score(options), with the --push block at :387-391; label-store.ts and reports-branch.ts are named, but the KB does not name the function that commits to the teamai-reports branch, and the module order between them is not recorded. | not checked | pending |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (pull.ts); 34_Module_Detail_Root_C.md (team-ref.ts); 17_CLI_Behaviour_Sync_and_Setup.md §4 (pull) | Partial: pull(options) is at pull.ts:3777, and refreshTeamRepo (pull.ts:174-358) applies a pin transition and saves repo.ref; team-ref.ts provides resolveTeamRef (:37-38), but the KB does not record the call from pull.ts into team-ref.ts or the module that saves the pinned ref to the workspace config. | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md §4.3 (pull refusals); 34_Module_Detail_Root_C.md (team-ref.ts) | Refused: teamRefBlocker (team-ref.ts:19-31, HTTP case at :28) returns "--team-ref needs a git team repo. This team is served over HTTP."; pull.ts sets exit 1 at :3975. The KB marks team http repo mode as not verified beyond the endpoint check. | not checked | pending |
| 7 | 3 (allowed or refused) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.1 (contribute); 32_Module_Detail_Root_A.md (dry-run-guard.ts); 14_Uncovered_Modules_Design.md §6 (dry-run allowlist) | Partial: no pending learning is saved, because the dry run returns at contribute.ts:429 before the queue write at :448 and the .gitignore self-heal at :440; whether contribute is refused is not recorded, since the KB does not say whether it is on DRY_RUN_PREVIEW (dry-run-guard.ts:14-105), the set that decides the guard's answer. | not checked | pending |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (opencode-hooks.ts); 18_CLI_Behaviour_Machine_and_Hooks.md §6 (hooks inject) | Partial: the plugin file is teamai-hooks.ts (opencode-hooks.ts:42); hooks.ts:3868 calls injectOpencodeHooks(home, 'user'), so the scope argument decides; for user scope the directory is hookAdapterDir('opencode-plugin') (:66), not the workspace path, and the KB does not record where hookAdapterDir resolves, nor name the OpenCode home as a factor. | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md (conventions; §6 source add-http); teamai-cli-Deployment-Architecture.md (data home) | Answered: the file is ~/.teamai/local-agent/config.json (local-agent.ts:152, :541-543); the base is getTeamaiHomeDir() (~/.teamai, types.ts:1975-1977), which comes from getUserHome(), the install override or memberHome(), which reads HOME, then USERPROFILE, then os.homedir() (packages/shared/src/home.ts:42-44, :62-65). | not checked | pending |
| 10 | 5 (error or failure case) | 17_CLI_Behaviour_Sync_and_Setup.md §1.1 and §2.4 (init); 33_Module_Detail_Root_B.md (init.ts helpers); 03_Git_Providers_Design.md (GITLAB_URL) | Partial: selectInitProvider (init.ts:833-856) throws for --provider gitlab on an unconfigured host (throw at :841-846), and a thrown command error exits 1 (index.ts:91-96, 2728); the KB does not quote the thrown text, and the message in 03 belongs to detectProviderForInit, a different path. | not checked | pending |
| 11 | 5 (error or failure case) | 19_CLI_Behaviour_Workflows_and_Scoring.md §2 (workflow cancel) and Shared rules; 35_Module_Detail_Workflow_Core.md (run-controls.ts) | Partial: stdout gets one JSON error envelope with code run_settled and exit 1; the refusal is in cancelRun (run-controls.ts:289, check at :298), and the shared run_settled message is recorded at :92; the KB does not quote the message text. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary declaration ("Explicitly not covered": third-party libraries and SDKs); 17_CLI_Behaviour_Sync_and_Setup.md §1.1 | Declined: the KB covers only how teamai calls commander (thisCommand.error at src/index.ts:155-158; commander ^12.1.0 with its source not in the repo), not commander's own behaviour, so it cannot say whether the action runs or which stream gets the message. | not checked | pending |

## KB gaps

- Function names for the doctor --json writer and report builder (Q1). Only runChecks, buildChecks and resolveDoctorContext are named.
- The function that prints RELEVANT or NOT_RELEVANT and the exported function that decides the verdict in recall.ts (Q2).
- The function that makes the GitLab award decision, and the caller of the write verb's rejection check, by name (Q3).
- The function that commits score labels to the teamai-reports branch in `score --push`, and the module order from scoreCommand to that commit (Q4).
- The call from pull.ts into team-ref.ts, and the module that saves the pinned ref to the workspace config (Q5).
- Whether `contribute` is on DRY_RUN_PREVIEW or NO_DRY_RUN_PREVIEW (Q7). The KB lists the sets but not every member.
- Where hookAdapterDir resolves for the OpenCode user-scope plugin directory (Q8).
- The exact thrown text for `init --provider gitlab` on an unconfigured host (Q10), and the exact run_settled message text (Q11).
- Team http repo mode is marked not verified (Q6). The README lists it as low-confidence.
- Commander's own behaviour for thisCommand.error in a preAction hook (Q12). This is outside the knowledge base's stated coverage.

## Code verification (run 78, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `--json` output is `console.log(JSON.stringify(report, null, 2))` (`src/doctor.ts:1159`). The writer and the report builder were not named. |
| 2 | PARTIAL | `recall` (`src/recall.ts:1094`) is right. The verdict is decided by the exported `isRelevantScore` (`src/recall.ts:125`), which the answer did not find. |
| 3 | PARTIAL | `read-rejections.ts` (`:274`, `:301`) and the award rule (`:28-30`) are right. The decision function `isThumbsdownAward` (`:28`) was not named. |
| 4 | PARTIAL | `scoreCommand` (`src/score-commands.ts:252`) and the `--push` block (`:387-391`, function `pushed`, which calls `pushPending`) are right. The commit function was not named. |
| 5 | PARTIAL | `pull.ts:22` imports `teamRefBlocker` and `transitionTeamRepo` from `team-ref.ts`; the answer said the call was not recorded. |
| 6 | CORRECT | `teamRefBlocker` (`src/team-ref.ts:19-31`, HTTP case `:28`) returns the message; pull prints it (`src/pull.ts:3972-3974`) and sets `process.exitCode = 1` (`:3975`). |
| 7 | PARTIAL | The dry run returns at `src/contribute.ts:429` before any save, so nothing is written. The answer said the guard's membership was not recorded; `contribute` is listed at `src/dry-run-guard.ts:90`, in the preview set, so it is not refused. |
| 8 | PARTIAL | `hooks.ts:3868` calls `injectOpencodeHooks(home, 'user')`, and `hookAdapterDir` resolves through `toolHome(tool, host)` (`src/locate.ts:1498-1499`), so the OpenCode home decides. The answer did not find this. |
| 9 | CORRECT | `CONFIG_FILE = 'config.json'` (`src/local-agent.ts:152`); the base is `getTeamaiHomeDir()` (`src/types.ts:1975-1977`), from `getUserHome()`. |
| 10 | PARTIAL | The message is thrown at `src/init.ts:840-844` by `selectInitProvider` (`:839` check). The answer did not quote it. |
| 11 | PARTIAL | `cancelRun` (`src/workflow/run-controls.ts:289`) checks `run.status` at `:298` and returns `settledRunError(run)`. The builder `settledRunError` was not named; the answer did not quote the message. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q6, Q9), PARTIAL 9/12 (Q1, Q2, Q3, Q4, Q5, Q7, Q8, Q10, Q11), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0% (target at least 80%: NOT met).

KB fixes made after this run: doc 34 (`isRelevantScore` verdict; `pull.ts` team-ref imports), doc 37 (`isThumbsdownAward`).
