# K4 end-to-end validation, run 194

Method: questions in `_review/k4-questions-run194.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (viz, recall adoption, workspace children, team ref, score drain, wiki index) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`viz.ts`, lines 665–672) | `aggregateTeamVotes` reads each vote file under the votes directory. The KB does not say what it adds up. | `aggregateTeamVotes` (`src/viz.ts:315`) returns per-document `recalledCount`, `upvotedCount` and `lastRecalledAt`, plus `activeContributors`. | PARTIAL (reading right; the tallies not recorded) |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`recall-adoption.ts`, lines 65–69) | `drainRecallLog` credits the pending sessions from the recall log, then rewrites the log keeping the retained lines. It never throws, and a missing log is a no-op. | `drainRecallLog` (`src/recall-adoption.ts:679-690`) credits pending sessions for non-HTTP repos, and rewrites the log with retained lines (`:702`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`workspace-children.ts`, lines 742–743) | `readWorkspaceChildren` reads the teamai-configured child configs under the workspace, up to three levels down. It returns the workspace unchanged unless it is a project scope. | `readWorkspaceChildren` (`src/workspace-children.ts:83-91`) returns early for a non-project scope and walks the tree from the project root. | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`rebuild-wiki-index.ts`, lines 55–59) | `rebuildWikiIndex` writes `router.md` and `index.md` in the teamwiki root, and `hot.md` only when it does not exist. | `src/rebuild-wiki-index.ts:201` (`router.md`), `:250` (`index.md`), `:252-253` (`hot.md`, only when missing). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (`team-ref.ts`, lines 511–512) | `src/pull.ts` imports `teamRefBlocker`, and the benchmark trial also uses it. | `src/pull.ts:22` imports `teamRefBlocker` and `transitionTeamRepo`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (`recall-adoption.ts`, line 70) | `creditAdoptedDocs` is called from `src/hook-handlers.ts:812`. | `src/hook-handlers.ts:812` calls `creditAdoptedDocs`. | CORRECT |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (`team-ref.ts`, line 513 and line 828) | No. `teamRefNotice` is the status text for a pinned team ref. It is shown only while the repo is pinned. | `teamRefNotice` (`src/team-ref.ts:33-35`) builds the "Pinned to team ref" text. `status.ts` shows it when pinned (KB 34:828). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (`team-ref.ts`, line 517) | Not in the KB. The KB says a later error is rethrown as `DetachedRecoveryError` with the original error as `cause`, but not where the repo is left. | `transitionTeamRepo` (`src/team-ref.ts:94-190`). Without a ref, a failed recovery is rethrown as `DetachedRecoveryError` after the default-branch checkout, with no restore of the previous commit. Only the pinned-ref path restores a detached previous commit. | NOT_IN_KB |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (`score-drain.ts`, line 256); 24_Module_Index_Workflow_Core.md (line 70) | Drain does not keep scores in a file. The KB says it returns counts of published run records and labels, and that run records go to `teamai-reports`. It does not say that Drain uses that path. | `publishRunRecords` (`src/score-drain.ts:326`) calls `publishPendingRecords`; the destination is the one the workflow records module uses. | PARTIAL (publish path right; the store claim and Drain's link to it not recorded) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (`team-ref.ts`, line 834) | `DirtyTeamRepoError` means the checkout did not switch, because tracked changes block it. HEAD and the worktree stay as they were, and the pin is not saved. | `DirtyTeamRepoError` is thrown from `checkClean` (`src/team-ref.ts:131-135`), before `git.checkout` (`:166`). | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai viz` with 100 members. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: members' tool-side actions not in the repository) | Declined: the repository reads vote files, not the votes members cast in their tools. | Nothing to verify: votes cast in a tool are outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 5, 6, 7, 10)
- PARTIAL: 2 (rows 1, 9)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 8)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **`aggregateTeamVotes` tallies (row 1).** The KB does not say what is counted per document or the active contributor count.
- **Failed recovery state (row 8).** The KB does not say where the team repo is left when recovery fails without a ref (`src/team-ref.ts:104-189`).
- **Drain and score storage (row 9).** The KB does not link `Drain` to the run-record publish path, and the question's premise (scores kept in a file) is not what the code does.

## Stop rule

Run 194 scored 75.0%. It does not add a set at or above 80%.
