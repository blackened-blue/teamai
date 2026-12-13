# K4 E2E validation, run 181

Questions: `_review/k4-questions-run181.md` (12). Answered from the knowledge base only, starting at `README.md` and following its routing rules. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `34_Module_Detail_Root_C.md` §review-store.ts (Reads, Writes, Lock); `81_Deep_Branches_Round37.md` §3 | Partial: the KB says every write runs under `${filePath}.lock` (100 attempts, 50 ms apart; `review-store.ts:225-231`), and that `loadPendingReview` (`:176-178`) reads with no lock. It does not list the lock per function; `appendPendingReview` is covered only by the "every write" wording. | not checked | pending |
| 2 | 1 (component responsibility) | `34_Module_Detail_Root_C.md` §role-assignments.ts (Source of truth); `74_Deep_Branches_Round30.md` §1 | `loadRoleAssignments` reads `manifest/members.yaml` at the fetched default branch (`membersAtFetchedTip`, `role-assignments.ts:168`, `:172-176`); the working tree is used only when no fetched default branch exists. So an uncommitted clone edit is not what gets read. The git call itself is not traced. | not checked | pending |
| 3 | 1 (component responsibility) | `49_Deep_Branches_Round5.md` §5 (Writer, Reader); `15_Additional_Modules_Design.md` §1 (auto-upvote); `34_Module_Detail_Root_C.md` §votes.ts; `23_Module_Index_Root_C.md` | Partial/declined: the KB names `incrementRecalled` (`votes.ts:242-256`) as the votes-file writer on the recall path, and `readUserVotes` (`:203-205`) as a read-only parser. The function that decides whether a doc is already credited for a session is not named in `votes.ts`; `durableCredits` in `recall-adoption.ts` reads those credits. `withVotesLock` appears only in the index (`votes.ts:45`); the KB says every mutation takes `${votePath}.lock` (`:50`), and a busy lock means the mutation is not applied. `incrementUpvoted` is not in the KB. | not checked | pending |
| 4 | 2 (call relationships) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §6 (Options, Writes); `81_Deep_Branches_Round37.md` §2h; `34_Module_Detail_Root_C.md` §review-cmd.ts | Partial: `reviewCmd` (`review-cmd.ts:192`) loads the queue (`:202`), then `applyReview` (`:180-185`) calls `applyOne` (`:138-178`), which checks kind, section, target file and content, then `patchManagedSection` (`:167`). The target file is written at `:172` unless dry run. On success, `decidePendingReview` (`review-store.ts:274-291`) rewrites the queue under the lock via `writePendingReview` (`:218-221`). `removePendingReview` (`:293-294`) is named but its link to the apply path is not recorded. Only the target file and the queue are written. | not checked | pending |
| 5 | 2 (call relationships) | `74_Deep_Branches_Round30.md` §1 (callers); `34_Module_Detail_Root_C.md` §role-assignments.ts (callers) | Partial: the KB names `src/init.ts:493-503`, `src/config.ts:158-169` and `src/review-branch.ts:1617` as callers of `resolveAssignedRoles` and `loadRoleAssignmentsIfPresent` together, without saying which calls which. The second argument is not recorded for any caller. Line ranges differ between `34` (`init.ts:503`, `config.ts:169`) and `74`. | not checked | pending |
| 6 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §6 (Options, Output); `16_CLI_Command_Reference.md` (review row); `81_Deep_Branches_Round37.md` §2h | Declined for the selection rule: the KB gives the default `--max-risk medium` and the output `○ skipped <id> (kind=<k>, risk=<r>)`, but does not state which kinds or risk levels `--all-apply` applies or skips. Known per item: a kind other than `codebase-section` is refused with "does not support auto-apply; please handle manually". | not checked | pending |
| 7 | 3 (allowed or refused) | `74_Deep_Branches_Round30.md` §1 (lookup, case check) | Refused. The check is `validateAssignments` (`src/role-assignments.ts:72-86`), which rejects keys that differ only by case when the file loads. The reason text is not recorded in the KB. | not checked | pending |
| 8 | 4 (where data is stored) | `34_Module_Detail_Root_C.md` §review-store.ts (Path, Lock); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §6 (Writes); `81_Deep_Branches_Round37.md` §3 | Answered: the queue is `<cwd>/.teamai/pending-review.jsonl`, where cwd is `process.cwd()` (`review-cmd.ts:193`). The lock file is `<pending file>.lock`, that is `.teamai/pending-review.jsonl.lock` under cwd. | not checked | pending |
| 9 | 4 (where data is stored) | `49_Deep_Branches_Round5.md` §5 (Path pattern); `49_Deep_Branches_Round5.md` line 175 (getDataHome note) | Answered with a caveat: `~/.teamai/user-votes/<username>.yaml` (`getUserVotesDir`, `src/types.ts:2914-2915`, fallback `:2931`) for user scope, where dataHome equals `~/.teamai`. The KB says the scope-specific `getDataHome` resolution was not traced. This rests on one round's notes. | not checked | pending |
| 10 | 5 (error or failure) | `34_Module_Detail_Root_C.md` §review-store.ts (Reads, Writes); `81_Deep_Branches_Round37.md` §2h; `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §6 (Writes) | Partial, with an inference: the KB says an invalid JSON line is logged at debug level and skipped on read, `decidePendingReview` writes the store only on success, and `writePendingReview` rewrites the whole file atomically. The KB does not say whether the rewrite keeps unparsed lines, so whether the invalid line survives the reject is not verified. | not checked | pending |
| 11 | 5 (error or failure) | (a) `34_Module_Detail_Root_C.md` §role-assignments.ts (Source of truth, Defaults and absence); `74_Deep_Branches_Round30.md` §1 (Where the file is missing). (b) `33_Module_Detail_Root_B.md` "Verified names" (config.ts:323) | (a) Answered: `null`. The loader reads the fetched default branch, where the file is absent; that throws `RoleAssignmentsNotFoundError` (`role-assignments.ts:182`), and `loadRoleAssignmentsIfPresent` returns `null` (`:201-208`). (b) Declined: the KB has no record of how `config.ts` handles a `members.yaml` that fails to parse or which roles apply then. The only config failure recorded is for `teamai.yaml` (`config.ts:323`, logs and returns null), which is a different file. | not checked | pending |
| 12 | 6 (knowledge boundary) | `01`-`81` documents: `README.md` "Explicitly not covered" (Performance, load and latency figures; Runtime behaviour not verified by running the CLI) | Declined: the KB records no measured timing for `acquireLock` and excludes performance figures and unverified runtime behaviour. It gives the code-level lock settings only (100 attempts, 50 ms apart; `review-store.ts:226-227`), which are not a measurement. | not checked | pending |

## KB gaps

- Q3: the votes.ts function that decides whether a doc is already credited for a session is not named; `incrementUpvoted` is absent; the upvote writer (`votes.ts:882-888`) has no function name; `withVotesLock` is named only in the index.
- Q4: the link from `applyOne`/`reviewCmd` to `removePendingReview` (`review-store.ts:293-294`) and the call order are not recorded. `20` cites `:293-295` and `81` marks it as not verified.
- Q5: the callers of `loadRoleAssignmentsIfPresent` are not separated from those of `resolveAssignedRoles`, and the second argument is not recorded anywhere. `34` and `74` disagree on call-site line numbers.
- Q6: the `--all-apply` selection rule (which kinds and risk levels are applied or skipped) is not recorded.
- Q7: the exact error text for case-duplicate keys in `members.yaml` is not recorded.
- Q9: the no-`dataHome` default for each scope is traced only in one round's notes (`getDataHome`, `src/types.ts:3876-3884`, marked not traced per scope).
- Q10: whether `writePendingReview` keeps unparsed lines is not stated.
- Q11(b): config.ts behaviour on an unparsable `members.yaml`, and the roles held in that case, are not recorded.
- Q12: no measured timing exists in the KB, by design (performance figures are out of scope).
- Q3 and Q4: `appendPendingReview` lock coverage is inferred from the "every write" wording, not stated per function.

## Code verification (run 181, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The queue lock on writes and the unlocked read were stated. The per-function lock list was not given. |
| 2 | PARTIAL | The fetched-default-branch read was stated. Not verified in `src/role-assignments.ts`. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The apply chain (`applyOne`, `patchManagedSection`, `decidePendingReview`) was stated. The `removePendingReview` link was not settled. |
| 5 | NOT_IN_KB | Declined. The second argument was not recorded. |
| 6 | PARTIAL | Only `codebase-section` items are auto-applied, and other kinds are refused (`src/review-cmd.ts:144`, `:205`). The risk filter `riskAtMost(item.risk, maxRisk)` with default `medium` (`:194`, `:205`) was not stated. |
| 7 | PARTIAL | The case-duplicate check exists in `src/role-assignments.ts:72-86` and throws an invalid manifest error. The answer declined the exact text. |
| 8 | CORRECT | The queue is `<cwd>/.teamai/pending-review.jsonl` with `cwd = process.cwd()` (`src/review-cmd.ts:193`, `src/review-store.ts:51`). |
| 9 | CORRECT | User-scope votes are in `getTeamaiHomeDir()/user-votes` (`src/types.ts:2915`), which is `~/.teamai/user-votes`. |
| 10 | PARTIAL | Invalid JSON lines are caught on read (`src/review-store.ts:197-198`). Whether the rewrite keeps them was not settled. |
| 11 | PARTIAL | Part (a) is plausible but was not verified. Part (b) was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q8, Q9), PARTIAL 7/12 (Q1, Q2, Q4, Q6, Q7, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q3, Q5), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
