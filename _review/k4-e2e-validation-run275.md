# K4 end-to-end validation, run 275

Purpose: a fresh confirmation round after run 274 (50.0%). Runs 274 and 275 are not a pair. Run 275 starts a new pair candidate only if run 276 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(275)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run275.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from seven of the eight chosen files; `src/import.ts` contributed none.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 576) | `shouldSkipTodoWriteHint` decides whether to skip the TodoWrite hint: it returns true when the session's cache says it was already shown, and otherwise records that it was shown and returns false. | `shouldSkipTodoWriteHint` (`src/todowrite-hint.ts:84-92`). | CORRECT |
| 2 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 31) | `creditAdoptedDocs` credits a recalled document as adopted when the session that ran the recall opens it within 24 hours, and turns that credit into votes. | `creditAdoptedDocs` (`src/recall-adoption.ts:346-348`) credits the recall log's documents for the session. | CORRECT |
| 3 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (line 219) | `codexTrustFix` writes the manual fix text for a Codex project that is not trusted. | `codexTrustFix` (`src/codex-project-trust.ts:65-88`) builds the fix text per trust kind. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 948); 34_Module_Detail_Root_C.md (line 495) | `getSourceManifestPath` locates the installation record for a source: `installations/<sha256 id>.json` under the source directory. | `getSourceManifestPath` (`src/source.ts:149-155`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 74) | `recordToolCall` is called from `hook-handlers.ts`. | Caller: `src/hook-handlers.ts:637`. No other caller. | CORRECT |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 905) | The KB names `explicitBranchRefusal` in `push.ts`, but does not name any caller outside it. | Caller: `src/push.ts:1300` (same file). No caller in another module. | NOT_IN_KB (the KB states no caller set, so "no other caller" cannot be drawn from it) |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 490) | Yes. `sourceRemoveLocked` does not check whether any project is bound to the source, and the code comment notes that other projects may still use the shared clone. | `sourceRemoveLocked` (`src/source.ts:558-687`) has no bound-project check; the only mention is the comment at `:680`. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 573) | `getTodoWriteHintCachePath` points at `<getSessionStateDir()>/<sessionId>-todowrite-hint.json`. | `getTodoWriteHintCachePath` (`src/todowrite-hint.ts:44-46`). | CORRECT |
| 9 | 4 (where data is stored) | 49_Deep_Branches_Round5.md (line 166) | `readUserVotes` parses the votes file without writing. The KB does not say where its path comes from. | `readUserVotes(votePath: string)` (`src/votes.ts:203-205`) reads the file at the path it is given; the caller supplies that path. | PARTIAL (the read-only behaviour and the caller are named; the path parameter is not) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 721) | The KB says `pruneUpvoteLedger` prunes under the lock. It does not say what happens when the lock cannot be taken. | `withVotesLock` (`src/votes.ts:45-70`) returns `{ acquired: false }` after 25 attempts and does not run the mutation. `pruneUpvoteLedger` (`:109-117`) ignores that result, so it returns without error and without pruning; the event is logged at debug. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai push` timing with 1,000 changed files; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 679) | Declined: the repository shows the hint output written to stdout and the cache file, not that the member saw it. | Nothing to verify in the repository: what the member saw is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 5, 7, 8)
- PARTIAL: 1 (row 9)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `explicitBranchRefusal` (row 6).** The KB names the function in `push.ts` but states no caller set (`src/push.ts:1300`).
- **Path parameter of `readUserVotes` (row 9).** The KB does not say the path is supplied by the caller (`src/votes.ts:203-205`).
- **Failure of `withVotesLock` (row 10).** The KB does not say what happens when the lock is not taken: the mutation is skipped and the result is ignored (`src/votes.ts:45-70`, `:109-117`).

## Code observation (not fixed)

`pruneUpvoteLedger` ignores the `acquired: false` result of `withVotesLock`, so a run that cannot take the lock returns normally and prunes nothing. This is the intended "best effort" path as far as the code shows (the function logs at debug and the next run retries), but the KB does not say so. The teamai repo was not changed.

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 274 (50.0%) came immediately before it, so runs 274 and 275 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 276 and 277 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 274 (see the quality report), which this run did not change.
