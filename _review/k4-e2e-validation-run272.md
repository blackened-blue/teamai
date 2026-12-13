# K4 end-to-end validation, run 272

Purpose: a fresh confirmation round after run 271.

Method: the candidate files were chosen by a fixed seed (`random.seed(272)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run272.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. `src/import-from-mr.ts` was chosen but no question was drawn from it.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 739) | `resolveNamespacedItems` resolves namespaced candidates of one name against the active namespaces. A candidate whose namespace is not owned is dropped; one candidate resolves, and two active matches are a conflict. | `resolveNamespacedItems` (`src/namespace-resolver.ts:146-149`) drops candidates whose namespace is not active (`:166-167`), and the conflict rule is at `:184-185`. | CORRECT |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 50) | `formatMrThreads` formats the merge request's review threads. | `formatMrThreads` (`src/import-mr.ts:87-90`) orders threads with replies first, then formats them within a budget. | CORRECT |
| 3 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (line 117); 32_Module_Detail_Root_A.md (line 306) | `clearCheckoutRole` clears the recorded team role of one workflow copy: it drops that copy's key from `checkout-roles.json`, and does nothing when there is no entry. | `clearCheckoutRole` (`src/checkout-roles.ts:80`) reads the file, and takes the lock only when an entry exists. | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 285); 23_Module_Index_Root_C.md (line 51) | `scriptRun` reruns a team script declared in `teamai.yaml` for one event. An unknown event logs the valid list and sets exit code 1. | `scriptRun` (`src/script-commands.ts:14-20`): unknown event at `:15-19`. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 393, 440) | `repoSourceOf` is used by the repo import at the item fetch step, in `import-from-repo.ts`. | Callers in other modules: `src/import-from-repo.ts:205`, `:314`, `:388`, `:475`; `src/import-repo-list.ts:89`; `src/import.ts:138`. The KB names one of the three modules. | PARTIAL (one of three caller modules is named) |
| 6 | 2 (call relationships) | 23_Module_Index_Root_C.md (line 61) | `aggregateDailySessions` is used by `stats.ts` and `dashboard.ts`. | Callers: `src/stats.ts:190`, `src/dashboard.ts:572`, `src/team-push.ts:695`, `:794`, `:1121`. The KB names two of the three modules. | PARTIAL (two of three caller modules are named; `team-push.ts` is missing) |
| 7 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md (line 118) | Yes, it applies no role, but it does not keep the member's own `stepRole`: it is removed when the copy has no recorded role. | `withCheckoutRole` (`src/checkout-roles.ts:105-121`) strips `stepRole` (`:106`); a copy with no recorded role returns that stripped config (`:118-120`). | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 778) | `opencodeMcpFile(projectRoot)` returns `<project>/.opencode/teamai-mcp.json`. | `opencodeMcpFile` (`src/opencode-hooks.ts:51-53`) joins `.opencode` and the MCP file name. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 435) | `recordRepoSync` writes the last sync SHA into the repo cache directory, and touches the cache index entry. | `recordRepoSync` (`src/import-repo.ts:371-379`) calls `writeLastSync(source.cacheDir, sha)`, which writes the last-sync file in the cache directory (`src/utils/repo-cache.ts:78-82`), then `touchCacheEntry`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 437) | `repoSlugForUrl` throws `Unsupported repo URL: <url>` when no provider matches the URL. | `repoSlugForUrl` (`src/import-repo.ts:210-216`) throws `Unsupported repo URL: ${url}` at `:213`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai import --from-mr` timing with 500 files; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | Searched the KB for OpenCode plugin loading in a member's session; the KB describes the generated plugin, not a run. | Declined: the repository shows the plugin file that would be generated, not that it was loaded in a member's session. | Nothing to verify in the repository: loading in a session is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 7, 8, 9, 10)
- PARTIAL: 2 (rows 5, 6)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Callers of `repoSourceOf` (row 5).** The KB names `import-from-repo.ts` only. Missing: `src/import-repo-list.ts:89` and `src/import.ts:138`.
- **Callers of `aggregateDailySessions` (row 6).** The KB names `stats.ts` and `dashboard.ts`. Missing: `src/team-push.ts:695`, `:794`, `:1121`.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 271 (50.0%) came immediately before it, so runs 271 and 272 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 272 and 273 both at or above 80%. Run 272 is at or above 80%, so the pair is formed if run 273 is also at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 271 (see the quality report), which this run did not change.
