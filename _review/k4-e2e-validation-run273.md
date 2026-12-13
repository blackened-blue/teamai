# K4 end-to-end validation, run 273

Purpose: a fresh confirmation round after run 272. Run 272 (83.3%) was the first valid run at or above 80% since run 251. This run decides whether runs 272 and 273 form the pair.

Method: the candidate files were chosen by a fixed seed (`random.seed(273)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run273.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from six of the eight chosen files: `src/session-analytics.ts`, `src/recall.ts`, `src/enrich-with-ai.ts`, `src/review-branch.ts`, `src/scope-selection.ts` and `src/hermes-hooks.ts`. `src/default-workflows.ts` and `src/stats.ts` contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

Note on question 4: the question asked what `reviewBranchDir` "locates". That wording was wrong. The function does not locate a directory; it reviews a branch that has been materialized into one. The row is graded on what the function does, since the question's premise was false.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 328); 23_Module_Index_Root_C.md (line 55) | `attributeByRepo` gives per-repository session analytics: sessions, prompts, tools, interventions and tokens for each repository. | `attributeByRepo` (`src/session-analytics.ts:32-60`) counts tool uses and sessions per repository label. | CORRECT |
| 2 | 1 (component responsibility) | 15_Additional_Modules_Design.md (line 72) | `computeIdfBaseline` gives the IDF baseline that the learnings and docs relevance threshold is scaled from. The KB does not state how it is computed. | `computeIdfBaseline` (`src/recall.ts:154`) takes the largest domain corpus among the indexes that carry document frequencies. | PARTIAL (the function and its role are named; the computation is not) |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 880) | `writeEnrichResult` writes the manifest, then `_domains.json` in the evidence folder. | `writeEnrichResult` (`src/enrich-with-ai.ts:305-315`) calls `writeManifest` and writes `_domains.json`. | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 175); 23_Module_Index_Root_C.md (line 40) | `reviewBranchDir` runs the read-only health checks on a branch: it loads the roles and projects manifests, then runs the named checks (structure, naming, duplicates, and others). The question's word "locate" does not fit. | `reviewBranchDir` (`src/review-branch.ts:1785-1789`) loads the manifests. The `FindingCheck` union is at `:85`. | CORRECT (the answer corrects the question's premise; graded on what the function does) |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md (lines 571, 617) | `saveScopeSelection` is called by `roles-cmd.ts` and `projects-cmd.ts`. | Callers: `src/projects-cmd.ts:156`, `src/roles-cmd.ts:333`, `src/dashboard/distribution.ts:235`, `:241`. The KB names two of the three modules. | PARTIAL (two of three caller modules are named; `dashboard/distribution.ts` is missing) |
| 6 | 2 (call relationships) | Searched the KB for `removeHermesA2aControl`; none. | The KB does not describe `removeHermesA2aControl` or its callers. | `removeHermesA2aControl` (`src/hermes-hooks.ts:226`) is called from `src/hermes-hooks.ts:536` and from `src/local-agent.ts:7430-7432`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 72); 34_Module_Detail_Root_C.md (line 126) | No. A learnings or docs hit needs at least `max(idfBaseline * 1.35, 4.0)`. A codebase hit needs `CODEBASE_RELEVANCE_THRESHOLD`, which is 4.0. A score below 4.0 is refused in both cases. | `isRelevantScore` (`src/recall.ts:125-133`) returns false below the floor. `CODEBASE_RELEVANCE_THRESHOLD` is `4.0` (`src/recall.ts:37`), and `LEARNINGS_ABSOLUTE_FLOOR` is `4.0` (`src/recall.ts:105`). | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 251) | `getInstructionsPluginDir` points at `<home>/plugins/teamai-instructions`. | `getInstructionsPluginDir` (`src/hermes-hooks.ts:85-87`) joins `home`, `plugins` and `HERMES_INSTRUCTIONS_PLUGIN`. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 329) | `timeAnalytics` is called by `stats.ts`. The KB does not say what events it takes its input from. | `timeAnalytics` (`src/session-analytics.ts:92`) takes events; `src/stats.ts:438` passes `dashboardEvents`, which is `scopedEvents` (`src/stats.ts:313`). | PARTIAL (the caller is named; the input is not) |
| 10 | 5 (error or failure) | Searched the KB for `resolveBranchRef`; none. | The KB does not describe `resolveBranchRef` or its result for a missing branch. | `resolveBranchRef` (`src/review-branch.ts:1846-1852`) returns the branch name, else `origin/<branch>`, else `null`. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai review branch` timing with 300 commits; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 175) | Declined: the repository shows what a Hermes hook would do, not that it fired in a member's session. | Nothing to verify in the repository: whether a hook fired in a session is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 3, 4, 7, 8)
- PARTIAL: 3 (rows 2, 5, 9)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **How `computeIdfBaseline` is computed (row 2).** The KB names it as the baseline only (`src/recall.ts:154`).
- **Callers of `saveScopeSelection` (row 5).** Missing: `src/dashboard/distribution.ts:235`, `:241`.
- **`removeHermesA2aControl` (row 6).** Not in the KB (`src/hermes-hooks.ts:226`). Caller `src/local-agent.ts:7430-7432` is also missing.
- **`timeAnalytics` input (row 9).** The KB does not say the input is the dashboard events from `stats.ts`.
- **`resolveBranchRef` (row 10).** Not in the KB (`src/review-branch.ts:1846-1852`).

## Stop rule

This run is valid. It scored 58.3%, below 80%. Run 272 (83.3%) came immediately before it, so runs 272 and 273 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 274 and 275 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 272 (see the quality report), which this run did not change.
