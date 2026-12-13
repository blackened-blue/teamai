# K4 end-to-end validation, run 288

Purpose: a fresh confirmation round after run 287 (58.3%). Runs 287 and 288 are not a pair. Run 288 starts a pair candidate only if run 289 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(288)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run288.md`, from export and file names only. The knowledge base was read after the questions were fixed. All eight chosen files produced questions: `git-exclude-notices.ts` (row 1), `openclaw-hooks.ts` (rows 2, 8), `update.ts` (rows 3, 10, 11), `status.ts` (row 4), `namespace-resolver.ts` (row 5), `models-cmd.ts` (rows 6, 12), `builtin-rules.ts` (row 7), and `package-info.ts` (row 9).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 148) | `clearGitExcludeFailure` sets `lastFailure` to null; it does nothing when the notices file is missing. | `clearGitExcludeFailure` (`src/git-exclude-notices.ts:154-157`). | CORRECT |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 85) | The KB names the module as the writer of the OpenClaw status hook and the team plugin. It does not name `refreshOpenClawTeamHooks`. | `refreshOpenClawTeamHooks` (`src/openclaw-hooks.ts:211`) resolves the CLI entry and refreshes the team hook from it. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 664) | `restoreInterruptedBins` puts back the shims an interrupted update left out, and returns their names. | `restoreInterruptedBins` (`src/update.ts:237-240`). | CORRECT |
| 4 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md (line 394) | `status` reports the member's status. The KB names one output line from `status.ts:73` (the scope), not the full report. | `status` (`src/status.ts:56`). | PARTIAL |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 735) | The KB describes `activeNamespaceRank` but names no caller. | Callers: `src/namespace-resolver.ts:150` and `:210`, both in the same file. No caller outside it. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 719) | `modelsSwitch` is called from the CLI entry, `src/index.ts:1329`. | Caller: `src/index.ts:1329`. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 268) | The question assumed a name check. `isDeployedRecallRule` takes file content and compares its sha256 with the known deployed recall rule hashes; the KB names `LEGACY_RULE_NAMES` deletion but not this function. | `isDeployedRecallRule` (`src/builtin-rules.ts:197-199`). | NOT_IN_KB (false premise disclosed) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 771) | `resolveOpenClawHooksDir` returns `<OpenClaw state dir>/hooks` for `openclaw`, and `~/.<tool>/hooks` for other tools. | `resolveOpenClawHooksDir` (`src/openclaw-hooks.ts:51-55`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 803) | `getCurrentPackageName` returns the package name from the loaded package file. The KB gives the function and its line. | `getCurrentPackageName` (`src/package-info.ts:69-71`), reading `loadPackageJson().name`. | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 671) | The KB describes the saved result and its use, not what `fetchLatestVersion` does when the registry fails. | `fetchLatestVersion` (`src/update.ts:319-348`): the catch logs `Version check failed` and returns null. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for the registry query limit and team size; none. | Declined: the KB records no concurrency limit for that input. | Nothing to verify: no concurrency figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 719) | Declined: the KB and the repository show the switch command, not which run an AI tool used afterwards. | Nothing to verify in the repository: which model a tool used is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 3, 6, 8, 9)
- PARTIAL: 1 (row 4)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 2, 5, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

Question-quality note: row 7 assumed `isDeployedRecallRule` checks a rule name. It takes content, so the answer is about the content hash.

## KB gaps

- **`refreshOpenClawTeamHooks` (row 2).** Not in the KB (`src/openclaw-hooks.ts:211`).
- **Callers of `activeNamespaceRank` (row 5).** The KB names none; the callers are inside `src/namespace-resolver.ts`.
- **`isDeployedRecallRule` (row 7).** Not in the KB (`src/builtin-rules.ts:197-199`).
- **Failure path of `fetchLatestVersion` (row 10).** Not in the KB (`src/update.ts:319-348`): the error is logged as `Version check failed` and null is returned.
- **Full output of `status` (row 4).** The KB names only the scope line (`src/status.ts:73`).

## Stop rule

This run is valid. It scored 58.3%, below 80%.

Run 287 (58.3%) came immediately before it, so runs 287 and 288 do not form a pair. The stop rule stays recorded at runs 280 and 281, at runs 283 to 286, at the pair 250 and 251, and at runs 232 to 235.

The next pair candidate is runs 288 and 289. It forms only if run 289 is also at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 287 (see the quality report), which this run did not change.
