# K4 end-to-end validation, run 222

Purpose: a fresh confirmation round after run 221.

Method: the candidate files were chosen by a fixed seed (`random.seed(222)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/bin.ts` has no export, so its question was written from the file name only. The questions were written first, in `_review/k4-questions-run222.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 10_Hooks_Design.md (line 54); 13_CLI_Core_Design.md (line 14) | `src/bin.ts` is the executable entry. It runs the login-deferred hook path and the fast hook path before loading the CLI bundle. | `src/bin.ts` runs `runLoginDeferredHook` and `runHookFastPath`, then imports `cli.js`. | CORRECT |
| 2 | 1 (component responsibility) | 04_Tool_Adapters_Design.md (line 173); 23_Module_Index_Root_C.md (line 84) | `STEP_LAUNCH_ADAPTERS` maps the tools that can run a workflow step: claude, codex, opencode, codebuddy and agy. | `STEP_LAUNCH_ADAPTERS` (`src/tools.ts:52`). | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 35); 32_Module_Detail_Root_A.md (lines 205–219) | `bootstrapSelfMode` restores a teammate's machine-local config after cloning a repo whose `teamai.yaml` declares `mode: self`. | `bootstrapSelfMode` (`src/bootstrap.ts`), with `readSelfModeMarker` at `:48-52`. | CORRECT |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 31); 33_Module_Detail_Root_B.md (lines 135–153) | `readGitExcludeNotices` reads the owner's slice of the git-exclude notices, without a lock. | `readGitExcludeNotices` (`src/git-exclude-notices.ts:98-102`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for `removeHermesA2aControl`; no match. | Not in the KB. | Called at `src/local-agent.ts:7432` (dynamic import) and `src/hermes-hooks.ts:536` (same file). | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 736) | `env-commands.ts` calls the related function `entryFileAbsolutePath`. The KB does not list the direct callers of `entryFilePath`. | Direct calls at `src/env-commands.ts`, `src/remove.ts`, `src/resources/mcp.ts` and `src/resources/hooks.ts`; `src/namespaced-entries.ts` is the own file. | PARTIAL (the KB names a related caller, not the direct list) |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (lines 435–440) | The KB records the source folder and how it is read. It does not say what happens when the folder is missing. | `upgradeCodebaseWiki` (`src/codebase-upgrade-wiki.ts:29-34`) exits with "no migration needed" when the folder is absent. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 856) | `resolveDshHookConfigPath` points to `hooks.json` in `<host home>/.teamai/dsh/`. | `resolveDshHookConfigPath` (`src/dsh-hooks.ts:33-35`). | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 211) | `readSelfModeMarker` reads `<dir>/.teamai/teamai.yaml`. | `readSelfModeMarker` (`src/bootstrap.ts:48-52`). | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 148); 22_Module_Index_Root_B.md (line 31) | It replaces the stored last failure, so the next interactive pull can report it once. | `recordGitExcludeFailure` (`src/git-exclude-notices.ts:148-150`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai bootstrap` timing on a 20 GB repository; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 135–153) | Declined: the repository shows the self-mode code, not whether every machine's checkout is current. | Nothing to verify in the repository: a checkout's state is a fact about each machine. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 8, 9, 10)
- PARTIAL: 1 (row 6)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 5, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Caller of `removeHermesA2aControl` (row 5).** Not in the KB. It is called from `src/local-agent.ts:7432` (`src/hermes-hooks.ts:536` is the same file).
- **Direct callers of `entryFilePath` (row 6).** The KB names only the related `entryFileAbsolutePath` caller. The direct callers are `src/env-commands.ts`, `src/remove.ts`, `src/resources/mcp.ts` and `src/resources/hooks.ts`.
- **Missing folder in `upgradeCodebaseWiki` (row 7).** The KB does not record the branch at `src/codebase-upgrade-wiki.ts:29-34`, which exits with "no migration needed" (JSON: `nothing-to-migrate`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The stop rule was recorded as met at runs 220 and 221 (91.7% and 83.3%). Run 222 is below 80%, so the pair was not reproduced in the next round. This matches the earlier pattern, where runs 212 and 213 were not reproduced by runs 214 to 219. The stop rule is therefore recorded as met but not stable.

Open from earlier runs, not fixed: `describeToolHomeChange` callers (runs 218 and 220), `isNamespaceDir`, `hooksRemove` with invalid JSON, the iWiki token and endpoint, and `loadFailure` (run 218), and the `createDeliveryRecorder`, `sendWebhook`, `explicitBranchRefusal` and `delivered-folders` marker gaps (run 221).
