# K4 end-to-end validation, run 184

Answers come from the knowledge base only (baseline `56fabd9e`). Code verification is left as "not checked" and Result as "pending", as requested.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md, section copilot-hook-claim.ts (Claim key); 10_Hooks_Design.md, Sub-modules table | The claim key is the SHA-256 of [COPILOT_AGENT_SESSION_ID, event, matcher, raw]; the session-ID part is the value of COPILOT_AGENT_SESSION_ID, and the KB does not say whether that is an env var or a payload field. | not checked | pending |
| 2 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, section src/family.ts; 04_Tool_Adapters_Design.md, Project overview and Architecture Design | Partial: ToolFamilyFacts holds the facts every command loads, and ToolFamily adds launch, platforms, token readers and the detector. The KB does not list the fields of ToolFamilyFacts and does not mention any field that ToolFamily redefines. | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, section tool-trae (src/facts.ts, src/index.ts); 29_Module_Index_Packages_A.md, tool-trae table | The one export is `facts`, holding tools, an empty platforms map and an empty detect map; the family in src/index.ts leaves out launch and tokens, and the KB says it has no sessions (platforms) or detector, which conflicts with facts holding detect as an empty map. | not checked | pending |
| 4 | 2 (call relationships) | 10_Hooks_Design.md, Handler table, BR-02 and Common Issues 5; 34_Module_Detail_Root_C.md, section todowrite-hint.ts (Callers) | The fast path yields to full dispatch for a TodoWrite matcher (hook-fast-path.ts:107), so no background child is started there; the hint is produced by the foreground todowrite-hint handler (hook-handlers.ts:961-976), which imports buildHintMessage. The KB documents this check as a matcher check and does not say whether it reads payload tool_name, so that part is not settled. | not checked | pending |
| 5 | 2 (call relationships) | 10_Hooks_Design.md, Flow B steps 4-7 and Mutual exclusion, BR-07; 32_Module_Detail_Root_A.md, section copilot-hook-claim.ts (Callers) | Partial: the KB names the launchedBy early return (hook-dispatch-cli.ts:484), the claudeHookRunsInAnotherHost skip (:494), the stdin parse, and the claim call at :616 (before the filter at :627). It does not give the order of the parse relative to the claim, nor what a failed parse or failed check does before the claim. | not checked | pending |
| 6 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md, section copilot-hook-claim.ts (Day key and Claim bullets) | Per the KB the copy runs: a payload that does not parse or has no finite timestamp gives a null day key and "the copy runs" (copilot-hook-claim.ts:29-44, :63). The KB does not state explicitly that no claim file is written in that case. | not checked | pending |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md, section todowrite-hint.ts (Entry); 18_CLI_Behaviour_Machine_and_Hooks.md, section 8 (todowrite-hint, mr-hint, contribute-check) | No hint is printed: todoWriteHint returns at once when TEAMAI_RECALL_DISABLED=1 (todowrite-hint.ts:138-139). The command is registered at src/index.ts:1655-1663, runs only with --stdin, reads stdin, then calls todoWriteHint (index.ts:1662-1663). | not checked | pending |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, section todowrite-hint.ts (Cache, Once per session); 18_CLI_Behaviour_Machine_and_Hooks.md, section 8 | Partial: the marker is `<getSessionStateDir()>/<sessionId>-todowrite-hint.json` (todowrite-hint.ts:44-46), written with hinted true by shouldSkipTodoWriteHint (:84-92). The KB records no expiry, so "how long it stays current" is not answered. The KB also conflicts with itself: 18 says todowrite-hint writes no file (todowrite-hint.ts:138-174). | not checked | pending |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, section copilot-hook-claim.ts (Claims folder, Claim key) | The claim file is `<teamai home>/copilot-hook-claims/<day>/<key>`, where the day comes from the payload timestamp and the file name is the SHA-256 key of [COPILOT_AGENT_SESSION_ID, event, matcher, raw]; the KB does not give the day's string format. | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md, section copilot-hook-claim.ts (Claim bullet) | It returns true, so the copy runs: only EEXIST returns false, and any other error, including an EACCES from mkdirSync, returns true (copilot-hook-claim.ts:68-75). | not checked | pending |
| 11 | 5 (error or failure) | 34_Module_Detail_Root_C.md, section todowrite-hint.ts (Cache, Once per session, Output) | Not answered: the KB covers a missing cache file (read returns null, todowrite-hint.ts:52) and the write (:73-74), but not invalid JSON or a failed write, so neither the return value of shouldSkipTodoWriteHint nor whether the hint prints is settled. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (performance, load and latency figures); 10_Hooks_Design.md, Monitoring (agent wait budget counts, not elapsed time) | Declined: the KB records no measured wall-clock overhead for the Copilot claim step on macOS; the 2500 ms TodoWrite figure is a timeout budget, not a measurement. | not checked | pending |

## KB gaps

1. Field list of `ToolFamilyFacts` (packages/tool-core/src/family.ts:12) is not recorded; the KB only describes its role.
2. The tool-trae facts and family entries disagree in wording: facts holds `detect: {}`, while the family is described as having no detector. Needs a single statement.
3. Order of the checks in src/hook-dispatch-cli.ts between the stdin parse, the launchedBy and cross-host checks, and the claim at :616 is not mapped line by line, and no per-check failure behaviour is recorded for that stretch.
4. The day string format of the Copilot claim folder, and what happens when the day key is null (whether a claim file is written), are not stated explicitly.
5. Whether the TodoWrite fast-path check (hook-fast-path.ts:107) reads the payload `tool_name` or only the `--matcher` argument is not stated.
6. TodoWrite hint cache: no expiry or TTL recorded; behaviour on invalid JSON and on a failed write not recorded; the path that getSessionStateDir() resolves to is not recorded.
7. Internal conflict on TodoWrite state: 18_CLI_Behaviour_Machine_and_Hooks.md says todowrite-hint writes no file and its summary row says "Hint and contribute state", while 34_Module_Detail_Root_C.md says shouldSkipTodoWriteHint writes the cache. Needs reconciling.
8. No latency or overhead figures exist anywhere in the KB, so question 12 cannot be answered from it. This is a designed boundary, not a retrieval miss.

## Code verification (run 184, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The key is the SHA-256 of `[COPILOT_AGENT_SESSION_ID, event, matcher, raw]` (`src/copilot-hook-claim.ts:66`). The answer said the KB did not settle whether the ID is an env var or a payload field; the code reads it from the environment. |
| 2 | PARTIAL | `ToolFamilyFacts` and `ToolFamily` were described at role level only. `packages/tool-core/src/family.ts` was not verified. |
| 3 | PARTIAL | The `facts` and family descriptions were stated. The conflict on the detector map was flagged, not resolved. |
| 4 | PARTIAL | A TodoWrite matcher goes to the full dispatch (`src/hook-fast-path.ts:107`), and the fast path also yields when the payload `tool_name` is TodoWrite (`:128`). The answer left the payload check unsettled. |
| 5 | PARTIAL | The checks at `src/hook-dispatch-cli.ts:484`, `:494` and the claim at `:616` were stated. The order of the stdin parse and the failure behaviour were not settled. |
| 6 | CORRECT | A payload with no usable timestamp gives a null day, and `if (!day) return true` runs the copy without writing a claim (`src/copilot-hook-claim.ts:29-44`, `:63`). |
| 7 | CORRECT | `todoWriteHint` returns at once when `TEAMAI_RECALL_DISABLED=1` (`src/todowrite-hint.ts:139`), so no hint is printed. |
| 8 | PARTIAL | The marker is `<session state dir>/<sessionId>-todowrite-hint.json` (`src/todowrite-hint.ts:6`). The expiry was declined. |
| 9 | PARTIAL | The folder is `<teamai home>/copilot-hook-claims/<day>/<key>` (`src/copilot-hook-claim.ts:21`). The day string format (ISO `yyyy-mm-dd`, `:43`) was not given. |
| 10 | CORRECT | Only `EEXIST` returns false, and any other error, including `EACCES` from `mkdirSync`, returns true (`src/copilot-hook-claim.ts:69-74`). |
| 11 | NOT_IN_KB | Declined. The code: invalid JSON makes the cache null, so the skip is false and the hint prints. A failed write is caught and ignored (`src/todowrite-hint.ts:36`, `:50`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q6, Q7, Q10), PARTIAL 7/12 (Q1, Q2, Q3, Q4, Q5, Q8, Q9), INCORRECT 0/12, NOT_IN_KB 1/12 (Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
