# teamai validation questions, run 240

Method: the candidate files were chosen by a fixed seed (`random.seed(240)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 239.

Chosen files: `src/review-store.ts`, `src/cache-cmd.ts`, `src/bridged-team-hooks.ts`, `src/hook-dispatch-cli.ts`, `src/contribute.ts`, `src/role-assignments.ts`, `src/todowrite-hint.ts`, `src/plugin-lifecycle.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `inferRisk`, and what does it infer? |
| 2 | 1 (component responsibility) | Which module exports `cacheCmd`, and what does it run? |
| 3 | 1 (component responsibility) | Which module exports `bridgedTeamHookEvents`, and what does it list? |
| 4 | 1 (component responsibility) | Which module exports `sweepStalePayloads`, and what does it sweep? |
| 5 | 2 (call relationships) | Which module calls `resolveAssignedRoles`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `rebuildIndexAfterContribute`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `shouldSkipTodoWriteHint` skip the hint when its cache is missing? |
| 8 | 4 (where data is stored) | Where does `getPendingReviewPath` point? |
| 9 | 4 (where data is stored) | Where does `ROLE_ASSIGNMENTS_FILE` point? |
| 10 | 5 (error or failure) | What does `loadRoleAssignments` do when the assignments file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai contribute` take for a learning with 50 MB of text? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a plugin's install command finished successfully on the member's machine? |
