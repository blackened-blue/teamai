# K4 end-to-end validation, run 219

Purpose: a fresh confirmation round after the gap fixes for run 218.

Method: the candidate files were chosen by a fixed seed (`random.seed(219)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run219.md`, from export and file names only. The knowledge base was read after the questions were fixed. Before the KB was read, one cell of the question file (the type of row 9) was corrected; the question text was not changed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 09_Sessions_and_Scoring_Design.md (lines 16, 37, 50) | `scoreCommand` is the entry for scoring: it starts a `teamai-score` run per subject, with a drain route. | `scoreCommand` (`src/score-commands.ts:252-263`) drains when asked, otherwise scores and starts a run or a try. | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 824–829); 22_Module_Index_Root_B.md (line 94) | `runPostPull` runs the team's `scripts.postPull` at the end of a pull, within a fixed wait budget. | `runPostPull` (`src/post-pull.ts:167`), called from `runDeclaredPostPull` (`:108`). | CORRECT |
| 3 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 67); 34_Module_Detail_Root_C.md (line 448) | `calculateTeamHealth` calculates a team's health from its skills. The KB does not say it aggregates the stats of all users per skill. | `calculateTeamHealth` (`src/skill-health.ts:50`) totals each skill across all users' stats and returns score, stars, count and contributors per skill. | CORRECT (role level; the per-user aggregation is not in the KB) |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 499) | `aggregateUsage` folds usage events into skill stats. | `aggregateUsage` (`src/stats.ts:24`) groups usage events by skill name. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 829) | `runDeclaredPostPull` is imported by `pull.ts` (line 97). | `pull.ts:97` imports it and `pull.ts:4449` calls it. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 447) | The KB says `scoreToStars` converts a score to five stars. It does not name the caller. | `scoreToStars` is called at `src/skill-health.ts:87`, in the same module. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 21_Module_Index_Root_A.md (line 37); 32_Module_Detail_Root_A.md (lines 236–243) | No: a built-in agent is skipped where the team replaces it by name. | `deployBuiltinAgents` (`src/builtin-agents.ts:315`) skips a built-in agent when the team has a replacement at that destination and the team file exists. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 825) | `COLD_PULL_WORST_CASE_MS` is the constant `25_000` in `post-pull.ts`. | `COLD_PULL_WORST_CASE_MS = 25_000` (`src/post-pull.ts:40`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 406–410); 17_CLI_Behaviour_Sync_and_Setup.md (line 474) | The KB says `skillList` prints the listing as JSON or text. It does not name the source it reads. | The built-in catalog comes from `skillCatalog` (`src/skill-content.ts:634`); team and installed skills come from `status.js` `list('skills')` (`src/skill-cmd.ts:176-186`). | NOT_IN_KB |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 377) | The KB says `fetchMR` does not catch a missing MR; each provider fetcher throws. It does not say what the `fetch` step shows or does. | `fetch` (`src/import-from-mr.ts:90-120`) marks the spinner `MR data fetch failed` and rethrows. | PARTIAL (the throw is right; the spinner failure is not in the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai stats` timing on two years of sessions; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 446–448) | Declined: the repository shows the formula (usage up to 60 points, freshness up to 40), not how often members use a skill. | Nothing to verify in the repository: real use is a fact about the team's machines. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 5, 7, 8)
- PARTIAL: 1 (row 10)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 9)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

Note on row 3: it is graded CORRECT on the module role, which is how the index states it. If the per-user aggregation were required, the row would be PARTIAL and the score 66.7%.

## KB gaps

- **Callers of `scoreToStars` (row 6).** The KB does not name `src/skill-health.ts:87`.
- **Source of `skillList` (row 9).** The KB does not say that the built-in catalog comes from `skillCatalog` (`src/skill-content.ts:634`), or that team and installed skills come from `status.js` (`src/skill-cmd.ts:176-186`).
- **`fetch` in `import-from-mr.ts` on a failed fetch (row 10).** The KB does not say the spinner shows `MR data fetch failed` and the error is rethrown (`src/import-from-mr.ts:90-120`).
- **Per-user aggregation of `calculateTeamHealth` (row 3).** The KB does not say it totals each skill across all users (`src/skill-health.ts:50`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. It does not confirm the stop-rule result of runs 212 and 213. It is the highest of the four confirmation rounds since then (214 at 66.7%, 215 at 66.7%, 216 at 33.3%, 217 at 41.7%, 218 at 58.3%), but still below 80%.
