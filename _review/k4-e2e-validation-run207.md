# K4 end-to-end validation, run 207

Method: questions in `_review/k4-questions-run207.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers.

Selection caveat: this set was drawn from tool-adapter and hook modules (Cursor user rules, Pi hooks, process monitor, API key). The knowledge base has dense per-module sections for these, so the score is likely higher than for a random sample of exports. Do not read 91.7% as a general accuracy figure.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 566) | `cursorUserRulesText` joins the instruction hook text for Cursor and the team rules, and returns null when both are empty. | `cursorUserRulesText` (`src/cursor-user-rules.ts:50-55`) joins the two parts with a blank line, or returns null. | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 567) | It returns null when Cursor is excluded for the member. | `cursorUserRulesContext` (`src/cursor-user-rules.ts:63-67`) returns null when `isAgentExcluded(userConfig, 'cursor')`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 765) | It walks up from the hook's parent process to the first process that is not a shell, and returns that pid. | `resolveMonitorPid` (`src/pid-monitor.ts:226-228`) calls `walkToNonShell` from the hook's parent pid. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 757) | It warns and skips, and leaves the file in place. | `injectPiHooks` (`src/pi-hooks.ts:268-276`) logs `Skipping Pi hook injection` and returns when the file state is `foreign`. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 765) | `isProcessAlive` is called by `dashboard-collector.ts` (`:2423`). The KB does not name `dashboard.ts`. | `isProcessAlive` is called from `src/dashboard-collector.ts:2423` and `src/dashboard.ts:168`. | PARTIAL (dashboard collector right; the dashboard server caller not recorded) |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 758) | `injectPiHooks` is called by the hook injection in `src/hooks.ts:4047`, when Pi is installed. | `src/hooks.ts:4047` calls `injectPiHooks`. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 170) | No. `resolveApiKey` reads `TEAMAI_API_TOKEN` (then `TEAMAI_API_KEY`) first, and reads the key file only when the environment has no value. | `resolveApiKey` (`src/api-key.ts:30-38`) checks the environment before it reads the file. | CORRECT |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 169); 18_CLI_Behaviour_Machine_and_Hooks.md (line 695) | `~/.teamai/apikey` under the user home, mode 0600. | `getApiKeyPath` (`src/api-key.ts:22-24`) returns `<user home>/.teamai/apikey`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 757) | In `hookAdapterDir('pi-extension')`, as a single file named by `PI_HOOK_FILE`. | `injectPiHooks` (`src/pi-hooks.ts:269-270`) writes to `hookAdapterDir('pi-extension')` joined with `PI_HOOK_FILE`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 756) | It throws, and the message tells the member to run `teamai hooks inject` from the installed CLI. | `buildPiExtensionSource` (`src/pi-hooks.ts:43-44`) throws `Cannot resolve the teamai CLI entry; run \`teamai hooks inject\` from the installed CLI.` | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no response time for the dashboard with 1,000 sessions. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 756–758) | Declined: teamai writes the extension and the instruction target names it, but the repository does not show that Pi loads it. | Nothing to verify in the repository: loading happens in Pi. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 6, 7, 8, 9, 10)
- PARTIAL: 1 (row 5)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7% (target ≥ 80%: met for this set only).

Stop rule: this set is at or above 80%, but the previous set (run 206) was 75.0%. The rule needs two consecutive sets at or above 80%, so it is not met. The 91.7% should not be read as a general figure because of the selection caveat above.

## KB gaps

- **Dashboard server caller of `isProcessAlive` (row 5).** `src/dashboard.ts:168` is not recorded in `33_Module_Detail_Root_B.md`.

## Stop rule

Run 207 scored 91.7% on a tool-adapter-heavy set. The stop rule is not met: it needs two consecutive sets at or above 80%, and run 206 was 75.0%.
