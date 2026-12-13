# K4 end-to-end validation, run 215

Purpose: a fresh confirmation round after the gap fixes for run 214.

Method: the candidate files were chosen by a fixed seed (`random.seed(215)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run215.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 247) | `TEAMAI_BIN_DIR` is `.teamai/bin`, the folder of the teamai wrapper. | `TEAMAI_BIN_DIR = '.teamai/bin'` (`src/builtin-hooks.ts:39`). | CORRECT |
| 2 | 1 (component responsibility) | Searched the KB for `resolveCliEntry`; not present. The KB names `teamaiWrapperSource({ node, entry })` only. | Not in the KB. | `resolveCliEntry(): string | null` is exported (`src/builtin-hooks.ts:107`). | NOT_IN_KB |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 330–331) | `hooksRemove` removes each hook entry with `removeAll` and keeps the records, and warns with the tool names when hooks are left. | `hooksRemove` uses `reconcileHooks(..., { removeAll: true, keepRecords: true })` (`src/hooks-cmd.ts:400-402`). | CORRECT |
| 4 | 1 (component responsibility) | Searched the KB for `checkoutName`; not present. | Not in the KB. | `checkoutName(dir)` is exported (`src/codebase-extract.ts:636`). | NOT_IN_KB |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 157) | `withOwnerLines` is called by `git-exclude-delivered.ts` (line 182), apart from its own file. | Call at `src/git-exclude-delivered.ts:182`; also `git-exclude.ts:945` and `:965` in its own file. | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (lines 356, 360) | `shallowFetch` is called from `import-repo.ts`. | Call at `src/import-repo.ts:339`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 328) | The KB says `hooksInject` runs `autoDetectInit` with the dry-run flag. It does not say whether it injects for a tool that is not installed. | Not traced in this round. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (lines 849–852) | `DSH_HOOK_CONFIG_FILE` is the file name `hooks.json`. The KB does not give the directory it sits in. | `DSH_HOOK_CONFIG_FILE = 'hooks.json'` (`src/dsh-hooks.ts:20`); the directory is resolved by `resolveDshHookConfigPath`, not traced. | PARTIAL (file name right; directory not recorded) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 123, 164) | `gitExcludeFile` resolves each repository's exclude file, which is `.git/info/exclude`. | `gitExcludeFile` returns `{ excludeFile, root, prefix }` (`src/git-exclude.ts:242`). | CORRECT |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (lines 356–357) | `remoteHeadSha` throws when the remote cannot be reached, with `git ls-remote failed (exit N)`, and the token redacted. | `remoteHeadSha` calls `git ls-remote` (`src/clone.ts:436`); a non-zero exit throws `git ls-remote failed (exit N)` (`src/clone.ts:440`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for codebase-extraction timing; none. | Declined: the KB records no time for `extractCodebase` on 50,000 files. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (lines 849–856) | Declined: the repository shows the reconcile rules, not that a DSH hook fires on every tool use. | Nothing to verify in the repository: firing happens at runtime in DSH. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 3, 5, 6, 9, 10)
- PARTIAL: 1 (row 8)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 2, 4, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`resolveCliEntry` (row 2).** Not in the KB (`src/builtin-hooks.ts:107`).
- **`checkoutName` (row 4).** Not in the KB (`src/codebase-extract.ts:636`).
- **Tool-install check in `hooksInject` (row 7).** The KB does not say whether `hooksInject` injects for a tool that is not installed.
- **Directory of `DSH_HOOK_CONFIG_FILE` (row 8).** The KB gives the name but not the directory (`resolveDshHookConfigPath`).

## Stop rule

This run is valid. It scored 66.7%, below 80%, and so it does not confirm the result of runs 212 and 213. Run 214 also scored 66.7%.
