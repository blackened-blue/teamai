# K4 E2E validation, run 132

Method: knowledge base only. Started from `README.md` (routing rules 1 to 4, cognitive boundary). Then read the component, module-detail and deep-branch documents the routing pointed to. No source repository was read. Questions: `_review/k4-questions-run132.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, section "scope-selection.ts" (lines 236-239); 17_CLI_Behaviour_Sync_and_Setup.md, roles set and projects set "Writes" (lines 571, 617) | Besides saving the scope config (project scope with a project root uses `saveLocalConfigForScope`, else `saveLocalConfig`), it sets the scope's `lastPullRev` to null so the next pull is a full sync; a failure there is ignored. The doc comment's "never" clause is not in the KB. | not checked | pending |
| 2 | 1 (component responsibility) | 49_Deep_Branches_Round5.md, "removeRecallAgentAndRule" (lines 100-102, 117); 34_Module_Detail_Root_C.md, recall-toggle.ts "Removes" (line 109) | Returns the count of removed files; a rule or agent copy that the team repo tracks (`keepsTrackedCopy`) is left in place. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section "log.ts", `spinner(text)` bullet (lines 132) | Silent mode returns a no-op spinner; a stderr with zero columns disables the ora spinner. The KB does not describe the fields of the returned instance, so the "how it changes the instance" part is only partly answered. | not checked | pending |
| 4 | 2 (call relationships) | 41_Module_Detail_Packages_Core.md, section "log.ts", `log.error` bullet (line 130) and routing note (line 1238); 17_CLI_Behaviour_Sync_and_Setup.md, section 1.2 (lines 81-84) | `log.error` calls `console.error` directly; it is never stream-marked, and has no silent or stderr-only check, so `TEAMAI_PROGRESS_STREAMS=1` does not change it. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md (lines 571, 617); 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 880); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 122) | Callers in the KB: `src/roles-cmd.ts:333`, `src/projects-cmd.ts:156`, and `src/dashboard/distribution.ts`, which has two call sites (`:235` and `:241`). The KB does not claim this list is exhaustive. | not checked | pending |
| 6 | 3 (allowed or refused) | 59_Deep_Branches_Round15.md, section 3 "Lookup order of teamai skill get" (lines 109, 118); 40_Module_Detail_Scorers_Resources_Utils.md, shareGate bullet (line 1453) | The KB says `shareBlock` blocks an HTTP source (read-only) and a team with recall off, and lists the HTTP check first. It does not give the block-reason strings, and does not confirm which check wins when both hold. Not answered in full. | not checked | pending |
| 7 | 3 (allowed or refused) | 46_Deep_Branches_Round2.md, "filterHandlersForConfig" (lines 230-233); 18_CLI_Behaviour_Machine_and_Hooks.md (line 651); 10_Hooks_Design.md, BR-06 (line 91) | No. With no config it drops `requiresConfig` handlers. It drops `gitOnly` handlers only when the repo kind is `http`, so a null config does not drop `gitOnly` (this last step is my inference from the stated rule). | not checked | pending |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, recall-toggle.ts "Reads and writes" (line 108); 20_CLI_Behaviour_Knowledge_and_Dashboard.md, recall disable row (line 247) | `teamai recall disable` writes `recallEnabled: false` to the scope's local config, not to the team repository config. | not checked | pending |
| 9 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md, section 11.2 "tags unsubscribe" (line 667) | Writes `subscribedTags` to the scope config through `saveTagsScopeConfig`, not to `tags.yaml`. The KB does not state the value after the last tag is removed, so that part is unanswered. | not checked | pending |
| 10 | 5 (error or failure) | 17_CLI_Behaviour_Sync_and_Setup.md, section 11.3 "tags remove" (lines 671-675) | Leaves `tags.yaml` unchanged, prints that nothing was removed, and exits 1. | not checked | pending |
| 11 | 5 (error or failure) | 75_Deep_Branches_Round31.md, cursor-user-rules "Related exit in the dispatcher" (line 153); 33_Module_Detail_Root_B.md (line 267) | The KB says the dispatcher drops the flagged handler's output only when the rest fits. It does not say what is returned when the rest still exceeds the limit. Inferred: full merged output, then the whole reply is dropped at the limit. Not confirmed. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" table (line 90, Performance, load and latency figures) | Declined. The KB has no timing or latency measurements, and says benchmarks are described, not measured. | not checked | pending |

## KB gaps

- **Q1:** the doc comment text of `saveScopeSelection` is not recorded, so the "never" clause cannot be answered.
- **Q3:** the fields of the disabled or silent ora instance returned by `spinner()` are not described.
- **Q5:** the KB lists callers from earlier passes; it does not record a full grep of `saveScopeSelection` callers.
- **Q6:** the block-reason strings from `shareBlock` and the order of its checks are not recorded.
- **Q9:** the value of `subscribedTags` after the last tag is removed, and the file path used for user-scope members, are not recorded.
- **Q11:** what the dispatcher returns when the rest of the merged reply still exceeds `CURSOR_HOOK_CONTEXT_LIMIT` is not recorded.
- **Q12:** performance data is outside the knowledge base by design (README cognitive boundary).
- **General:** the KB was generated at baseline `56fabd9e`; no claim here was checked against current source (Rule 7).

## Code verification (run 132, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The save and `lastPullRev` reset are right (`src/scope-selection.ts`). The doc comment's "never" clause was declined. |
| 2 | PARTIAL | `removeRecallAgentAndRule` returns the removed count (`src/recall-toggle.ts:30`). The tracked-copy rule was not verified. |
| 3 | PARTIAL | The silent and stderr-column cases were named. The returned instance fields were declined. |
| 4 | CORRECT | `log.error` calls `console.error` directly and writes the debug file, with no silent or stderr-only check (`packages/shared/src/log.ts:86-88`). |
| 5 | CORRECT | The non-test callers are `src/projects-cmd.ts:156`, `src/roles-cmd.ts:333`, and `src/dashboard/distribution.ts:235` and `:241`. |
| 6 | NOT_IN_KB | Declined. |
| 7 | CORRECT | With a null config, `filterHandlersForConfig` drops only `requiresConfig` handlers (`src/hook-handlers.ts:1476-1477`), so `gitOnly` is kept. |
| 8 | CORRECT | `recall disable` sets `recallEnabled: false` through `markMemberSettingsWritten` on the scope's local config (`src/recall-toggle.ts:155`). |
| 9 | PARTIAL | The write goes to the scope config through `saveTagsScopeConfig`. The value after the last tag was declined. |
| 10 | PARTIAL | The unchanged-file and exit-1 behaviour was taken from the `remove` row. The unparsed-file path was not verified. |
| 11 | NOT_IN_KB | Declined; the answer marked its inference as unconfirmed. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q4, Q5, Q7, Q8), PARTIAL 5/12 (Q1, Q2, Q3, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q6, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
