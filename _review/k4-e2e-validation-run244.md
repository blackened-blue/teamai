# K4 end-to-end validation, run 244

Purpose: a fresh confirmation round after run 243.

Method: the candidate files were chosen by a fixed seed (`random.seed(244)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run244.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 153); 23_Module_Index_Root_C.md (line 77) | The module is `src/team-scripts.ts`. The KB says a team script runs with `TEAMAI_SCRIPT_TIMEOUT_SEC` set. It does not describe the rest of the environment. | `teamScriptEnv` (`src/team-scripts.ts:85-93`) copies the process env, removes the git hook variables, and sets `TEAMAI_REPO` and `TEAMAI_SCOPE`. | PARTIAL (module correct; the environment contents are not in the KB) |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 644) | `uninstall` removes each delivered file, and a home-only path removes `~/.teamai/`. | `uninstall` (`src/uninstall.ts:3766`); removal of delivered files, for example `:476`. | CORRECT |
| 3 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 59); 34_Module_Detail_Root_C.md (lines 366–367) | `SessionShare` does not share a session. It proposes whether to publish one attended session and which scorers judge it. | `SessionShare = { offer, reminderOffer, proposals }` (`src/session-share.ts:189`). | CORRECT (premise corrected from the KB) |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 543–547) | `resolveRunMode` reads `TEAMAI_MODE`, falls back to `unattended` when `CI` is set and `attended` otherwise, and warns once on an invalid value. | `resolveRunMode` (`src/launch-context.ts:66-72`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 481); 18_CLI_Behaviour_Machine_and_Hooks.md (line 429) | The KB names no caller of `prefixFromEntryPath`. | Callers: `src/installations.ts:89`, `src/update.ts:146`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 62_Deep_Branches_Round18.md (line 134) | The KB names `maybeMigrate` as the caller that runs `planMigration`, in the same file. It names no caller in another file. | `planMigration` (`src/migrate.ts:201`) is called only from `maybeMigrate` (`:579`), in the same file. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | Searched the KB for `isCacheValid`; no passage. | The KB does not describe `isCacheValid`. | `isCacheValid` (`src/update.ts:353-364`) returns false for a missing or invalid stamp, and true only when the stamp is younger than the TTL. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 92) | `RECALL_TRACE_ENV` is the name of the environment variable `TEAMAI_BENCHMARK_RECALL_TRACE`. | `RECALL_TRACE_ENV` (`src/recall-provenance.ts:26`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 708) | `queueKeptInCheckout` places nothing. It returns a message that keeps the queue in the checkout when the migration is busy, or when other conditions hold. | `queueKeptInCheckout` (`src/migrate.ts:618-621`) returns `Promise<string \| null>`. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 664, 672) | `restoreInterruptedBins` puts back the shims an interrupted update left out, and returns their names. A half-installed package is handled by `restoreInterruptedInstall`. | `restoreInterruptedBins` (`src/update.ts:237-243`). | CORRECT (premise narrowed from the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai uninstall` timing with 1 TB of cached sessions; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 363–372) | Declined: the repository shows what a share proposes, not whether it reached a remote. | Nothing to verify in the repository: a push's result at a remote is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 2, 3, 4, 8, 9, 10)
- PARTIAL: 1 (row 1)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`teamScriptEnv` (row 1).** The KB does not describe the environment it builds (`src/team-scripts.ts:85-93`).
- **Callers of `prefixFromEntryPath` (row 5).** The KB names none. The callers are at `src/installations.ts:89` and `src/update.ts:146`.
- **Callers of `planMigration` (row 6).** The KB names only `maybeMigrate`, in the same file. Source shows no caller in another file.
- **`isCacheValid` (row 7).** The KB does not describe it (`src/update.ts:353-364`).

## Stop rule

This run is valid. It scored 66.7%, below 80%. Runs 240 to 244 contain no consecutive pair at or above 80%. The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 245 and 246 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 243 (see the quality report), which this run did not change.
