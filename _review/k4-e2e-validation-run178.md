# K4 E2E validation, run 178

Answers drawn from the knowledge base only (baseline `56fabd9e`). Questions: `_review/k4-questions-run178.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md`, tool-codex `src/codex-desktop.ts` | Returns the macOS candidates (ChatGPT.app x2, Codex.app) plus the newest `codex.exe` from `%LOCALAPPDATA%\OpenAI\Codex\bin`, chosen by mtime; exact path string and whether macOS entries stay on Windows not stated | not checked | pending |
| 2 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md` (tool-core not traced for this symbol); no hit for `resultDirRule` | Declined: the KB does not document `resultDirRule` or its Windows output | not checked | pending |
| 3 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md`, tool-codebuddy `src/workbuddy-store.ts` (`readUserId`) | Order: (1) existing `sessions` rows in the WorkBuddy DB, (2) `connectors/<uuid>` folder names, (3) a UUID in `app/sessions.json`; returns null if none; device id deliberately not used | not checked | pending |
| 4 | 2 (call relationships) | `42_Module_Detail_Tool_Packages.md`, tool-codex `src/launch.ts` (`stepArgs`) | Declined in part: headless is `exec ... --json`, interactive has no `exec`, effort uses `-c model_reasoning_effort`; the KB records no `--model` flag and no model value for `stepArgs` | not checked | pending |
| 5 | 2 (call relationships) | `42_Module_Detail_Tool_Packages.md` (tool-codex call args; tool-launch `call-launch.ts`) | Declined: the Codex call args are `exec --json --skip-git-repo-check -o <file> -` with no resume argument listed; the KB does not say whether `callLaunch` appends resume or name the deciding field | not checked | pending |
| 6 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md`, tool-codex `src/launch.ts` (line 31, 39) | No: `--dangerously-bypass-approvals-and-sandbox` is added only when `input.unattended` is set, so it is absent in both modes; KB does not say whether the flag is mode-specific | not checked | pending |
| 7 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md`, tool-codebuddy `src/workbuddy-store.ts` (lines 120, 158) | No: the device-id UUID is not used; with no session row it returns `no existing session row to derive user_id from` (link from `readUserId` null to this message is inferred from the text) | not checked | pending |
| 8 | 4 (where data is stored) | `45_Deep_Branches_Config_Stores_Ledger.md` (sessionStoreDir, around line 132); `42_Module_Detail_Tool_Packages.md` (tool-codex definitions, facts) | `/Users/m/.codex-internal/sessions`: tool home `.codex-internal` joined with store dir `sessions`; the codex-internal `toolHome` resolution is composed from two documents, not traced | not checked | pending |
| 9 | 4 (where data is stored) | `42_Module_Detail_Tool_Packages.md`, tool-codebuddy `src/workbuddy-store.ts` (lines 29-30, 151) | Opens `/Users/m/.workbuddy/workbuddy.db` (beside the projects store); when missing it returns `workbuddy.db not found`; KB records no creation of the file | not checked | pending |
| 10 | 5 (error or failure) | `42_Module_Detail_Tool_Packages.md`, tool-codebuddy `src/workbuddy-adapter.ts` (lines 776, 198) | Declined in part: deleting calls `unregisterWorkBuddySession` (deletes the session row); the KB gives neither the order against the unlink, the unlink-error behaviour, nor the boolean return for this adapter | not checked | pending |
| 11 | 5 (error or failure) | `42_Module_Detail_Tool_Packages.md`, tool-launch `src/call-launch.ts` (lines 110-164) and tool-codex `readCodexExec` (lines 15-29) | Partly answered: a failed reply gives `AI call failed (tool: <name>)`, so the text after the colon is the tool name (`codex`); the KB does not say the Codex profile streams (idle limit applies only to streaming profiles) or how an empty reply is returned | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" (performance, load and latency figures) | Declined: the knowledge base records no latency or wall-clock measurements for headless Codex calls | not checked | pending |

## KB gaps

- Q2: `resultDirRule` and the result-directory rule in tool-core `launch.ts` are not documented.
- Q4: whether Codex `stepArgs` passes a `--model` flag, and which model value, is not documented.
- Q5: whether `callLaunch` appends resume arguments for a Codex call, and the call-profile field that decides it, are not documented.
- Q10: WorkBuddy `deleteSession` ordering against the transcript unlink, its unlink-error handling, and its return value are not documented.
- Q11: whether the Codex call profile streams (idle limit), and how `readCodexExec` returns an empty reply, are not documented.
- Q8: the `toolHome` resolution for `codex-internal` is composed from two documents and not traced end to end.
- Q9: the KB records the return on a missing DB but not whether the file is created.
- Q1: the exact Windows path string, and whether macOS entries are also returned when `LOCALAPPDATA` is set, are not stated explicitly.
- Q12: latency and wall-clock figures are outside the knowledge base by design.

## Code verification (run 178, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The macOS and `%LOCALAPPDATA%` candidates and the mtime choice were stated. The exact Windows path string was not. |
| 2 | NOT_IN_KB | Declined. |
| 3 | CORRECT | `readUserId` tries existing session rows first (`packages/tool-codebuddy/src/workbuddy-store.ts:79-80`), then `connectors/<uuid>` folders (`:98`), and the device id is not used (`:72`). |
| 4 | NOT_IN_KB | Declined. The headless argv takes `input.model` or the definition model (`packages/tool-codex/src/launch.ts:47`). The interactive argv takes only `input.model` (`:44`). |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | `...unattended` is added only when the input sets it, in both branches (`packages/tool-codex/src/launch.ts:31`, `:44`, `:47`). |
| 7 | CORRECT | The device id is not used, and the message `no existing session row to derive user_id from` is returned (`src/workbuddy-store.ts:72`, `:158`). |
| 8 | PARTIAL | The tool home and `sessions` store dir were stated. The `toolHome` resolution was not traced. |
| 9 | CORRECT | The DB is `workbuddy.db` beside the projects store (`workbuddy-store.ts:30`), and a missing file returns `workbuddy.db not found` (`:151`). |
| 10 | PARTIAL | The unregister call was stated. The unlink-error behaviour and return were declined. |
| 11 | INCORRECT | The failure message is `AI call failed (tool: <name>): <reason>` (`packages/tool-launch/src/call-launch.ts:153`). The text after the colon is the reason, not the tool name. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q3, Q6, Q7, Q9), PARTIAL 3/12 (Q1, Q8, Q10), INCORRECT 1/12 (Q11), NOT_IN_KB 3/12 (Q2, Q4, Q5), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
