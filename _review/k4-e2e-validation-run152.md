# K4 E2E validation, run 152

Answers come from the knowledge base alone, routed from README.md (baseline `56fabd9e`). No source file was read. "Partial" means the KB covers part of the question and the rest is declined.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (leave as 'not checked') | Result (leave as 'pending') |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, sections `src/stdout.ts` (`stoppedOnUsageLimit` :47, `ErrorKind` :44) and `src/usage-limit.ts` (`isUsageLimitText` :10); 29_Module_Index_Packages_A.md, tool-core rows. Partial: `stoppedOnUsageLimit(report, text)` in stdout.ts decides from the report and its error text, and `isUsageLimitText(text)` in usage-limit.ts matches the text. The KB names only one decider and does not describe two branches split by `errorKind`, so that split is declined. | not checked | pending |
| 2 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Main steps, Failure and refusal cases, Files read and written). `liveRoles` (checkout-roles.ts:46-51) drops entries whose copy path no longer exists. It runs inside each write: `recordCheckoutRole` (:68) and `clearCheckoutRole` (:93). The KB says `withCheckoutRole` does not prune on read, so reading never calls it. | not checked | pending |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (autocompact-reconcile.ts row); 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (Lock and record). Partial: the component is autocompact-reconcile.ts (C9 Tool adapters) and the locked entry is `reconcileAutoCompactLocked`, which returns `null` and writes nothing when another process holds the lock. The KB names no save function and no condition for rewriting the record, so that part is declined. | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Apply withCheckoutRole; Corrupt file, on read); 32_Module_Detail_Root_A.md, section checkout-roles.ts (Apply on load). Partial: for a project config with `projectRoot`, `withCheckoutRole` calls `readCheckoutRoles`, then `warnOnce` (checkout-roles.ts:113) if the file is unreadable, and replaces `stepRole` with the recorded role or removes it (:118-120). The KB gives no full ordered callee list. The read step opens `<data home>/checkout-roles.json`. For a project config the data home is `getDataHome(config)`, per 08_Workflow_Engine_Design.md (data home rule) and 39_Module_Detail_Session_Flow_Pkg.md (line 71). | not checked | pending |
| 5 | 2 (call relationships) | 30_Module_Index_Packages_B.md (`src/headless.ts`, `spawnHeadless`, `runTool`); 42_Module_Detail_Tool_Packages.md, section tool-launch `src/call-launch.ts` (`runHeadless` :34; caller `runHeadless` from `runTool` at headless.ts:39); 35_Module_Detail_Workflow_Core.md, State paths (headless.ts:25 calls `recordGroup`); 41_Module_Detail_Packages_Core.md, Group records. Partial: `runTool` reaches `runHeadless`, which starts a process through `start`. The KB says headless.ts:25 calls `recordGroup`. It does not give the two conditions, and it does not trace from `runHeadless` to the spawn. Also conflicting: 41 lists the only `recordGroup` caller as `src/workflow/runtimes/host.ts:194`. | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Apply withCheckoutRole); 15_Additional_Modules_Design.md (line 220). Only a project config with a `projectRoot` is affected (checkout-roles.ts:108). By that statement, a user-scope config passes through `withCheckoutRole` unchanged, so its `stepRole` is still there. This is an inference from the KB's statement, not a documented return value. | not checked | pending |
| 7 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Write `recordCheckoutRole`; Failure and refusal cases; the line 134 answer). The KB lists no path-existence refusal. The only refusals are an unreadable file and a busy lock. The entry is written because the key falls back to the resolved path. A later write from any copy drops it, since `liveRoles` runs first in every write. | not checked | pending |
| 8 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (What the module owns; Files read and written); 08_Workflow_Engine_Design.md (data home rule, line 79); 39_Module_Detail_Session_Flow_Pkg.md (line 71). The mapping is in `<data home>/checkout-roles.json`, where the data home is `config.dataHome` or, without one, `<projectRoot>/.teamai` for project scope. The writers' lock is `checkout-roles.json.lock`. | not checked | pending |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (Lock and record); 21_Module_Index_Root_A.md. Partial: `reconcileAutoCompactLocked` locks `<autoCompactRecordPath()>.lock`, a lock file beside the record. The KB never gives the record's file name or directory, so that part is declined. | not checked | pending |
| 10 | 5 (error or failure) | 39_Module_Detail_Session_Flow_Pkg.md (`INTERVENTION_SCAN_MAX_BYTES`, and `unreadable()` in step-usage.ts:41-42); 42_Module_Detail_Tool_Packages.md, section `src/step-usage.ts` (`StepUsage` :28, `stepUsage` :67); 41_Module_Detail_Packages_Core.md (`sessionUsage`). Partial: the limit is 50 MiB (`INTERVENTION_SCAN_MAX_BYTES`, tokens.ts:101), and `unreadable()` returns an error for an over-limit transcript. The KB does not state the exact value `stepUsage` returns in that case. It says only that `StepUsage` is measured or unmeasured with a cause, and that a step never reports zero for a missing read. | not checked | pending |
| 11 | 5 (error or failure) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Corrupt file, on read; Corrupt file, on write). A non-role value makes `readCheckoutRoles` return unreadable (checkout-roles.ts:38). The write then returns `{ kind: 'unreadable', file, error }` and does not touch the file (:67). The roles file is not rewritten. | not checked | pending |
| 12 | 6 (knowledge boundary) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (`checkoutKeyOf`, checkout-roles.ts:54-55); 15_Additional_Modules_Design.md (line 220). Declined for the error code: `fs.promises.realpath` is Node's standard library and the KB does not document its error codes. For the key, the KB says `checkoutKeyOf` returns the resolved path when `realpath` fails, but not whether that is the link's own path or its target, so the exact string is not stated. | not checked | pending |

## KB gaps

- **Q1:** `stoppedOnUsageLimit` (stdout.ts:47) is listed, but its body is not documented. The KB does not say how an `errorKind` present or absent splits the decision.
- **Q3:** No save function is named for the autocompact record, and no condition for rewriting it is documented.
- **Q4:** No ordered callee list for `withCheckoutRole`. The copy key lookup is not explicitly tied to it.
- **Q5:** Conflict between 35 (`recordGroup` called from headless.ts:25) and 41 (only caller is host.ts:194). No conditions for the call are documented, and the path from `runHeadless` to the spawn is not traced.
- **Q8:** The scope-dependent data home for `checkout-roles.json` is taken from 08 and 39, not from the checkout-roles section itself.
- **Q9:** `autoCompactRecordPath()` is named, but the record's file name and directory are absent.
- **Q10:** The exact return value of `stepUsage` for an over-limit transcript is not documented.
- **Q12:** The KB does not cover Node `fs.promises.realpath` error codes. It also does not say whether the resolved path fallback is the link path or its target.

## Code verification (run 152, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `stoppedOnUsageLimit` and `isUsageLimitText` were named. The split by `errorKind` was declined. |
| 2 | CORRECT | `liveRoles` drops entries whose copy path no longer exists (`src/checkout-roles.ts:46-51`) and runs inside writes. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The `readCheckoutRoles` and `warnOnce` steps were named. The full callee order was declined. |
| 5 | PARTIAL | `runTool` to `runHeadless` was named. The two `recordGroup` conditions were declined. |
| 6 | INCORRECT | `withCheckoutRole` removes `stepRole` before returning, and a non-project config returns the stripped copy (`src/checkout-roles.ts:106-108`: `const { stepRole: _previous, ...member } = config;` then `return member`). The answer said the `stepRole` remains, which is wrong. |
| 7 | PARTIAL | The no-path-existence refusal and the later prune by `liveRoles` were stated. The write itself was not verified here. |
| 8 | CORRECT | The mapping is in `checkout-roles.json` under the data home, locked by `${file}.lock` (`src/checkout-roles.ts:62`, `:86`). |
| 9 | NOT_IN_KB | Declined. |
| 10 | PARTIAL | The 50 MiB limit was stated. The return value was declined. |
| 11 | CORRECT | A non-role value makes `readCheckoutRoles` return `unreadable` (`src/checkout-roles.ts:38`), so the write does not rewrite the file. |
| 12 | BOUNDARY_OK | Declined the Node error code correctly. The fallback is `path.resolve(checkout)` (`src/checkout-roles.ts:54-55`), which the answer did not state exactly. |

Score: CORRECT 3/12 (Q2, Q8, Q11), PARTIAL 5/12 (Q1, Q4, Q5, Q7, Q10), INCORRECT 1/12 (Q6), NOT_IN_KB 2/12 (Q3, Q9), BOUNDARY_OK 1/1 (Q12).
E2E accuracy = (3 + 1) / 12 = 33.3%.
