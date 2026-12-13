# K4 end-to-end validation, run 158

Source: knowledge base only (README routing, then the documents below). No source repository was read. Questions: `_review/k4-questions-run158.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (webhook rows); 34_Module_Detail_Root_C.md §webhook-formatters.ts and §webhook.ts | Feishu, WeCom and generic bodies are built in webhook-formatters.ts (formatFeishuMessage :25, formatWecomMessage :75, formatGenericJson :122), chosen by formatMessage in webhook.ts (:129-137); HMAC signing and the retry loop are in sendToEndpoint (webhook.ts:51; HMAC :68-75, retries :80-121, inferred from line ranges). The KB gives no formatter parameter list, so it does not say whether the secret reaches the formatter. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md §lookpath.ts | candidateNames (lookpath.ts:44-64) decides the names: on Windows each PATHEXT extension in exact, lower and upper case, otherwise only bin. isPresent (:66-78) decides presence: a regular file via statSync, plus an X_OK access check only when requireExecute is set (:72), which is where non-Windows execute permission is checked. The KB does not say whether findOnPath sets requireExecute. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md §entries-under.ts | A symbolic link to a folder is listed as an entry and not entered; the helper descends only when entry.isDirectory() is true (:21). | not checked | pending |
| 4 | 2 (call relationships) | 34_Module_Detail_Root_C.md §webhook.ts; 71_Deep_Branches_Round27.md §4a; 18_CLI_Behaviour_Machine_and_Hooks.md (webhook triggers) | sendWebhookEvent (hook-handlers.ts:1302-1324) calls sendWebhook. The KB records no loadWebhookConfig call on that path. sendWebhook calls autoDetectInit only when no config is given (webhook.ts:16-19). loadWebhookConfig throws "No usable team config" (webhook.ts:154). The KB records a swallowing catch only for push and pull (notifyWebhook, index.ts:104-112), not for the hook path, and states no exit code for it. | not checked | pending |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md §webhook.ts; 18_CLI_Behaviour_Machine_and_Hooks.md (teamai webhook test) | testWebhook (webhook.ts:170) filters endpoints by --url only (:173-175). The KB does not say it calls sendWebhook. The HTTP send is sendToEndpoint (:51), with event webhook-test (:189-196). The KB shows no events-list filter on the test path; this is inferred from the filter lines, not stated. | not checked | pending |
| 6 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md (teamai webhook test, output and exit codes); 34_Module_Detail_Root_C.md §webhook.ts | No request is sent. When no endpoint matches --url, the command prints the warning "No webhook endpoints configured." and exits 0 (webhook.ts:173-186). | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md §lookpath.ts | No. findOnPath returns null for any bin that fails SAFE_BIN_RE (/^[A-Za-z0-9][A-Za-z0-9._-]*$/, :31), checked at :104 before any directory is scanned, so both ../tool and bin/tool return null. | not checked | pending |
| 8 | 4 (where data is stored) | 49_Deep_Branches_Round5.md §5 (recall per-scope state file); 34_Module_Detail_Root_C.md §votes.ts | Stored in the member's votes file `<votes dir>/<username>.yaml` (project and workspace: `<dataHome>/votes/`; user scope: `~/.teamai/user-votes/`) as the field upvotedSessions of UserVotesV2 (types.ts:2880-2884). Entries are dropped by the one-day LEDGER_TTL_MS (votes.ts:75) through pruneLedger and pruneUpvoteLedger. The KB does not name the timestamp that starts the window. | not checked | pending |
| 9 | 4 (where data is stored) | 15_Additional_Modules_Design.md §recall (votes read path); 10_Hooks_Design.md (hook handler table, votes sync row) | Partial. The KB has a votes-sync handler (gitOnly, stop and session-end rows) and says readIndexVoteFiles (votes.ts:648-720) reads votes/*.yaml from the reports ref on origin and adds the member's undelivered deltas. It does not name syncVotesToTeam, does not state which file the sync writes, and does not say what happens to the local deltas after a successful sync. | not checked | pending |
| 10 | 5 (error or failure) | 71_Deep_Branches_Round27.md §4a (webhook delivery retries); 34_Module_Detail_Root_C.md §webhook.ts | Two HTTP requests. Attempt 0 gets 429, which is retried (only other 4xx codes skip retry); the wait is 2^0 × 1000 = 1000 ms (webhook.ts:115-117); attempt 1 gets 200. The default is retries 3, so up to four requests in all. The KB does not record sendToEndpoint's return value; the success path logs at debug level (:93-94). | not checked | pending |
| 11 | 5 (error or failure) | 15_Additional_Modules_Design.md §recall (auto-upvote); 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.4 (recall feedback) | Partial. incrementUpvoted is not in the KB. The nearest path is autoUpvote, then incrementRecalled (votes.ts:242-270). A busy lock returns false, the bump is skipped and logged at debug level (recall.ts:850-862). Recall never changes upvoted_count. The KB does not say whether the skipped credit is recorded in the session ledger or retried later. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md §Explicitly not covered (third-party and git host behaviour); 71_Deep_Branches_Round27.md §4a | Declined for the Feishu API error code: the vendor's API behaviour is outside the KB. For teamai's side: the KB records that the failure text is the status code, a timeout, or the error message (webhook.ts:105-108), and does not record reading the response body. | not checked | pending |

## KB gaps

1. Formatter parameters: the KB lists the formatter names but not their inputs, so it cannot say whether the webhook secret reaches body formatting (23, 34).
2. Hook path for webhooks: no record that sendWebhookEvent calls loadWebhookConfig, how a throw on the hook path is caught, or whether it changes an exit code (10, 34, 18).
3. testWebhook: no record whether it calls sendWebhook, and no return value recorded for sendToEndpoint (34, 71).
4. findOnPath: no record whether it passes requireExecute to isPresent (41).
5. Windows PATHEXT: no record of the fallback list used when PATHEXT is unset, or which of DEFAULT_WIN_PATHEXT and WIN_EXEC_EXTENSIONS candidateNames uses (41).
6. Upvote ledger: the timestamp that starts the one-day window is not recorded; schema fields after upvotedSessions were not read (49 §5, 34 votes.ts).
7. Votes sync: syncVotesToTeam is not named anywhere in the KB; the write path and the handling of local deltas after a successful sync are missing (10, 15).
8. incrementUpvoted: not named in the KB; what happens to a skipped credit after a busy lock is not recorded (15, 20).
9. Routing: the README routing table has no row for webhooks. The answers came from the module index (23) and module detail (34), not from a component document, so rule 1 did not apply directly.
10. Feishu, WeCom and other vendor APIs: outside the KB by design (README cognitive boundary), so Q1 and Q12 vendor-side parts cannot be answered from it.

## Code verification (run 158, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The formatter names are right (`src/webhook-formatters.ts:25`, `:75`, `:122`), and each takes a `WebhookPayload`, so the secret is not passed to them. The answer declined that part. |
| 2 | PARTIAL | `candidateNames` and `isPresent` are right. `requireExecute` is set to `platform !== 'win32'` (`packages/shared/src/lookpath.ts:107`), which the answer did not state. |
| 3 | CORRECT | A symlink to a folder is listed and not entered. The descent test is `entry.isDirectory()` (`packages/shared/src/entries-under.ts:21`). |
| 4 | PARTIAL | `sendWebhookEvent` calls `loadWebhookConfig` (`src/hook-handlers.ts:1312`) before `sendWebhook` (`:1324`). The answer said the KB records no `loadWebhookConfig` call. The exit-code path was not answered. |
| 5 | PARTIAL | The test event is `webhook-test` (`src/webhook.ts:189-196`). `sendWebhook` filters by `ep.events` (`:36`). The answer declined whether `testWebhook` calls `sendWebhook`. |
| 6 | CORRECT | With no matching endpoint, `testWebhook` prints `No webhook endpoints configured.` and returns with no request (`src/webhook.ts:184-186`). |
| 7 | CORRECT | `SAFE_BIN_RE` is checked first and rejects separators, so `findOnPath` returns null (`packages/shared/src/lookpath.ts:31`, `:104`). |
| 8 | PARTIAL | The field `upvotedSessions` and the one-day TTL (`src/votes.ts:75`) are right. The clock is the stored timestamp compared with `now` (`src/votes.ts:97`), which the answer did not name. |
| 9 | NOT_IN_KB | `syncVotesToTeam` is not in the KB. |
| 10 | PARTIAL | Two requests and a 1000 ms wait (`src/webhook.ts:80`, `:114-117`) are right. The return value was not answered. |
| 11 | NOT_IN_KB | The answer used `recall.ts` and `incrementRecalled`, not `incrementUpvoted`, which is at `src/votes.ts:286`. The skipped-credit path was not answered. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q3, Q6, Q7), PARTIAL 6/12 (Q1, Q2, Q4, Q5, Q8, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q9, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
