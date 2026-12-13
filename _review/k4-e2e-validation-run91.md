# K4 E2E validation, run 91

Questions: `_review/k4-questions-run91.md` (12). Answers come from the knowledge base only; no source repository was read. Routing started at `README.md`. Code verification and result columns are left as `not checked` and `pending`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `52_Deep_Branches_Round8.md` §5 (namespace resolution for new items); `77_Deep_Branches_Round33.md` (dry-run placement); `22_Module_Index_Root_B.md` row `src/push.ts` and `src/push-namespaces.ts` | `resolveNamespaceForNew` (src/push.ts:294-320), fed by `namespaceCandidates` (src/push.ts:109-195), decides the folder; `placeNewResources` (src/push.ts:856) calls it, and the dry run reaches it (src/push.ts:2837-2847); with no manifest a new rule goes to the shared root with a warning. | not checked | pending |
| 2 | 1 (component responsibility) | `18_CLI_Behaviour_Machine_and_Hooks.md` §6, `teamai env set` "Value input"; `32_Module_Detail_Root_A.md` `env-commands.ts`; `40_Module_Detail_Scorers_Resources_Utils.md` `hook-stdin.ts` | Partly answered: `envSet` (src/env-commands.ts:80) is the set path and the hidden prompt comes from src/utils/prompt.ts:109-112, but the KB does not name the function that builds the stored entry. | not checked | pending |
| 3 | 1 (component responsibility) | `17_CLI_Behaviour_Sync_and_Setup.md` §9.5 and §9.6; `16_CLI_Command_Reference.md` line 152; `34_Module_Detail_Root_C.md` `roles.ts` | Partly answered: `roles update` runs inside `runManifestEdit` (src/manifest-edit.ts:30-64) and the manifest reader is `loadRolesManifest` (src/roles.ts:146), but the KB does not name the function in `src/roles-cmd.ts` that applies the namespace edits or confirm it calls that reader. | not checked | pending |
| 4 | 2 (call relationships) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §4, `benchmark run <suite>` | Partly answered by line order: `planBenchmark` (cited at src/benchmark/start.ts:80) is called at src/workflow-commands.ts:2049-2055, before the workflow lookup at 2057-2064 and `startWorkflow` at 2124; the KB does not name the load call or state the definition line of `planBenchmark`. | not checked | pending |
| 5 | 2 (call relationships) | `15_Additional_Modules_Design.md` secret store section; `34_Module_Detail_Root_C.md` `secret-store.ts` (lines 279-285); `32_Module_Detail_Root_A.md` `env-commands.ts` (line 869) | Read: `readSecretStore` (src/secret-store.ts:155-194), called at src/env-commands.ts:154-155 before the value is asked for; write: `writeSecretStore` (src/secret-store.ts:196-198) inside the `updateSecretStore` lock (src/secret-store.ts:211-241). Both are in `src/secret-store.ts`. | not checked | pending |
| 6 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md` §2 init flags (lines 124-126, 169-170); `56_Deep_Branches_Round12.md` (provider detection, lines 67-88); `67_Deep_Branches_Round23.md` (lines 145-151) | Declined: the KB records no refusal of a plain `http://` URL and names no refusing function. Provider detection accepts http(s) hosts and the generic git provider clones them, which suggests no refusal, but the KB does not confirm it or say whether init goes on. | not checked | pending |
| 7 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §5, `score (main)` refusals (lines 343-346); `09_Sessions_and_Scoring_Design.md` §2 and `score()` routing (lines 106-108) | `--run` without `--scorer` returns `invalid_arguments` (src/score-commands.ts:61), exit 1; the KB does not name the function containing line 61. It implies no teamai-score run starts, since `score()` returns an envelope instead of a start (src/score-commands.ts:260-266). | not checked | pending |
| 8 | 4 (where data is stored) | `36_Module_Detail_Workflow_Runtime.md` `place/clone.ts` (lines 470-478); `46_Deep_Branches_Round2.md` (line 76) | Partly answered: `scratchCloneRoot()` (cited at src/workflow/place/clone.ts:192) is named as the source of a scratch clone's directory, but the KB records neither its body nor the OS location; the documented `os.tmpdir()` clones belong to other functions (for example `withTeamRevision`, src/workflow/cache.ts:1048). | not checked | pending |
| 9 | 4 (where data is stored) | `65_Deep_Branches_Round21.md` (line 102); `36_Module_Detail_Workflow_Runtime.md` `place/clone.ts` (line 477); `37_Module_Detail_WikiEngine_Benchmark_CI.md` (lines 380, 404) | `commitCacheOf` (src/workflow/place/clone.ts:131-133) gives `<data home>/benchmarks/objects/<first 16 hex of sha256(repo)>.git`, so the hashed repo string decides the folder name; the KB does not define that string. Conflict: `37` places `commitCacheOf` in `src/workflow/place/place.ts`. | not checked | pending |
| 10 | 5 (error or failure case) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §3.1, exit codes table (line 164) | `src/contribute.ts` (lines 354-358) prints `Contribution file is empty — nothing to push.` and exits 0 silently; the KB does not say whether a whitespace-only file counts as empty. | not checked | pending |
| 11 | 5 (error or failure case) | `18_CLI_Behaviour_Machine_and_Hooks.md` §6, `teamai env set` "Value input" (refusals and value input) | Partly answered: the message `Cannot prompt for <key> without a terminal. …` is at src/env-commands.ts:404 in the hidden-prompt branch (383-408); the KB does not name the enclosing function, and it does not say whether the stored value is unchanged on this path. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` "Explicitly not covered" and "Cognitive boundary" sections | Declined: the KB has no load, latency or CI-history figures (its boundary says performance figures are not covered and the repo has no load-test data), so no median for `teamai pull` on Windows CI is recorded. | not checked | pending |

## KB gaps

- **Function names missing:** the function that builds the stored env entry (Q2); the function in `src/roles-cmd.ts` that applies `--add-namespaces` and `--remove-namespaces` and whether it calls `loadRolesManifest` (Q3); the load call inside `benchmarkRun` and the definition of `planBenchmark` (Q4); the function containing the env prompt branch (src/env-commands.ts:383-408) (Q11); the function containing the scorer check at src/score-commands.ts:61 (Q7).
- **Init refusal not recorded:** no refusal or check of a plain `http://` team repo URL in init, and no statement of whether init continues (Q6).
- **Scratch clone location:** the body of `scratchCloneRoot()` and the OS directory it resolves to are not recorded (Q8).
- **Commit cache identity:** the string hashed into `sha256(repo)` for the commit cache folder is not defined (Q9).
- **Whitespace-only input:** whether contribute trims content before the empty check is not recorded (Q10).
- **Full message text:** the complete `Cannot prompt for <key> without a terminal` message is cut off in the KB as `…` (Q11).
- **Routing gap:** README Rule 1 sends push questions to `07_Resource_Sync_Design.md`, but that document covers placement only as `locate` (its line 63). Q1 was answered from deep-branch notes (`52`, `77`) and the module index (`22`), not from a component document. `33_Module_Detail_Root_B.md` (line 836) says `resolveNamespaceForNew` and `placeNewResources` were not read, so Q1 rests on the deep-branch notes alone.
- **Conflicting references:** `commitCacheOf` is placed in `src/workflow/place/clone.ts` by `36`, `65` and `19`, but in `src/workflow/place/place.ts` by `37`. Resolve before relying on either.
- **Out of scope by design:** Q12 (pull timing on Windows CI) is outside the KB's stated coverage (performance and CI history).
- **Not traced:** Q2, Q3, Q4 and Q8 combine line references from different documents; the KB's verification notes do not state them end to end.

## Code verification (run 91, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `placeNewResources` is defined at `src/push.ts:856` and is the function that places a new rule; the dry run reaches it. |
| 2 | PARTIAL | `envSet` (`src/env-commands.ts:80`) is right; `secretInput` (`:383`) builds the entry and the prompt module was not named. |
| 3 | PARTIAL | `rolesUpdate` is defined at `src/roles-cmd.ts:482`; the answer did not name it. |
| 4 | CORRECT | `planBenchmark` is called at `src/workflow-commands.ts:2049`, before the workflow lookup (about `:2057`). |
| 5 | CORRECT | `readSecretStore` is called at `src/env-commands.ts:155` before `secretInput` (`:165`); `updateSecretStore` writes after. |
| 6 | NOT_IN_KB | Declined; the plain `http://` refusal is not in the KB. |
| 7 | PARTIAL | `--run` without `--scorer` gives `invalid_arguments` with exit 1; the function (`passOf`, `src/score-commands.ts:57`) was not named. |
| 8 | PARTIAL | The answer cited `clone.ts:192` for `scratchCloneRoot`, which is the `workspace_base` check. The function is at `src/workflow/place/clone.ts:526`. Doc 36 fixed. |
| 9 | PARTIAL | `commitCacheOf` (`src/workflow/place/clone.ts:131`) is named; the folder name's hash string was not stated precisely. |
| 10 | CORRECT | `src/contribute.ts:354-358` prints `Contribution file is empty — nothing to push.` and returns without an exit code. The whitespace case is covered by `content.trim()`. |
| 11 | PARTIAL | The no-terminal message is in the hidden-prompt branch (`src/env-commands.ts:383-408`); the stored value is not changed on this path, which the answer did not state. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q4, Q5, Q10), PARTIAL 6/12 (Q2, Q3, Q7, Q8, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q6), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7% (target at least 80%: NOT met).

KB fix made after this run: doc 36 (`scratchCloneRoot` at `src/workflow/place/clone.ts:526`).
