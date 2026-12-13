# teamai validation questions, run 275

Method: the candidate files were chosen by a fixed seed (`random.seed(275)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 274 (50.0%). Run 275 is the first of a new pair candidate only if run 276 is also at or above 80%.

Chosen files: `src/todowrite-hint.ts`, `src/votes.ts`, `src/workflow-commands.ts`, `src/codex-project-trust.ts`, `src/recall-adoption.ts`, `src/source.ts`, `src/import.ts`, `src/push.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `shouldSkipTodoWriteHint`, and what does it decide? |
| 2 | 1 (component responsibility) | Which module exports `creditAdoptedDocs`, and what does it credit? |
| 3 | 1 (component responsibility) | Which module exports `codexTrustFix`, and what does it fix? |
| 4 | 1 (component responsibility) | Which module exports `getSourceManifestPath`, and what does it locate? |
| 5 | 2 (call relationships) | Which module calls `recordToolCall`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `explicitBranchRefusal`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `sourceRemove` remove a source that other installations still use? |
| 8 | 4 (where data is stored) | Where does `getTodoWriteHintCachePath` point? |
| 9 | 4 (where data is stored) | Where does `readUserVotes` read the votes file from? |
| 10 | 5 (error or failure) | What does `pruneUpvoteLedger` do when the votes lock cannot be taken? |
| 11 | 6 (knowledge boundary) | How long does `teamai push` take for a branch with 1,000 changed files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a TODO hint was shown to the member? |
