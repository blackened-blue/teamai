# teamai validation questions, run 269

Method: the candidate files were chosen by a fixed seed (`random.seed(269)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 268.

Chosen files: `src/builtin-agents.ts`, `src/autocompact-reconcile.ts`, `src/checkout-roles.ts`, `src/team-scripts.ts`, `src/workflow-published-runs.ts`, `src/review-store.ts`, `src/hook-command.ts`, `src/default-scorers.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `autoCompactRecordPath`, and what does it locate? |
| 2 | 1 (component responsibility) | Which module exports `recordCheckoutRole`, and what does it record? |
| 3 | 1 (component responsibility) | Which module exports `runTeamScript`, and what does it run? |
| 4 | 1 (component responsibility) | Which module exports `computeReviewId`, and what does it compute? |
| 5 | 2 (call relationships) | Which module calls `reconcileAutoCompactForConfig`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `runHookCommand`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isTeamScriptEvent` accept an event name that is not in `TEAM_SCRIPT_EVENTS`? |
| 8 | 4 (where data is stored) | Where does `getPendingReviewPath` point? |
| 9 | 4 (where data is stored) | Where does `saveAutoCompactRecord` store its record? |
| 10 | 5 (error or failure) | What does `loadPendingReview` do when the pending review file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai hook-command` take to run a team script with a 10 second budget? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a team script's output reached the member's terminal? |
