# K4 end-to-end validation, run 110

Source questions: `_review/k4-questions-run110.md` (12 questions).
Method: answers come from the knowledge base only. Start point is `README.md` (routing rules). No source repository was read.
Documents consulted, by routing: 10 Hooks, 01 Shared Utilities, 02 Default Resources, 07 Resource Sync, 06 Codebase Knowledge, 11 Dev and Verification, 14 Uncovered Modules, 17, 18, 20 CLI Behaviour, 32, 33, 40 Module Detail, 21, 22, 28 Module Index.
Two documents outside the routing were checked by grep only: 49 Deep Branches Round 5 and 51 Deep Branches Round 7 (for Q4 and Q12).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 10_Hooks_Design.md, Sub-modules table (`src/hook-fast-path.ts`), BR-03, Flow A; 33_Module_Detail_Root_B.md, `hook-fast-path.ts` section | `argvVerdict` (src/hook-fast-path.ts:91) decides from argv and env; the launcher check is at :101-104. The KB does not name the verdict returned for a non-`workflow` `TEAMAI_LAUNCHED_BY`, and does not state whether stdin is read for it. Verdict set is full, skip and payload (Flow A), so skip is likely but not stated. | not checked | pending |
| 2 | 1 (component responsibility) | 01_Shared_Utilities_Design.md, Sub-modules (`regular-file.ts`), Flow 2, Error types | Package is `packages/shared` (`@teamai/shared/regular-file`). The KB records no size limit in `readRegularFile`. Its only pre-read check is file type: the opened handle is checked before any byte is read, and a link, pipe, directory, device or socket raises `NotRegularFileError` (regular-file.ts:39). | not checked | pending |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, `folder-markers.ts` section; 02_Default_Resources_Design.md, Data Model | Constant is `FOLDER_MARKERS` (src/folder-markers.ts:19-31). The test function is `holdsMarker(dir, marker)` (:39-50), which lists the directory and does an exact string match (:42). The KB gives no reason for comparing listed names instead of testing the path. | not checked | pending |
| 4 | 2 (call relationships) | 07_Resource_Sync_Design.md, `--force` row in Configuration; 17_CLI_Behaviour_Sync_and_Setup.md, 4.6 Fast path and 4.2 failure rows; 33_Module_Detail_Root_B.md, `pull` Step 1b and Step 3.5 bullets; 49 and 51 (grep only) | Fast path needs `!force`, `!dryRun` and no submodule change (pull.ts:2324), plus matching revision, targets and places. Env refresh on that path is referenced only at pull.ts:1012-1014 ("Could not refresh env variables"); the function is not named. Learnings refresh is Step 3.5, `syncLearningsAndRebuildIndex` (pull.ts:2104), skipped only on dry run or inline run (pull.ts:2106). The KB does not say whether the fast path reaches Step 3.5. | not checked | pending |
| 5 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 4 flag table; 32_Module_Detail_Root_A.md, `cache-cmd.ts` section; 40_Module_Detail_Scorers_Resources_Utils.md, `cache-index.ts` section | `src/index.ts:1703-1718` (cache flags run first) → `cacheCmd` (`src/cache-cmd.ts:72`) → `runGc` (cache-cmd.ts:152-159) → `gcCache` (`src/utils/cache-index.ts:303`), which selects repo directories for removal. The call that deletes the directory is not named in the KB. | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 6 (dry-run allowlist); 32_Module_Detail_Root_A.md, `cache-cmd.ts` GC run bullet | Implied: `import` is on the preview allowlist, because only `--from-iwiki`, `--from-tools` and `--from-claude` are refused. `runGc` passes `dryRun` into `gcCache`. The KB does not say whether `gcCache` deletes or rewrites the index under dry run, so the deletion and index questions are not covered. | not checked | pending |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md, section 6, `teamai remove` (Refusals, Exit codes) | Exit 1, with `Unsupported resource type: learnings. Supported types: skills, rules, agents, mcp` (src/remove.ts:24-25). The check is in the entry (remove.ts:16-82), before the core (remove.ts:93-399), so no file change is implied. The KB does not state "no file change" explicitly. | not checked | pending |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, `cache-cmd.ts` Status bullet; 40_Module_Detail_Scorers_Resources_Utils.md, `cache-index.ts` section; 01_Shared_Utilities_Design.md, Configuration table | Index file `.cache-index.json`. Default cache root `~/.teamai/cache/repos`. Environment variable `TEAMAI_CACHE_DIR` moves the root. | not checked | pending |
| 9 | 4 (where data is stored) | 10_Hooks_Design.md, CF-07, BR-09, Common Issue 7; 33_Module_Detail_Root_B.md, `hook-fast-path.ts` and `hook-dispatch-cli.ts` sections | A payload over 16 KB is written to a file for the background child (hook-fast-path.ts:59, :280). The KB gives no directory, file-name pattern or mode for it. The only documented temp layout (`os.tmpdir()/teamai-hook-<pid>-<timestamp>.json`) is the Windows WMI path, not this one. Stale-file cleanup is documented as Windows only, which conflicts with 10 BR-09. | not checked | pending |
| 10 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md, `cache-index.ts` section (lines 958, 962 and 1468) | Not reliably answerable. Line 1468 says `loadCacheIndex` throws for an index over 10 MB, and in the same bullet says "it does not throw". Line 962 says any read or parse failure returns an empty index. The KB does not record what `--cache-status` prints, nor whether it writes the index on that path. | not checked | pending |
| 11 | 5 (error or failure) | 34_Module_Detail_Root_C.md, `uninstall.ts` entry bullet (line 597); 18_CLI_Behaviour_Machine_and_Hooks.md, `uninstall` exit codes (line 457) | Exit code 2. Message `Unknown tool "Nonesuch". Available tools: ...` (uninstall.ts:3792-3793). It returns straight after the check (uninstall.ts:3787-3795), so no file removal is implied; the KB does not state this explicitly. | not checked | pending |
| 12 | 6 (knowledge boundary) | 11_Dev_and_Verification_Design.md, Monitoring (agent wait budget); 10_Hooks_Design.md, Monitoring; 51_Deep_Branches_Round7.md, section 1 (grep only) | Declined. The KB states the wait budget counts processes and files, "not elapsed time". No median milliseconds figure is recorded for `hook-dispatch post-tool-use` on macOS. | not checked | pending |

## KB gaps

1. **Q1:** The verdict returned for a non-`workflow` `TEAMAI_LAUNCHED_BY` is not named. Whether `runHookFastPath` reads stdin for that verdict is not stated.
2. **Q2:** No size limit is described for `readRegularFile`. Only the file-type refusal is documented.
3. **Q3:** No rationale is recorded for comparing `readdir` names instead of testing the path. This is probably a case-sensitivity point, but the KB does not say so.
4. **Q4:** The function that re-delivers env on the unchanged-revision path is not named, and the KB does not say whether that path reaches the learnings refresh (Step 3.5).
5. **Q5:** The function that calls the directory delete inside `gcCache` is not named.
6. **Q6:** Whether `gcCache` honours `dryRun` (no deletion) and whether a GC run rewrites `.cache-index.json` are not documented.
7. **Q8:** None. Answered in full.
8. **Q9:** The directory, file-name pattern and mode for the over-16 KB payload file are missing. The removal rule conflicts: 10 BR-09 says the next background pass removes stale payloads, while 33 says `sweepStalePayloads` returns 0 unless the platform is Windows.
9. **Q10:** Conflicting statements on `loadCacheIndex` above 10 MB (throws, or returns an empty index), and the `--cache-status` output text is not documented.
10. **Q11:** The "Available tools" list is not enumerated. The absence of file removal is implied by the early return, not stated.
11. **Q12:** The KB records counts only, not elapsed time. The requested median milliseconds figure is outside the knowledge base by design.
12. **Routing:** Q4 and Q12 needed documents outside the routing table (49, 51). The routing table has no entry for the agent wait budget or the fast-path env and learnings sequence. Suggested addition: a routing row for `pull` fast path and wait budget that names 51 and 17 §4.6.

## Code verification (run 110, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `argvVerdict` (`src/hook-fast-path.ts:91`) returns `{ kind: 'skip' }` for a launcher other than `workflow` (`:101-104`). The answer said skip was likely and did not state it. |
| 2 | CORRECT | `packages/shared/src/regular-file.ts` has no size limit, and the file-type refusal is `NotRegularFileError` (`:39`). The answer's conclusion matches. |
| 3 | PARTIAL | `FOLDER_MARKERS` and `holdsMarker` (`src/folder-markers.ts:39-50`) are named. The reason for comparing listed names was declined. |
| 4 | PARTIAL | The learnings refresh and the Step 3.5 conditions are named. The env function on the fast path and whether the fast path reaches Step 3.5 were not answered. |
| 5 | PARTIAL | `src/index.ts` (cache flags) → `cacheCmd` → `runGc` → `gcCache` (`src/utils/cache-index.ts:303`) is the chain. The deleting call inside `gcCache` was not named. |
| 6 | PARTIAL | `gcCache` takes `dryRun` (default false) at `src/utils/cache-index.ts:303-310`. The answer declined whether dry run deletes or rewrites the index. |
| 7 | CORRECT | `Unsupported resource type: learnings. Supported types: skills, rules, agents, mcp` with exit 1 (`src/remove.ts:24-25`). |
| 8 | CORRECT | `INDEX_FILENAME = '.cache-index.json'` (`src/utils/cache-index.ts:13`); root `TEAMAI_CACHE_DIR` or `~/.teamai/cache/repos` (`:96-98`). |
| 9 | PARTIAL | The 16 KB threshold is right (`src/hook-fast-path.ts:59`). The directory, file-name pattern and mode were not given. |
| 10 | NOT_IN_KB | Declined. `loadCacheIndex` does throw above 10 MB (`src/utils/cache-index.ts:125-148`, `exceeds max allowed size 10MB`), but the `--cache-status` output and index write were not answered. |
| 11 | CORRECT | `Unknown tool "Nonesuch". Available tools: ...` with `process.exitCode = 2`, returning before any removal (`src/uninstall.ts:3787-3795`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q2, Q7, Q8, Q11), PARTIAL 6/12 (Q1, Q3, Q4, Q5, Q6, Q9), INCORRECT 0/12, NOT_IN_KB 1/12 (Q10), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
