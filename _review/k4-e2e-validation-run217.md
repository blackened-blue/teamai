# K4 end-to-end validation, run 217

Purpose: a fresh confirmation round after the gap fixes for run 216.

Method: the candidate files were chosen by a fixed seed (`random.seed(217)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run217.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched the KB for `encodeOwnerSegment`; not present. | Not in the KB. | `encodeOwnerSegment(name)` encodes the owner name's bytes as a segment (`src/git-exclude.ts:55`). | NOT_IN_KB |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 852) | The KB says the DSH reconcile is skipped when DSH is not installed. It does not name `isDshInstalled`. | `isDshInstalled()` is `pathExists(toolHome('dsh'))` (`src/dsh-hooks.ts:29-31`). | PARTIAL (the check is recorded; the function name is not) |
| 3 | 1 (component responsibility) | Searched the KB for `terminalReachesCommand`; not present. | Not in the KB. | `terminalReachesCommand()` returns true on Windows and otherwise checks the process groups (`src/env-exec.ts:74-77`). | NOT_IN_KB |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 407) | `skillShow(name, options)` loads the team state in dry-run mode and resolves the skill. The KB does not say what it prints. | `skillShow` (`src/skill-cmd.ts:52-57`) resolves the skill through `locateSkill`. The printed output was not traced. | PARTIAL (resolution right; output not recorded) |
| 5 | 2 (call relationships) | Searched the KB for callers of `envSet`; none. | Not in the KB. | `envSet` is called from `src/index.ts:853`, besides its own file. | NOT_IN_KB |
| 6 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (line 219); 32_Module_Detail_Root_A.md (line 482) | `codexTrustFix` writes the manual fix text, and `readGateVerdict` calls it, in `read-gates.ts`. | `codexTrustFix` is called from `src/read-gates.ts:85`. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 900) | The KB says `envUnset` works on the value file chosen by `valuesFile`. It does not say whether a team's env file is affected. | `envUnset` (`src/env-commands.ts:198-205`) works on the values file from `valuesFile`, not on the namespace env file. | PARTIAL (the values file is right; the env-file case is not stated) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 123, 158) | In the repository's git exclude file, between the `mcp-exclude` start and end markers. | `MCP_EXCLUDE_OWNER = 'mcp-exclude'` (`src/git-exclude.ts:43-47`), written through `updateFileLocked` (`src/mcp-git-exclude.ts:27`). | CORRECT |
| 9 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md (lines 30, 218) | `codexProjectTrust` does not write trust. It is a read-only verdict. Granting trust is in `codex-trust.ts`. | `codexProjectTrust` reads the config and returns a verdict (`src/codex-project-trust.ts:30-40`); no write was found. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 383) | Not in the KB for an MR with no review threads. | `formatMrThreads` renders the threads as `''` when there are none (`src/import-from-mr.ts:35`). | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai skill list` timing; none. | Declined: the KB records no time for `teamai skill list` with 300 skills. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 14_Uncovered_Modules_Design.md (lines 218–236) | Declined: the repository shows what Codex is asked to read, not what Codex does on its next start. | Nothing to verify in the repository: Codex's behaviour is at runtime. | BOUNDARY_OK |

## Score

- CORRECT: 3 (rows 6, 8, 9)
- PARTIAL: 3 (rows 2, 4, 7)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 1, 3, 5, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (3 + 2) / 12 = 41.7%.

## KB gaps

- **`encodeOwnerSegment` (row 1).** Not in the KB (`src/git-exclude.ts:55`).
- **`isDshInstalled` name (row 2).** The KB records the check but not the function name (`src/dsh-hooks.ts:29`).
- **`terminalReachesCommand` (row 3).** Not in the KB (`src/env-exec.ts:74`).
- **Output of `skillShow` (row 4).** The KB does not record what it prints (`src/skill-cmd.ts:52`).
- **Callers of `envSet` (row 5).** The KB does not name `src/index.ts:853`.
- **`envUnset` and team env files (row 7).** The KB does not say whether `envUnset` touches a team's env file.
- **`ImportFromMr` with no review threads (row 10).** Not in the KB (`src/import-from-mr.ts:35`).

## Stop rule

This run is valid. It scored 41.7%, well below 80%. It does not confirm the stop-rule result of runs 212 and 213, and it is consistent with runs 214 to 216 (66.7%, 66.7%, 33.3%).
