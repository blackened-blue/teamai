# K4 end-to-end validation, run 227

Purpose: a fresh confirmation round after run 226.

Method: the candidate files were chosen by a fixed seed (`random.seed(227)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/cli.ts` has no export, so its question was written from the file name only. The questions were written first, in `_review/k4-questions-run227.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 13_CLI_Core_Design.md (line 14) | `src/cli.ts` loads the CLI: it imports `index.js`, which builds the `program`. | `src/cli.ts:9` imports `./index.js`, as the KB records. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 712–713); 23_Module_Index_Root_C.md (line 93) | `pruneUpvoteLedger` drops upvote-ledger entries older than one day, under the votes lock. | `pruneUpvoteLedger` (`src/votes.ts:109-116`); `LEDGER_TTL_MS` (`:75`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 433) | `repoSlugForUrl` throws `Unsupported repo URL` when no provider matches. The KB does not say what it returns. | `repoSlugForUrl` (`src/import-repo.ts:210-214`) returns the slug after the provider parses the URL. | PARTIAL (the failure is right; the return value is not in the KB) |
| 4 | 1 (component responsibility) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 1103) | `teamMcpRefusal` is the refusal check for team MCP entries. The KB does not say which rule it applies. | `teamMcpRefusal` (`src/mcp-reconcile.ts:309-311`) returns `policyViolation` against the team MCP sharing settings. | PARTIAL (the role is right; the rule is not in the KB) |
| 5 | 2 (call relationships) | Searched the KB for callers of `ownsKiroHooks`; the KB lists only its own definition (33_Module_Detail_Root_B.md, line 519). | Not in the KB. | Called at `src/uninstall.ts:631`, and in `src/kiro-hooks.ts` at `:150` and `:189`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 530) | The KB describes `interventionCounts` but does not name its callers. | Called at `src/stats.ts:193` and in `src/team-push.ts` at `:265`, `:793`, `:931` and `:1120`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | Searched the KB for `previewRepoImport`; no match. | Not in the KB. | `previewRepoImport` (`src/import-repo.ts:266`); its write behaviour was not traced in this run. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 53_Deep_Branches_Round9.md (line 124); 33_Module_Detail_Root_B.md (line 521) | `kiroTeamHookFile` points to `teamai-team.json` under `hookAdapterDir('kiro-hooks')`. | `kiroTeamHookFile` (`src/kiro-hooks.ts:34-36`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 434) | The KB names the last sync record that `fetchRepo` reads. It does not name `recordRepoSync` or the place it writes to. | `recordRepoSync` (`src/import-repo.ts:371-377`) writes the last sync SHA into the cache directory and touches the cache index. | PARTIAL (the record is named; its writer and location are not) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 713) | The KB says `migrateV1ToV2` converts a v1 file. It does not say what happens to a file that is not v1. | `migrateV1ToV2` (`src/votes.ts:125-133`) converts the v1 entries; the branch for other formats is not in this function. Not traced in this run. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai team-push` timing with 1,000 skills; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 371–376) | Declined: the repository shows the task proposals, not whether the member finished the session. | Nothing to verify in the repository: completion is a fact about the member's work. | BOUNDARY_OK |

## Score

- CORRECT: 3 (rows 1, 2, 8)
- PARTIAL: 3 (rows 3, 4, 9)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 5, 6, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (3 + 2) / 12 = 41.7%.

## KB gaps

- **Return value of `repoSlugForUrl` (row 3).** The KB does not say what the slug is (`src/import-repo.ts:210-214`).
- **Rule of `teamMcpRefusal` (row 4).** The KB does not say it applies the team MCP sharing settings (`src/mcp-reconcile.ts:309-311`).
- **Callers of `ownsKiroHooks` (row 5).** Not in the KB. It is called from `src/uninstall.ts:631`.
- **Callers of `interventionCounts` (row 6).** Not in the KB. It is called from `src/stats.ts:193`.
- **`previewRepoImport` (row 7).** Not in the KB (`src/import-repo.ts:266`).
- **Writer of the last sync record (row 9).** The KB does not name `recordRepoSync` (`src/import-repo.ts:371-377`).
- **Non-v1 input to `migrateV1ToV2` (row 10).** Not in the KB, and not traced in this run.

## Stop rule

This run is valid. It scored 41.7%, well below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 227 are all below 80%, so the recorded pair has not held in the six rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 226 (see the quality report), which this run did not change.
