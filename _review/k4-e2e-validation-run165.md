# teamai validation run 165: knowledge-base answers

Source: the knowledge base only (baseline `56fabd9e8e7493efc140133ed095131e6ef26f8f`). The source repository was not read. Documents were reached through the README routing guide. Each row names the document and section used. A row marked "partial" gives only what the knowledge base records. A row marked "declined" is outside its coverage.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, sections webhook.ts (lines 680-688) and webhook-formatters.ts (lines 672-676) | Answered: the HMAC covers the exact bytes sent (webhook.ts:68-75); the scrub is redactWithEnv on the body (webhook.ts:59-62), which runs before signing | not checked | pending |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, webhook-formatters.ts (lines 672-676); 18_CLI_Behaviour_Machine_and_Hooks.md (line 534, skill-use trigger at hook-handlers.ts:598) | Partial: the Feishu formatter is formatFeishuMessage (:25) and the generic one is formatGenericJson (:122), but the KB does not say which code adds the Skill: line or whether data is passed through or filtered | not checked | pending |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, usage-tracker.ts (lines 626-633); 33_Module_Detail_Root_B.md, pullForScope (around line 802) | Partial: the cap is enforced by capUsageEvents (usage-tracker.ts:263, keeps the newest events up to USAGE_EVENT_CAP 5000); the KB says pull Step 5 is a no-op for usage, but records no pull.ts call site for the cap or the truncate calls, so the order is unknown | not checked | pending |
| 4 | 2 (call relationships) | 10_Hooks_Design.md (handler table, stop row, line 74; CF-06, line 214); 34_Module_Detail_Root_C.md, update-policy.ts (lines 606-610) | Partial: update is a background handler on the stop event; its budget UPDATE_BUDGET_MS is 90 000 ms = VERSION_CHECK_TIMEOUT 5 s + INSTALL_TIMEOUT 60 s + HOOK_REFRESH_TIMEOUT 15 s + 10 s (update-policy.ts:5-10); the KB does not show the timeoutMs field of the update row itself | not checked | pending |
| 5 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md, describe.ts (line 343) and skill driver (around lines 1380-1391); 34_Module_Detail_Root_C.md, workflow-offers.ts (lines 710-716) | Partial: a skill-driver describe calls context.client.describe (skill-driver.ts:526); the skill driver imports workflow-offers at skill-driver.ts:15, but the KB names no proposals function for teamai-import-from-mr (the proposer map covers only the session-to-task and share workflows) and does not say whether that import loads at describe start | not checked | pending |
| 6 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md, workflow-offers.ts (lines 710-716); 35_Module_Detail_Workflow_Core.md, parse section (around line 702) | Partial: offerable declines for a run launched by another run, an unattended run, or a nested start (workflow-offers.ts:70); the KB does not say how a missing invoke field is treated (it says only that a set invoke must be allow, ask or deny) | not checked | pending |
| 7 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md, tool-trae (lines 972-983); 29_Module_Index_Packages_A.md (line 387) | Partial: no user-scope MCP location (user: none, definitions.ts:26); the project MCP file is .trae/mcp.json (definitions.ts:27); the reason the file gives is not recorded in the KB | not checked | pending |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, usage-tracker.ts (lines 626-633); 18_CLI_Behaviour_Machine_and_Hooks.md (line 675) | Partial: usage events go to <dataHome>/usage.jsonl (usage-tracker.ts:38; the user scope writes ~/.teamai/user-usage.jsonl, :40); known skills are in ~/.teamai/known-skills.json (:43-45); the KB names no lock file that guards it | not checked | pending |
| 9 | 4 (where data is stored) | 05_Runtimes_Design.md (lines 9, 23-24, 46, 105) | Declined: the KB names the paseo runtime (runtimes/teamai-paseo.yaml, bin teamai-runtime-paseo) but records no journal path and no sibling state directories for step runtimes | not checked | pending |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 528, 530); 34_Module_Detail_Root_C.md, webhook.ts (line 685) | Partial: a 503 is retried, with 2^n second backoff (webhook.ts:80-121); a send failure does not throw (webhook.ts:51-53); the KB does not give the exact request count (whether retries=2 means 2 or 3 attempts) or the delay values | not checked | pending |
| 11 | 5 (error or failure) | 34_Module_Detail_Root_C.md, skill-use.ts (lines 445-451) and usage-tracker.ts (lines 626-633); 18_CLI_Behaviour_Machine_and_Hooks.md (line 675); 10_Hooks_Design.md (handler table, post-tool-use row) | Partial: the usage event is appended to usage.jsonl (usage-tracker.ts:217) and skill use is a background post-tool-use handler; the KB records no lock on known-skills.json and no failure rule, so the outcome when the lock is held is not answered | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" table (Performance, load and latency figures) | Declined: the KB has no timing or benchmark figures for webhook POSTs and records none, so no median can be given | not checked | pending |

## KB gaps

- Q2: which code adds the `Skill:` line in the Feishu message, and whether the generic JSON formatter passes `data` through or filters it.
- Q3: the pull.ts call site of `capUsageEvents` and of `truncateUsageAfterReport`, and their order.
- Q4: the timeoutMs value of the update row in the hook-handlers.ts registration table (only the CF-06 budget is recorded).
- Q5: the proposals function for `teamai-import-from-mr`, and whether the workflow-offers import loads at describe start or only on a proposals request.
- Q6: the treatment of a workflow that declares no `invoke` field, and the full list of conditions under which `offerable` returns undefined.
- Q7: the reason the tool-trae definitions file gives for having no user-scope MCP location.
- Q8: the lock file that guards `known-skills.json`, and which usage file applies when the data home is the shared teamai home.
- Q9: the paseo step runtime's journal directory and the state directories of the other step runtimes.
- Q10: the exact attempt count for `retries`, and the backoff delay values.
- Q11: the lock on `known-skills.json`, and whether a failed background skill-use hook fails the hook.
- Q12: no timing data in the KB; this is a deliberate boundary, not a gap to fill from the KB.

## Code verification (run 165, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | The HMAC is computed over the serialized body after `redactWithEnv` (`src/webhook.ts:59-72`). |
| 2 | PARTIAL | The formatter names are right (`src/webhook-formatters.ts:25`, `:122`). The `Skill:` line and the pass-through rule were declined. |
| 3 | PARTIAL | `capUsageEvents` keeps the newest `USAGE_EVENT_CAP` (5000) events (`src/usage-tracker.ts:263-273`). The `pull.ts` call order was declined. |
| 4 | CORRECT | The update hook is registered as a background stop handler with `timeoutMs: UPDATE_BUDGET_MS` (`src/hook-handlers.ts:1393`). The answer's value of 90 000 ms matches the sum of the constants in `src/update-policy.ts:5-10`. |
| 5 | PARTIAL | The skill-driver `describe` path was stated. The `proposals` function and the import timing were declined. |
| 6 | PARTIAL | The `offerable` refusal conditions were stated. The missing-`invoke` case was declined. |
| 7 | PARTIAL | `user: 'none'` and the project file `.trae/mcp.json` are right (`packages/tool-trae/src/definitions.ts:24-27`). The reason text was declined. |
| 8 | PARTIAL | `known-skills.json` is at `~/.teamai/known-skills.json` (`src/usage-tracker.ts:43-45`). With a shared home, usage goes to `user-usage.jsonl` (`:38-40`), which the answer did not state. No lock was named, and none exists in the code. |
| 9 | NOT_IN_KB | Declined. The journal is `runtimeStateRoot(getUserHome())/paseo` (`packages/runtime-paseo/src/main.ts:32`). |
| 10 | PARTIAL | The retry loop runs `attempt <= retries`, so `retries: 2` gives three requests (`src/webhook.ts:80`). The answer did not state the count. The delay is `2^attempt` seconds (`:114-117`). |
| 11 | PARTIAL | The usage append and the background hook were right. No lock exists on `known-skills.json` in `src/skill-use.ts`, which the answer's "no lock recorded" matches. The failure outcome was not answered. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q1, Q4), PARTIAL 8/12 (Q2, Q3, Q5, Q6, Q7, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q9), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
