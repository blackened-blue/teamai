# teamai validation questions, run 181

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/review-store.ts`, which exported functions take the pending-review file lock before they touch `.teamai/pending-review.jsonl`, and which function reads that file without taking the lock? |
| 2 | 1 (component responsibility) | In `src/role-assignments.ts`, when a git-backed team repo has a fetched default branch, which copy of `manifest/members.yaml` does `loadRoleAssignments` read? Why does an uncommitted edit to that file in the clone have no effect on the result? |
| 3 | 1 (component responsibility) | In `src/votes.ts`, which function decides whether a doc id is already credited for a session, which function writes the votes file, and what does `withVotesLock` contribute to `incrementUpvoted`? |
| 4 | 2 (call relationships) | Trace what `teamai review <id> --apply` does, without `--dry-run` or `--json`, from `reviewCmd` in `src/review-cmd.ts` through `src/review-store.ts`. Name the functions in call order, and say which of them writes the target section file and which rewrites the queue file. |
| 5 | 2 (call relationships) | Excluding test files and `src/role-assignments.ts` itself, which modules in `src/` call `loadRoleAssignmentsIfPresent`? For each, say whether it passes the team repo descriptor as the second argument. |
| 6 | 3 (allowed or refused) | `teamai review --all-apply` runs with no `--max-risk` flag. Which pending items does it apply, and which does it skip? Consider the item kind and the risk level of each. |
| 7 | 3 (allowed or refused) | A `manifest/members.yaml` lists both `Alice` and `alice` as keys under `members`. Does `loadRoleAssignments` accept the file? If it refuses it, name the check that refuses it and the reason it gives. |
| 8 | 4 (where data is stored) | Relative to the working directory that `teamai review` uses, where is the pending-review queue file kept? What is the path of the lock file used while the queue is rewritten? |
| 9 | 4 (where data is stored) | For a user-scope configuration with no `dataHome` set, in which directory does teamai keep a member's local votes file `<username>.yaml`? Give the directory path in terms of the user's home directory. |
| 10 | 5 (error or failure) | A `pending-review.jsonl` holds two valid items and one line that is not valid JSON. The user runs `teamai review <first-valid-id> --reject`. Afterwards, which lines remain in the file, and is the invalid line still there? Explain from the code. |
| 11 | 5 (error or failure) | (a) The team repo has `manifest/members.yaml` only as an uncommitted file in the clone, while `origin/<default>` exists and does not contain it. What does `loadRoleAssignmentsIfPresent` return? (b) A `members.yaml` that exists in the fetched default branch fails to parse. What does config loading in `src/config.ts` do about it, and which roles does the member hold for that run? |
| 12 | 6 (knowledge boundary) | On this machine, what is the measured wall-clock time in milliseconds of one `acquireLock` call on the pending-review lock path when no lock exists there? Report a value from an actual run, not an estimate from the code. |
