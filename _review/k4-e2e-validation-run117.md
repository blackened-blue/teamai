# K4 E2E validation, run 117

Method: answers come from the knowledge base alone, starting at `README.md` and following its routing rules to the CLI behaviour documents (17, 18, 20) and the module index and detail documents (22, 23, 28, 33, 34, 39). No source repository was read. Where the knowledge base does not cover a point, the answer says so.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 20 §6 review; 34 `review-cmd.ts`; 23 row `review-store.ts` | Auto-apply is gated in `src/review-cmd.ts` (`applyOne`, "does not support auto-apply" at :143-145). The legacy-line conversion is in `src/review-store.ts`, which "normalizes entries written in the older format", but the function name is not given. Partly answered. | not checked | pending |
| 2 | 1 (component responsibility) | 33 `members.ts` (`getMemberConfig`, `readMemberConfig`, `memberReadRoots`); 17 §8 | Declined: `mergeMemberConfig` does not appear in any routed document. The knowledge base covers only the read functions in `src/members.ts`, so the default role and the save path cannot be answered. | not checked | pending |
| 3 | 1 (component responsibility) | 39 `src/pkg/manifest.ts` and `src/pkg/commands.ts`; 28 index rows | `src/pkg/manifest.ts` loads, saves and hashes `teamai.yaml` and `teamai.lock`; `src/pkg/commands.ts` runs the adapters during install (`pkgInstall` creates `NpmAdapter` and `ClaudePluginAdapter`, :224-225). | not checked | pending |
| 4 | 2 (call relationships) | 20 §6 writes table; 34 `review-store.ts` and `review-cmd.ts` | Partly answered: the pending file is rewritten atomically under `<file>.lock` (`review-store.ts:218-221`, `:274-291`), but the function that removes the item is not named. The target-file write (`review-cmd.ts:159-172`) is listed without the lock, so whether it is inside the lock is not stated. | not checked | pending |
| 5 | 2 (call relationships) | 17 §10.2; 34 `scope-selection.ts`; 33 `projects-cmd.ts` | `projects set` saves the selection to the scope config through `saveScopeSelection` (called at `projects-cmd.ts:156`). That function sets `lastPullRev` to null in the scope state, so the next pull is a full sync (`scope-selection.ts:23-25`). | not checked | pending |
| 6 | 3 (allowed or refused) | 20 §6 options, exit codes and all-apply output | The default `--max-risk` is medium, so a high-risk item is not applied and is printed as `○ skipped <id> (kind=codebase-section, risk=high)`. The comparison rule is not spelled out in the document, so this is an inference from the default. | not checked | pending |
| 7 | 3 (allowed or refused) | 17 §10.2 | The unknown id is refused with `Unknown project "<id>". Valid projects: ...` and exit 1 (`projects-cmd.ts:137-138`). The refusal comes before the save at :156, so the valid id is probably not saved, but the document does not state it. | not checked | pending |
| 8 | 4 (where data is stored) | 20 §6 writes table; 34 `review-store.ts` | The file is `.teamai/pending-review.jsonl` under the current working directory, which is `./.teamai/pending-review.jsonl` relative to the command's directory. The team repo clone is not the source. | not checked | pending |
| 9 | 4 (where data is stored) | 22 row `src/members.ts`; 17 §8; 33 `members.ts` | The reports-branch copy is read first, because `memberReadRoots` puts the primary root first. The document does not say whether the listing shows one copy or both when the names match. Partly answered. | not checked | pending |
| 10 | 5 (error or failure) | 20 §6 apply refusals, writes and exit table | The item stays in `pending-review.jsonl`; the output is `kind domain-drift does not support auto-apply; please handle manually`, shown as `[review] apply failed: <id> — <reason>`; exit 0. | not checked | pending |
| 11 | 5 (error or failure) | 17 §8 members table | An unparsed file prints the warning `Invalid member file: <file>` and the command exits 0, not non-zero. The document does not say whether that file is counted in the `Team members (N)` header. Partly answered. | not checked | pending |
| 12 | 6 (knowledge boundary) | README "Explicitly not covered" and cognitive boundary; 17 "Not verified" | Declined: the knowledge base has no timing data and states that performance and latency figures are not covered. It also says no command was executed, so no run time can be reported from it. | not checked | pending |

## KB gaps

- **Member config save path (No. 2):** `mergeMemberConfig` and the function that saves a member config are absent from all routed documents. Only the read side of `src/members.ts` is covered.
- **Apply and removal internals (No. 1, No. 4):** the function that removes an applied item from `pending-review.jsonl` is not named. It is also not stated whether the target-file write happens under the lock.
- **Legacy-format conversion (No. 1):** the index row for `review-store.ts` says it normalizes older entries, but the module detail for that file does not describe the normalization or name its function. The two documents do not fully agree.
- **`--max-risk` rule (No. 6):** the default is documented, but the comparison that decides a skip is not written out.
- **Members listing (No. 9, No. 11):** duplicate-name handling is not documented, and it is not stated whether an invalid file counts toward `Team members (N)`.
- **Mixed-id `projects set` (No. 7):** the document gives the refusal and the save line numbers, but does not say outright that a partial selection is never saved.
- **Runtime timing (No. 12):** the knowledge base is static, and it is out of scope for timing. Measuring the 500-item run needs a real run of the CLI, which this knowledge base cannot provide.
- **Source check:** the answers use the knowledge base at baseline `56fabd9e`. Per the task rules, no source was read, so the "Code verification" column is left as "not checked".

## Code verification (run 117, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The auto-apply gate is in `applyOne` (`src/review-cmd.ts:141-145`), and the kind check is `codebase-section`. The legacy-line conversion function in `review-store.ts` was not named. |
| 2 | NOT_IN_KB | Declined. |
| 3 | CORRECT | `src/pkg/commands.ts` creates the adapters (`NpmAdapter` at `:224`, `ClaudePluginAdapter` at `:225`), and `src/pkg/manifest.ts` owns the manifest and lock. |
| 4 | PARTIAL | The atomic rewrite under the lock is right. The removing function was not named, and the lock scope of the target write was declined. |
| 5 | CORRECT | `saveScopeSelection` is called at `src/projects-cmd.ts:156`, and it sets `lastPullRev` to null (`src/scope-selection.ts:20-26`). |
| 6 | PARTIAL | The skip output was inferred from the default `--max-risk`, not from a verified comparison. |
| 7 | PARTIAL | `Unknown project "<id>"` with exit 1 is right (`src/projects-cmd.ts:137-138`). The answer hedged on whether the valid id is saved. |
| 8 | CORRECT | The path is `.teamai/pending-review.jsonl`, relative to the working directory (`src/review-store.ts:51`). |
| 9 | PARTIAL | The reports-first root is named. Duplicate-name handling was not answered. |
| 10 | PARTIAL | The domain-drift message is exact (`src/review-cmd.ts:144`). The exit status was not verified. |
| 11 | PARTIAL | `Invalid member file: <file>` is a warning (`src/members.ts:179`). The header count was not answered. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q3, Q5, Q8), PARTIAL 7/12 (Q1, Q4, Q6, Q7, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q2), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
