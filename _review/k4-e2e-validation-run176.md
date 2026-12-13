# K4 E2E validation, run 176

Method: start from README.md, then the routing rules (Rule 1, one component; Rule 4, value or permission). Module detail and index documents for `src/autocompact-reconcile.ts`, `src/api-key.ts` and `src/agent-version.ts`. Where a topic was not in those, a search inside `knowledge/` located the supporting text in the deep-branch, home-path and CLI behaviour documents. No file under `teamai-cli` was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (lines 182-183); 21_Module_Index_Root_A.md (row autocompact-reconcile.ts); 04_Tool_Adapters_Design.md (autoCompact descriptor, lines 85 and 172) | Declined: the KB gives only the constants (CLAUDE_BUFFER = 33_000, WINDOW_MIN = 100_000, WINDOW_MAX = 1_000_000) and not the formula that produces autoCompactWindow, nor the N values where it declines. | not checked | pending |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md, section api-key.ts (line 173); 59_Deep_Branches_Round15.md (table row for ~/.teamai/apikey) | Answer: the file ends at mode 0600. saveApiKey writes with mode 0600 and then re-applies it with chmodSync; the KB says the mode is set at create and re-applied with chmodSync, which yields 0600 on an existing file. The 0644 case is not written out in the KB. | not checked | pending |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md, section agent-version.ts (lines 130-137); 42_Module_Detail_Tool_Packages.md (tool-codebuddy detect.ts, line 186) | Partly declined: the KB says DETECTORS maps each tool id to a detector or null, but does not name the entries for workbuddy or codebuddy-ide, nor say whether codex has a detector. 42 says WorkBuddy's version is read from /Applications/WorkBuddy.app, but the KB does not link that to getAgentVersion. | not checked | pending |
| 4 | 2 (call relationships) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (lines 184 and 189) | Declined: the KB records only the lock (<autoCompactRecordPath()>.lock, 20 attempts at 100 ms, returns null when held) and the caller in src/pull.ts. It gives neither the call order nor the condition for saveAutoCompactRecord, and it does not name saveAutoCompactRecord. | not checked | pending |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md, section agent-version.ts (lines 132-137) | Partly answered: a failed probe returns '' and that failure is cached for the process lifetime, so no retry happens. The KB does not name VERSION_CACHE (it says in-process Map) or the helper that receives the detector and probe, so those parts are declined. | not checked | pending |
| 6 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (lines 182, 186, 351); 04_Tool_Adapters_Design.md (line 85) | Declined: the KB says the Codex target splices a number or null into the TOML text under model_auto_compact_token_limit and writes it, but it does not say whether an unrecorded line is overwritten, nor which change entry is reported. | not checked | pending |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts; search of all of knowledge/ for CLAUDE_CODE_AUTO_COMPACT_WINDOW | Declined: the environment override is not mentioned anywhere in the KB, and the KB does not say whether autoCompactWindow is kept or what change entry reconcile records. | not checked | pending |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (line 184) | Partly declined: the KB confirms a lock file beside the record (<autoCompactRecordPath()>.lock). It does not give the record's file name or directory, whether it is scoped to a project or a machine, or what its entries are keyed by. | not checked | pending |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, section api-key.ts (lines 169 and 173); 59_Deep_Branches_Round15.md (table row); 18_CLI_Behaviour_Machine_and_Hooks.md (line 25) | Answer: saveApiKey writes ~/.teamai/apikey (<user home>/.teamai/apikey, mode 0600). ~ resolves through getUserHome(): the install home if one is set, otherwise HOME, then USERPROFILE, then os.homedir(). Caveat: the KB does not show getApiKeyPath calling getUserHome directly. | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md, section api-key.ts (lines 170-171); 59_Deep_Branches_Round15.md (line 85) | Answer: resolveApiKey returns the TEAMAI_API_KEY value. The KB says each env value is trimmed and must be non-empty, so three spaces trim to empty and TEAMAI_API_TOKEN is skipped. The KB does not contain this example; it is derived from the trim rule. | not checked | pending |
| 11 | 5 (error or failure) | 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts (lines 182, 186-187) | Partly declined: the KB says the dsh target throws when the file does not hold a YAML list of rows (line 523). It does not say that invalid YAML reaches that throw, which change entry is produced, or whether the record entry changes. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, cognitive boundary, "Explicitly not covered" table (internals of AI coding tools); 32_Module_Detail_Root_A.md, section autocompact-reconcile.ts | Declined: how Claude Code compacts is internal to Claude Code and is outside this KB. The KB only records that teamai writes autoCompactWindow. Measurement is not covered here; the source for the teamai side is src/autocompact-reconcile.ts at baseline 56fabd9e. | not checked | pending |

## KB gaps

- **Claude auto-compact translation (Q1):** the formula that turns a team threshold N into autoCompactWindow, and the N values where it declines. Only the constants are recorded.
- **Environment override (Q7):** CLAUDE_CODE_AUTO_COMPACT_WINDOW is not mentioned anywhere in the KB.
- **reconcileAutoCompactLocked internals (Q4):** the call order and the function saveAutoCompactRecord.
- **Auto-compact record (Q8):** the record file name, directory, scope (project or machine), and entry key.
- **Change entries (Q6, Q7, Q11):** the names and meanings of the change entries reconcile reports. No section documents them.
- **Codex overwrite rule (Q6):** whether an unrecorded model_auto_compact_token_limit line is replaced.
- **DSH invalid YAML (Q11):** the path an invalid cordis.patch.yml takes through reconcile.
- **Version detectors (Q3):** the DETECTORS entries for workbuddy, codebuddy-ide and codex, and the reason codex returns ''.
- **Version cache helper (Q5):** the name VERSION_CACHE and the helper that receives the detector and probe.
- **getApiKeyPath (Q9):** the KB does not confirm that getApiKeyPath uses getUserHome.
- **Claude Code internals (Q12):** outside the KB by design (README boundary table); not a gap that can be filled from teamai's documents.

## Code verification (run 176, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The constants are right (`src/autocompact-reconcile.ts:58-62`). The formula `tokens + CLAUDE_BUFFER` and the decline rule (window below `WINDOW_MIN` or above `WINDOW_MAX`, `:195-197`) were not given. |
| 2 | CORRECT | The file is written with mode 0600 and then `chmodSync(keyPath, 0o600)` re-applies it (`src/api-key.ts:55-57`), so an existing 0644 file ends at 0600. |
| 3 | PARTIAL | `codex` maps to `null` (`src/agent-version.ts:26`). `workbuddy` and `codebuddy-ide` use the CodeBuddy family detectors (`:46`, `:54`). The answer declined these entries. |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | Results are cached for the process lifetime in `VERSION_CACHE` (`src/agent-version.ts:17`, `:61`). The helper and the throw case were not answered. |
| 6 | NOT_IN_KB | Declined. |
| 7 | NOT_IN_KB | Declined. The override `CLAUDE_CODE_AUTO_COMPACT_WINDOW` is checked at `src/autocompact-reconcile.ts:191-192`. |
| 8 | PARTIAL | Only the lock file was recorded. The record's path and scope were declined. |
| 9 | CORRECT | `getApiKeyPath` returns `getUserHome()/.teamai/apikey` (`src/api-key.ts:23`). |
| 10 | INCORRECT | `process.env.TEAMAI_API_TOKEN || process.env.TEAMAI_API_KEY` (`src/api-key.ts:31`). Three spaces is truthy, so `TEAMAI_API_TOKEN` is taken, trims to empty, and `TEAMAI_API_KEY` is never read. The answer said `resolveApiKey` returns `TEAMAI_API_KEY`, which is wrong. |
| 11 | PARTIAL | The invalid-YAML path was declined. The throw for a non-list file was noted in the KB. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q2, Q9), PARTIAL 5/12 (Q1, Q3, Q5, Q8, Q11), INCORRECT 1/12 (Q10), NOT_IN_KB 3/12 (Q4, Q6, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
