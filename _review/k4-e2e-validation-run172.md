# K4 E2E validation, run 172

Answers come from the knowledge base only. Routing: README.md routing table, then the component document, the module index and module detail for file-level questions. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 15_Additional_Modules_Design.md §2 "Reserved names" (lines 121-138); 32_Module_Detail_Root_A.md §env-reserved.ts (:9, :17-23, :38-51) | Partly answered: TEAMAI_WORKFLOW_DIR comes from WORKFLOW_DIR_ENV, defined in packages/runtime-protocol/src/protocol.ts:120; the other folder names come from PATH_VARIABLES (src/resources/delivered-folders.ts:44-49), which FOLDER_DIR_NAMES combines with WORKFLOW_DIR_ENV; the KB says only that reservedTeamEnvWarning returns one sentence per reason, not the separate folder sentence. | not checked | pending |
| 2 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md §tool-pi, subsections src/definitions.ts (caller list) and src/facts.ts | Partly answered: facts.ts imports `tools` from definitions.ts (tool-pi/src/facts.ts:4); the KB records two stores, `pi` and `omp`, each with a tool-home sessions location and resume command, and readOnly for pi (:17); the exact key names of the exported facts object are not recorded. | not checked | pending |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md §workflow-offers.ts | Declined: the KB records only that WorkflowOffers is { proposals, contractInputs, offerable } (workflow-offers.ts:88); it does not describe how contractInputs treats a type mismatch or compares enum values. | not checked | pending |
| 4 | 2 (call relationships) | 49_Deep_Branches_Round5.md §1 (path step 1, "Not verified" bullet); 32_Module_Detail_Root_A.md §env-commands.ts and §env-advisories.ts; 33_Module_Detail_Root_B.md (verified names, mcp list entry) | Partly answered: reportMissingSecrets is called at src/env-commands.ts:68, inside envList (lines 34-79), but the KB does not confirm it is the last call; the only advisory kind recorded is missing-secret, logged as a warning (env-advisories.ts:109-113); the teamConfig argument passed to envAdvisories is not recorded. | not checked | pending |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md §workflow-offers.ts (Proposals, Proposer map), §session-share.ts and §session-to-task.ts | Declined for this workflow: the KB names WorkflowOffers.proposals (workflow-offers.ts:88) and a proposer map covering only teamai-session-to-task and the share workflows; it records no proposer for teamai-import-from-mr. | not checked | pending |
| 6 | 3 (allowed or refused) | 15_Additional_Modules_Design.md §2 "Not verified" bullet (env-commands.ts:117, :154, :171-173); 32_Module_Detail_Root_A.md §env-commands.ts (envSet at :80, valuesFile at :153) | Partly answered: a --global key must be one the team declares as a secret (env-commands.ts:117), so an undeclared key is refused; the printed text is not recorded; the store write (:171-173) comes after that check in the cited lines, but this bullet is marked Not verified, so no write is confirmed. | not checked | pending |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md §2 "Reserved names" and "Not verified" bullet (env-resolution.ts:215-216, :432); 32_Module_Detail_Root_A.md §env-reserved.ts (:25-31) | Answered, with a caveat: no; ZDOTDIR is reserved, the check is case-insensitive in isReservedTeamEnvKey (src/env-reserved.ts:25-28), and resolution removes reserved names from env.sh (env-resolution.ts:432); the env.sh exclusion sits under the document's Not verified heading. | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md §src/resources/env.ts (readEnvBackup :250; user env.sh :345); 33_Module_Detail_Root_B.md §member-env.ts | Declined: the KB names readEnvBackup (src/resources/env.ts:250) but records no backup file name, no backup directory, and no self-mode versus non-self-mode split. | not checked | pending |
| 9 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md §runtime-paseo main.ts (:32, :439) and §runtime-protocol state-root.ts (:7-9, :412) | The journal is at H/.teamai/runtime-state/paseo: main.ts:32 calls journal(path.join(runtimeStateRoot(getUserHome()), 'paseo')), and runtimeStateRoot returns <home>/.teamai/runtime-state; the root function is defined in package runtime-protocol (packages/runtime-protocol/src/state-root.ts:7). The KB does not define getUserHome here; it is taken to return H. | not checked | pending |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md §pull.ts, the Step 2 env rule (src/pull.ts:2642-2679); 17_CLI_Behaviour_Sync_and_Setup.md (env.sh row, pull.ts:2670) | Declined: the KB records that a throw from writeResolvedEnv (src/pull.ts:2669) sets exit code 1, but records neither the restore-failure message nor the call that decides which of its two texts is printed. | not checked | pending |
| 11 | 5 (error or failure) | 34_Module_Detail_Root_C.md §workflow-offers.ts (Suppression); 35_Module_Detail_Workflow_Core.md §resolveStart callers (workflow-offers.ts:71) | Declined for the tree-load case: the KB records that offerable declines for a run launched by another run, an unattended run, or a nested start (workflow-offers.ts:70), and that it calls resolveStart (:71); the return value on a load failure and the doc comment reason are not recorded. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md §Cognitive boundary declaration, "Explicitly not covered" (performance, load and latency figures) and "Runtime behaviour not verified by running the CLI" | Declined: the KB has no latency or timing measurement for teamai env list, and it states that performance figures are not covered and that the CLI was not run; no millisecond value can be given. | not checked | pending |

## KB gaps

- The separate folder-path sentence that reservedTeamEnvWarning prints (Q1) is not recorded; the KB says only that it returns one sentence per reason.
- The exact key names of the exported `facts` object in packages/tool-pi/src/facts.ts (Q2) are not recorded; only the two stores pi and omp are.
- The body of contractInputs in src/workflow-offers.ts (Q3): type-mismatch handling and enum comparison are not recorded.
- Whether reportMissingSecrets is the last call in envList, the full set of advisory kinds, and the teamConfig argument passed to envAdvisories (Q4) are not recorded. The call site at env-commands.ts:68 is marked Not verified in its source document.
- The proposer, if any, for teamai-import-from-mr in workflow-offers.ts (Q5) is not recorded; the proposer map covers only teamai-session-to-task and the share workflows.
- The exact message text printed by `env set KEY --global` for an undeclared key, and a confirmed guarantee that nothing is written (Q6), are not recorded; the supporting bullet is marked Not verified.
- Q7's env.sh exclusion for reserved names is recorded only under the Not verified heading of 15_Additional_Modules_Design.md §2; it needs a code check before it is relied on.
- The machine-local env backup: its file name, its directory, and any self-mode split (Q8). readEnvBackup is named, but no backup path is documented anywhere in the KB.
- The message printed when restoring env.sh files after a failed write also fails, and the call that decides its wording (Q10), are not recorded.
- The return value of offerable when a sub-workflow fails to load its tree, and the reason in its doc comment (Q11), are not recorded.
- Latency figures for teamai env list (Q12) are outside the KB by design; the README states performance figures are not covered.

## Code verification (run 172, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The folder names come from `FOLDER_DIR_NAMES` (`src/env-reserved.ts:9`). `WORKFLOW_DIR_ENV` is imported from `./launch-context.js` (`:2`), not from `packages/runtime-protocol/src/protocol.ts:120` as the answer said. The separate folder sentence was declined. |
| 2 | PARTIAL | The `tools` import and the two stores were stated. The exported key names were declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | `reportMissingSecrets` is called from `envList` at `src/env-commands.ts:68`. The advisory kinds and the `teamConfig` argument were not confirmed. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | An undeclared `--global` key is refused with a list of the declared keys (`src/env-commands.ts:117-120`). The printed text was not recorded, and the no-write claim was marked not verified. |
| 7 | CORRECT | `isReservedTeamEnvKey` uppercases the key and compares it with the reserved names (`src/env-reserved.ts:25-28`), so `zdotdir` is reserved. |
| 8 | NOT_IN_KB | Declined. |
| 9 | CORRECT | The journal is `path.join(runtimeStateRoot(getUserHome()), 'paseo')` (`packages/runtime-paseo/src/main.ts:32`), which gives `H/.teamai/runtime-state/paseo`. |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q7, Q9), PARTIAL 4/12 (Q1, Q2, Q4, Q6), INCORRECT 0/12, NOT_IN_KB 5/12 (Q3, Q5, Q8, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
