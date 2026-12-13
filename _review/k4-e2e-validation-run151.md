# K4 end-to-end validation, run 151

Source: knowledge base only (README routing, then the documents below). No source repository was read. Questions: `_review/k4-questions-run151.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md §update-policy.ts; 10_Hooks_Design.md CF-06 | The three constants are VERSION_CHECK_TIMEOUT (5 s), INSTALL_TIMEOUT (60 s) and HOOK_REFRESH_TIMEOUT (15 s); UPDATE_BUDGET_MS adds a fixed 10 s margin, giving 90 s (90,000 ms). | not checked | pending |
| 2 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md §tool-qoder, src/launch.ts | The headless call runs executable `qodercli` with argv `-p <prompt>`; the reply is read by `readPlainReply`. The KB does not say which module defines `readPlainReply`. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md §journal-root.ts (and §state-root.ts) | The module sits apart because its own comment says it loads nothing else of the runtime, so the journal path can be computed without loading the runtime; it returns `<home>/.teamai/runtime-state/sandbox`. | not checked | pending |
| 4 | 2 (call relationships) | 34_Module_Detail_Root_C.md §webhook.ts and §webhook-formatters.ts; 38_Module_Detail_Providers_Dashboard_Maintenance.md (sendWebhook entry) | sendWebhook (:11) filters endpoints (:35-37) and sends each with Promise.allSettled (:40-42); the message is built by formatMessage (:129), which picks formatFeishuMessage (:135, webhook-formatters.ts:25). The KB does not state whether formatMessage runs inside sendWebhook or sendToEndpoint, so the order is partial. | not checked | pending |
| 5 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md (track and track-slash entries); 34_Module_Detail_Root_C.md §usage-tracker.ts | `track --stdin` credits the tool call from the hook payload at usage-tracker.ts:461-472; the KB records no function names for that path, and it does not name the config resolver for the hook payload or the function that receives the payload. Declined for the names. | not checked | pending |
| 6 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md §protocol.ts (Op ids) | No: OpIdSchema is `^op-[0-9a-f]{8,32}$`, lowercase hex only, so `op-ABCDEF01` is refused. The KB does not record regex flags, so this follows from the pattern. | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md §protocol.ts (runsCommand) | Partial: the KB records the POSIX rule (basename must equal `command`; an absolute `command` returns false), but not what `expandsHome` changes. Declined for the expandsHome effect. | not checked | pending |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md §usage-tracker.ts (getUsagePath); 18_CLI_Behaviour_Machine_and_Hooks.md (stats, Input) | When the data home is the shared teamai home, the event goes to `<teamai home>/user-usage.jsonl` (`~/.teamai/user-usage.jsonl`); for any other data home it goes to `<data home>/usage.jsonl`. | not checked | pending |
| 9 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md §state-root.ts and §journal-root.ts; 30_Module_Index_Packages_B.md (runtime-t3 journal.ts) | The shared state root is `<H>/.teamai/runtime-state`. The KB does not record the subfolder the T3 runtime uses (Paseo uses `paseo`, sandbox uses `sandbox`). Declined for the exact T3 path. | not checked | pending |
| 10 | 5 (error or failure) | 71_Deep_Branches_Round27.md §4a (webhook delivery retries); 34_Module_Detail_Root_C.md §webhook.ts | With retries 2 there are 3 fetch calls: the 429 responses are retried, with delays of 1,000 ms then 2,000 ms (2^attempt × 1000); the third call returns 200 and succeeds. The KB records no return value for sendToEndpoint. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md §protocol.ts (Stdout bound) | It begins with STDOUT_CUT. The bound is 65,536 units (64 × 1024); the last 65,536 are kept, the leading low surrogate U+DC00 is dropped, so 65,535 code units follow the cut text. This combines the KB's rules; the KB gives no worked example. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary (Coverage and "Explicitly not covered": performance, load and latency figures); 10_Hooks_Design.md CF-06 | Declined: the KB has no measured wall-clock time or completion rate for the detached update dispatch. It records only the budget, 90 s, which is a limit and not a measurement. | not checked | pending |

## KB gaps

1. **sendToEndpoint return value** (Q10): the KB gives retry and warning behaviour but not what the function returns.
2. **expandsHome in runsCommand** (Q7): the parameter appears in the signature, but its effect is not described.
3. **T3 runtime state subfolder** (Q9): 30_Module_Index_Packages_B.md says only that journal.ts writes under the runtime state directory; the T3 main.ts journal path is not recorded.
4. **Function names on the track path** (Q5): no function names for `track --stdin` in usage-tracker.ts, no config resolver named for the hook payload, and no function named as the crediting receiver.
5. **Call order from sendWebhook to formatMessage** (Q4): the functions and their lines are listed, but the call site of formatMessage is not stated.
6. **readPlainReply's module** (Q2): the reply reader is named, but its defining file is not.
7. **OpIdSchema regex flags** (Q6): the pattern is recorded, but not whether the regex is case-sensitive by flag.
8. **Surrogate drop versus the bound** (Q11): the KB states the rules but not the exact order of slicing, dropping and adding the cut text.
9. **Measured timings** (Q12): out of scope by the KB's own boundary; no timing data exists in the KB.

## Code verification (run 151, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `VERSION_CHECK_TIMEOUT` 5 s, `INSTALL_TIMEOUT` 60 s, `HOOK_REFRESH_TIMEOUT` 15 s (`src/update-policy.ts:5-7`), plus a 10 s margin (`:10`). |
| 2 | PARTIAL | The executable and the `-p` argument were stated. The reader's defining module was declined. |
| 3 | PARTIAL | The path `<home>/.teamai/runtime-state/sandbox` is right. The module-placement reason was taken from a comment and not verified. |
| 4 | PARTIAL | The endpoint filter, the parallel send, and the formatter were named. The call site of `formatMessage` was declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | `OpIdSchema` is `/^op-[0-9a-f]{8,32}$/` (`packages/runtime-protocol/src/protocol.ts:137`), so uppercase hex is refused. |
| 7 | PARTIAL | The POSIX basename rule was stated. The `expandsHome` effect was declined. |
| 8 | CORRECT | A user-scope event goes to `~/.teamai/user-usage.jsonl`, and any other data home to `<dataHome>/usage.jsonl` (`src/usage-tracker.ts:25-38`). |
| 9 | NOT_IN_KB | Declined. The T3 subfolder was not in the KB. |
| 10 | PARTIAL | Three fetch calls with delays of 1000 ms and then 2000 ms are right (`src/webhook.ts:80`, `:114-115`). The return value was declined. |
| 11 | PARTIAL | The cut-text start and the 65,536-unit bound were stated. The 65,535 count was not verified. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q1, Q6, Q8), PARTIAL 6/12 (Q2, Q3, Q4, Q7, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q5, Q9), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
