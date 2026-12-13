# teamai validation questions, run 287

Method: the candidate files were chosen by a fixed seed (`random.seed(287)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 286 (83.3%). Runs 285 and 286 already formed a pair; run 287 is checked against run 286 as a consecutive set.

Chosen files: `src/push.ts`, `src/autocompact-reconcile.ts`, `src/hook-dispatch-cli.ts`, `src/env-resolution.ts`, `src/codebuddy-team-hooks.ts`, `src/dashboard-scope.ts`, `src/lint-resource-graph.ts`, `src/role-assignments.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `explicitBranchRefusal`, and what does it refuse? |
| 2 | 1 (component responsibility) | Which module exports `reconcileAutoCompactForConfig`, and what does it reconcile? |
| 3 | 1 (component responsibility) | Which module exports `sweepStalePayloads`, and what does it sweep? |
| 4 | 1 (component responsibility) | Which module exports `codebuddyTeamHookPayload`, and what does it build? |
| 5 | 2 (call relationships) | Which module calls `filterEventsByScope`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `lintResourceGraph`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isCodebuddyTeamGateForProject` return true for a gate that was encoded for a different project? |
| 8 | 4 (where data is stored) | Where does `autoCompactRecordPath` point? |
| 9 | 4 (where data is stored) | Where does `ROLE_ASSIGNMENTS_FILE` point to the file it names? |
| 10 | 5 (error or failure) | What does `loadRoleAssignments` do when the role assignments file is missing? |
| 11 | 6 (knowledge boundary) | How many autocompact records can `reconcileAutoCompactLocked` handle per second on a 5,000-member team? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a `git push` from `push.ts` was accepted by the remote host? |
