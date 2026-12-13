# K4 end-to-end validation, run 262

Purpose: a fresh confirmation round after run 261.

Method: the candidate files were chosen by a fixed seed (`random.seed(262)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run262.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 287) | `salvageStdinFields` extracts the intact identity fields from an unparsable stdin body, on a best-effort basis. | `salvageStdinFields` (`src/hook-dispatch-cli.ts:128-132`) matches each salvageable field with a regular expression. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 568); 23_Module_Index_Root_C.md (line 78) | `judgeTeamaiOnlyFiles` judges each delivered file as teamai-only, mixed, tracked or unknown in git, and is read-only. It returns nothing outside project scope. | `judgeTeamaiOnlyFiles` (`src/teamai-only-files.ts:50-57`): returns `[]` unless the scope is `project`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 845); 22_Module_Index_Root_B.md (line 95) | `createProjectToolRoots` creates each project tool root (for example `.claude`) under the checkout, so a later pull has somewhere to write, and returns early for an empty tool list or no project config. | `createProjectToolRoots` (`src/project-agent-root.ts:57-99`), with the early returns at `:63-69` and `ensureDir` at `:99`. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 546) | `explainRunMode` returns the run mode a valid `TEAMAI_MODE` names, else `unattended` when `CI` is set, else `attended`, and reports the source. | `explainRunMode` (`src/launch-context.ts:43-55`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `planMigration`; the KB names none outside `migrate.ts`. | The KB does not name any caller of `planMigration` outside its file. | Caller in source: `src/migrate.ts:579` (same file). No caller in another module. | NOT_IN_KB (the KB names no caller; it does not say there is none) |
| 6 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 391); 33_Module_Detail_Root_B.md (line 359) | `importFromOrg` is called from `import.ts` for the `--from-org` option. | Callers: `src/import.ts:110`. The definition is `src/import-org.ts:157`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (lines 546–547) | Premise narrowed from the KB and source: `resolveRunMode` does not check agreement with a member. It returns the mode from `TEAMAI_MODE` or from `CI`, and warns once on an invalid value. The agreement check is in a different function, `agreedRunMode`. | `resolveRunMode` (`src/launch-context.ts:66-75`) returns `explainRunMode(env).mode`. `agreedRunMode` (`:58-63`) is a separate function that returns the one mode all of a set share. | CORRECT (premise narrowed from the KB and source) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 337) | `OPENCLAW_TOOLS` lists `openclaw`, `qclaw`, `easyclaw` and `autoclaw`. | `OPENCLAW_TOOLS` (`src/hooks.ts:80`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 708) | Premise corrected from the KB: `queueKeptInCheckout` writes nothing. It returns a message that keeps the queue in the checkout, under several conditions. | `queueKeptInCheckout` (`src/migrate.ts:618-690`) has no write call in its body; it returns `keptInCheckout(...)` messages or null. | CORRECT (premise corrected from the KB and source) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 287); 10_Hooks_Design.md (line 56) | `hookDispatchCli` falls back to `salvageStdinFields` for an unparsable payload. The KB names the salvage function but not the parse path, the log line, or the handlers that run after it. | `parseStdin` (`src/hook-dispatch-cli.ts:370-390`): on a parse failure it logs a debug line with the length only and calls `salvageStdinFields(raw)` (`:395`). Dispatch continues. | PARTIAL (the KB names the salvage function; the parse path and what runs after it are not in the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai migrate` timing with 300 skills; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 22_Module_Index_Root_B.md (line 46) | Declined: the repository shows the import workflow that publishes accepted learnings, not whether the merge request was merged on the Git host. | Nothing to verify in the repository: a merge on the host is a fact about the host, not the code. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 6, 7, 8, 9)
- PARTIAL: 1 (row 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Callers of `planMigration` (row 5).** The KB names none. The source has one caller, `src/migrate.ts:579`.
- **Parse path of `hookDispatchCli` for unparsable stdin (row 10).** The KB names `salvageStdinFields` but not the path that reaches it (`src/hook-dispatch-cli.ts:370-395`).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 261 (75.0%) came immediately before it, so runs 261 and 262 do not form a pair.

If run 263 is also at or above 80%, runs 262 and 263 form a consecutive pair. The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 261 (see the quality report), which this run did not change.
