# K4 E2E validation, run 146

Method: knowledge base only. Start at README.md, follow the routing rules, read only the routed documents. No source repository was read. Questions: `_review/k4-questions-run146.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/import-lock.ts (staleness, takeover); 53_Deep_Branches_Round9.md, "What happens when the lock is held" and "Not verified"; 01_Shared_Utilities_Design.md, Mutual exclusion row | Partly answered: a lock is stale when older than the 2-hour LOCK_TTL_MS, or on the same host when its pid no longer answers; a live run keeps its lock; the deciding function's name is not recorded; the caller holds a separate takeover lock `<lock>.takeover` (20 tries, 50 ms apart) | not checked | pending |
| 2 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, src/ide-history.ts, "Workspace folder" bullet (hashWorkspace, :114 and :116) | hashWorkspace (ide-history.ts:114) uses md5 of realpath(cwd); a non-absolute cwd such as my-project returns null (:116) | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, redact.ts, redactJson bullet (:197-209); 01_Shared_Utilities_Design.md, redact.ts row | redactJson masks strings with patterns off, so it applies only the literal env-secret layer and skips the regex layer that redact also runs; it recurses through arrays and objects, masking keys and values | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 1 Workflow leftovers, cleanUpSucceededRun steps 2 to 3 and edge cases; 35_Module_Detail_Workflow_Core.md, leftovers.ts | After taking the per-run cleanup lock, an unpublished end deletes nothing, and the warning is skipped for not_owner; none of settleSucceeded, deleteBranches or warnNotCleanedUp is called, and the function returns | not checked | pending |
| 5 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 1 sweepLeftovers steps 1 to 6 and edge cases (leftovers.ts:708-711) | Before removeRun: retention due and not already swept, publication not stale, reports not showing it unsettled, not owned by another install inside its 7-day grace, PR and reported branches kept, lock taken and revision unchanged; if listing attempts fails, it warns and skips the run, so removeRun is not called | not checked | pending |
| 6 | 3 (allowed or refused) | 53_Deep_Branches_Round9.md, "What happens when the lock is held", re-entry bullet (import-lock.ts:179, :219) | Partly answered: no ImportLockHeldError; a same-process re-entry is counted and does not refuse; the KB does not record whether the lock file is rewritten | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, redact.ts, collectEnvSecrets bullet (:129-144; name check :135; absolute-path skip :139) | DEPLOY_TOKEN is not in the map: the skip for a value that is an existing absolute path (redact.ts:139) excludes it; the name check at :135 comes first, and SECRET_NAME_PATTERN is not recorded, but either check excludes it | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/import-lock.ts (lock file path :50-53); 53_Deep_Branches_Round9.md, "The lock file" | Directory `<member home>/.teamai/locks/`; file `import-<first 16 hex chars of SHA-256 of the resolved holder path>.lock`; the input is the resolved holder path (the team repo for a team teamwiki, the wiki root for --output) | not checked | pending |
| 9 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md, src/ide-history.ts, index.json and writeIndex bullets (:538, :544) | Partly answered: writeIndex copies the old index.json to `.index_bak.json` before writing; the field holding the message display order is not recorded | not checked | pending |
| 10 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md, src/workbuddy-store.ts bullets (SQL runner :37-59, missing sqlite3 :41; registerWorkBuddySession :151-180) | Partly answered: without sqlite3 the SQL runner returns reason 'sqlite3 CLI not found' (:41); the step never reached is the upsert of workspaces and sessions (ON CONFLICT DO UPDATE, :170-180); the exact value registerWorkBuddySession returns in that case is not recorded | not checked | pending |
| 11 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md, src/ide-history.ts, writeIdeSession bullet (:706-714) | Returns skipped with the message "CodeBuddy IDE storage not found"; the KB does not record the synced or messageCount values | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" table (internals of AI coding tools); 42_Module_Detail_Tool_Packages.md, writeIdeSession bullet (what teamai writes) | Declined: outside the knowledge base. The KB records only how teamai reads and writes CodeBuddy IDE history, and no 'plan' conversation type. This repository alone cannot settle whether the client shows such a conversation, because the client is not in it | not checked | pending |

## KB gaps

1. The name of the function that decides whether an import lock is live or stale and removes it (src/utils/import-lock.ts) is not recorded. The pid-check branch was only partly read in the Round 9 document and is marked "Not verified" there (Q1).
2. Whether a same-process re-entry of `acquireImportLock` rewrites the lock file is not recorded (Q6).
3. The field that holds the message display order in CodeBuddy IDE history (index.json or the message files) is not recorded (Q9).
4. The `synced` and `messageCount` values returned by `writeIdeSession` on the no-storage path are not recorded. The `IdeSyncResult` fields are not listed in any document (Q11).
5. The exact return value of `registerWorkBuddySession` when sqlite3 is missing, and the order between its user_id lookup and the sqlite3 check, are not recorded (Q10).
6. The content of `SECRET_NAME_PATTERN` (redact.ts:59) is not recorded (Q7).
7. The name of the `notPublished` error and the return value of `cleanUpSucceededRun` are not recorded; the KB describes what is deleted and warned, not the return (Q4).
8. The CodeBuddy IDE client's behaviour and its conversation types are outside the KB by design (Q12). The KB has no entry for a 'plan' type.
9. The KB baseline is commit 56fabd9e. No code was checked, as the instructions required, so every answer above is unverified against source.

## Code verification (run 146, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The staleness rules and the `.takeover` lock were stated. The deciding function was not named. |
| 2 | CORRECT | `hashWorkspace` returns null for a non-absolute cwd (`packages/tool-codebuddy/src/ide-history.ts:114-116`). The answer's md5-of-realpath detail was not verified. |
| 3 | CORRECT | `redactJson` masks with patterns off, so the regex layer is skipped (`packages/shared/src/redact.ts:199`). |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | The sweep checks were listed. Not verified in this pass. |
| 6 | PARTIAL | No `ImportLockHeldError` on a same-process re-entry was stated. The code counts the re-entry (`src/utils/import-lock.ts:177-180`). Whether the lock file is rewritten was declined. |
| 7 | CORRECT | A value that is an existing absolute path is skipped (`packages/shared/src/redact.ts:139`), so `DEPLOY_TOKEN` is not in the map. |
| 8 | CORRECT | `<member home>/.teamai/locks/import-<16 hex>.lock`, hashed from the resolved holder (`src/utils/import-lock.ts:50-53`). |
| 9 | PARTIAL | The `.index_bak.json` backup was stated. The display-order field was declined. |
| 10 | PARTIAL | The missing-sqlite3 reason and the upsert step were stated. The return value was declined. |
| 11 | PARTIAL | The skipped message `CodeBuddy IDE storage not found` is right (`packages/tool-codebuddy/src/ide-history.ts:713`). The `synced` and `messageCount` values were declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q2, Q3, Q7, Q8), PARTIAL 6/12 (Q1, Q5, Q6, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q4), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
