# teamai validation questions, run 273

Method: the candidate files were chosen by a fixed seed (`random.seed(273)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 272. Run 272 (83.3%) is the first run at or above 80% since run 251, so run 273 decides whether runs 272 and 273 form the pair.

Chosen files: `src/default-workflows.ts`, `src/session-analytics.ts`, `src/scope-selection.ts`, `src/recall.ts`, `src/enrich-with-ai.ts`, `src/hermes-hooks.ts`, `src/stats.ts`, `src/review-branch.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `attributeByRepo`, and what does it attribute? |
| 2 | 1 (component responsibility) | Which module exports `computeIdfBaseline`, and what does it compute? |
| 3 | 1 (component responsibility) | Which module exports `writeEnrichResult`, and what does it write? |
| 4 | 1 (component responsibility) | Which module exports `reviewBranchDir`, and what does it locate? |
| 5 | 2 (call relationships) | Which module calls `saveScopeSelection`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `removeHermesA2aControl`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isRelevantScore` accept a score below `LEARNINGS_ABSOLUTE_FLOOR`? |
| 8 | 4 (where data is stored) | Where does `getInstructionsPluginDir` point? |
| 9 | 4 (where data is stored) | Where does `timeAnalytics` take its session data from? |
| 10 | 5 (error or failure) | What does `resolveBranchRef` do when the branch does not exist? |
| 11 | 6 (knowledge boundary) | How long does `teamai review branch` take on a branch with 300 commits? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Hermes hook fired in a member's session? |
