# K4 end-to-end validation, run 274

Purpose: a fresh confirmation round after run 273 (58.3%). Runs 272 and 273 are not a pair. This run is the first of a new pair candidate only if run 275 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(274)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run274.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from seven of the eight chosen files. `src/import-repo.ts` contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 681); 21_Module_Index_Root_A.md (line 63) | The KB names the session file as `<sanitized session id>.json`, but does not name `sanitizeSessionId` or give its rule. | `sanitizeSessionId` (`src/contribute-check.ts:76-78`) replaces each character outside `a-z`, `A-Z`, `0-9`, `.`, `_` and `-` with `_`. | PARTIAL (the sanitized file name is in the KB; the function and its rule are not) |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 76) | `memberSettingRows` is part of the report of which level set each member setting. | `memberSettingRows` (`src/member-settings-report.ts:88-92`) turns each report into a row, skipping settings whose source is the default. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 570–573) | `resolveRoute` uses the configured route override for a name when it is not blank, and the default route otherwise. | `resolveRoute` (`src/local-agent.ts:613-618`). | CORRECT |
| 4 | 1 (component responsibility) | Searched the KB for `resolveTeamaiEntryScript`; none. The KB describes `resolveCliEntry` (32_Module_Detail_Root_A.md, line 248), which is a different function. | The KB does not describe `resolveTeamaiEntryScript`. | `resolveTeamaiEntryScript` (`src/builtin-hooks.ts:89-99`) returns `dist/index.js` next to the running bundle when it exists, and `null` otherwise. | NOT_IN_KB |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 671) | The KB gives `fetchLatestVersion` and its use by `checkForUpdate` in `update.ts`. It does not state that no other module calls it. | Callers: `src/update.ts:1054` only (its own file). No caller in another module. | NOT_IN_KB (the KB names no caller set, so the negative claim cannot be drawn from it) |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 769) | `buildDeliveryChecks` is called from `doctor.ts`. | Caller: `src/doctor.ts:989`. No other caller. | CORRECT |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 664, and line 672: "is not described here") | The KB says `restoreInterruptedBins` puts back shims that an interrupted update left out. It does not say whether it runs while an install is still in progress. | `restoreInterruptedBins` (`src/update.ts:237-243`) restores bin shims under the prefix. The callers and their timing were not traced. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 187) | `autoCompactRecordPath` is the base of the auto-compact record lock. The KB does not state which file it returns. | `autoCompactRecordPath` (`src/autocompact-reconcile.ts:99-101`) returns `<home>/.teamai/autocompact-managed.json`. | PARTIAL (the function is named and used for the lock; the file is not stated) |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 681) | `readContributeState` reads per-session state from `~/.teamai/sessions/<sanitized session id>.json`. | `readContributeState` (`src/contribute-check.ts:146`) reads the session path; the sessions directory is `src/types.ts:2009-2010`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 573); 48_Deep_Branches_Round4.md (line 84) | The KB says a `disabled: true` file returns `null`, and that legacy bindings are cleared on load. The KB says the rest of the body is outside its note. It does not say what happens to an invalid file. | `loadLocalAgentConfig` (`src/local-agent.ts:1032-1040`) reads the file with `readJson`. The handling of invalid JSON inside `readJson` was not traced. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai doctor` timing with 50 tools; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | Searched the KB for a reach test of a local agent endpoint; the KB describes the configured routes, not a reach. | Declined: the repository shows the configured route, not that the endpoint was reached. | Nothing to verify in the repository: reaching an endpoint is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 4 (rows 2, 3, 6, 9)
- PARTIAL: 2 (rows 1, 8)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 4, 5, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (4 + 2) / 12 = 50.0%.

## KB gaps

- **`sanitizeSessionId` (row 1).** The function and its rule are not in the KB (`src/contribute-check.ts:76-78`).
- **`resolveTeamaiEntryScript` (row 4).** Not in the KB (`src/builtin-hooks.ts:89-99`).
- **Callers of `fetchLatestVersion` (row 5).** The KB names the in-file caller only; it does not state that no other module calls it (`src/update.ts:1054`).
- **`restoreInterruptedBins` timing (row 7).** The KB marks it "not described here" (`src/update.ts:237`).
- **Invalid local-agent config (row 10).** The KB does not say what happens to an invalid `config.json` (`src/local-agent.ts:1032-1040`).
- **File returned by `autoCompactRecordPath` (row 8).** The KB uses it only as the lock base.

## Stop rule

This run is valid. It scored 50.0%, below 80%. Run 273 (58.3%) came immediately before it, so runs 273 and 274 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 275 and 276 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 273 (see the quality report), which this run did not change.
