# K4 E2E validation, run 148

Method: answers come from the knowledge base alone. Entry point: `README.md`, routing rules 1 to 4. Documents read: `01_Shared_Utilities_Design.md`, `04_Tool_Adapters_Design.md`, `10_Hooks_Design.md` (searched, no match), `15_Additional_Modules_Design.md`, `17_CLI_Behaviour_Sync_and_Setup.md` (one row), `32_Module_Detail_Root_A.md`, `33_Module_Detail_Root_B.md`, `34_Module_Detail_Root_C.md`, `41_Module_Detail_Packages_Core.md`, `42_Module_Detail_Tool_Packages.md`. Baseline: `56fabd9e`, generated 2026-11-28. No source file was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section "entries-under.ts"; 01_Shared_Utilities_Design.md, module table | `entriesUnder` lists a symlinked folder as one entry and does not enter it (it walks only when `entry.isDirectory()`); a missing or unreadable folder throws. The KB does not name the test that covers this. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section "fs-failure.ts"; 01_Shared_Utilities_Design.md, module table | `canList` returns true for a missing folder (ENOENT/ENOTDIR), false for a permission error (EACCES/EPERM), and rethrows an error that fails `FsFailureSchema` (no string `code`). | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, section "src/codex-desktop.ts" | On Windows, when `LOCALAPPDATA` is unreadable or missing, the result is the macOS candidate list only; with several `codex.exe`, the one with the newest mtime is appended. The KB does not separately describe an unreadable `OpenAI\Codex\bin` while `LOCALAPPDATA` is set. | not checked | pending |
| 4 | 2 (call relationships) | 33_Module_Detail_Root_B.md, section "pid-monitor.ts" | Only one caller is recorded: `dashboard-collector.ts:2423`; the KB does not claim the list is complete. The premise of delegation to `process-group.ts` is not supported: the KB says `isProcessAlive` calls `kill(pid, 0)` itself (`pid-monitor.ts:231-237`) and names no process-group function. | not checked | pending |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md, section "team-scripts.ts"; 17_CLI_Behaviour_Sync_and_Setup.md, scripts row; 33_Module_Detail_Root_B.md, section "post-pull.ts" | The KB does not name the env-building function in `team-scripts.ts`. It records that `TEAMAI_GIT_HOOK` is removed from the team-script env (`team-scripts.ts:88-89`). `postPull` is not a `runTeamScript` call; `runPostPull` sets only `TEAMAI_REPO` and `TEAMAI_POSTPULL_TIMEOUT_SEC`, so whether `TEAMAI_GIT_HOOK` reaches it is not settled. | not checked | pending |
| 6 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md, section "post-pull.ts"; 17_CLI_Behaviour_Sync_and_Setup.md, scripts row | The KB says the script path is checked to stay inside the clone, symlinks included (`post-pull.ts:96-99`), so the link to `/usr/local/lib/deploy.js` is refused and not run. Decision by `runDeclaredPostPull`. Any error is logged as "postPull: skipped" and the pull continues. The log level is not recorded. | not checked | pending |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md, section "5. Owned-file removal"; 34_Module_Detail_Root_C.md, section "skill-owned-files.ts" | No. `__pycache__/*.pyc` is owned only beside a `.py` already proven owned, so the `.pyc` is kept and counted as foreign. Helper: `isDerivedArtifact` (`skill-owned-files.ts:80-88`). | not checked | pending |
| 8 | 4 (where data is stored) | 15_Additional_Modules_Design.md, section "5. Owned-file removal" (built-in callers); 32_Module_Detail_Root_A.md, section "builtin-skills.ts" | Archive copies go to the `backupDir` built by `skillBackupDir` (`builtin-skills.ts:72-83`), and only built-in skill callers pass one. The KB does not record the path segments for run, base folder, tool or skill. It names `PRUNE_RUN_ID` (ISO timestamp plus pid, `builtin-skills.ts:62`) but does not say it is in the backup path. Partly answered. | not checked | pending |
| 9 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md, section "src/cursor-store.ts" | On macOS the file is `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb`. The KB names `cursorDiskKV` (INSERT OR REPLACE) and a `composerHeaders` row, but does not call `composerHeaders` a table. If the file is missing, it returns `{ ok: false }` with reason "state db missing" (`:595`), before the write path (`:626`); the KB does not state "writes nothing" in words. Partly answered. | not checked | pending |
| 10 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md, section "src/opencode-db.ts" | Not covered. The KB records only that `readOpencodeDb` reads `message` and `session_message` read-only, with a 30 s timeout, and returns empty tokens for a missing db or unsafe session id. It says nothing about invalid JSON in `data`, counting, or logging. Declined. | not checked | pending |
| 11 | 5 (error or failure) | 33_Module_Detail_Root_B.md, section "pid-monitor.ts"; 10_Hooks_Design.md (searched, no match) | Not covered. The KB says `ps` runs through `queryPsProcessTable` with a 2000 ms timeout. It records no `getProcessComm`, no module-level cache variable and no retry rule. Declined. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" table (performance, load and latency figures; runtime behaviour not verified by running the CLI) | Declined. The KB has no wall-clock or median timing for `readProcessTable` and excludes performance figures. Only the source and a real-CLI measurement can answer this. | not checked | pending |

## KB gaps

- Q1: the test that covers symlink handling in `entriesUnder` is not named.
- Q3: the KB does not separately cover an unreadable `OpenAI\Codex\bin` folder while `LOCALAPPDATA` is set.
- Q4: no full list of `src/` callers of `isProcessAlive`; the "delegates to process-group" premise is not supported by the KB.
- Q5: the env-building function in `team-scripts.ts` is not named; whether `postPull` uses that env is not recorded; the function in `post-pull.ts` that calls the env builder is not named.
- Q6: the log level for "postPull: skipped" is not recorded.
- Q8: the path segments of the backup directory, and whether `PRUNE_RUN_ID` is part of it, are not recorded.
- Q9: `composerHeaders` is not explicitly named as a table; no explicit "writes nothing" statement for the missing-db case.
- Q10: JSON parse handling of the `data` column in `readOpencodeDb` is not covered.
- Q11: `getProcessComm`, its module-level variable and the retry behaviour after a failed `ps -A` are not covered.
- Q12: timing data is outside the KB by design (performance figures are excluded).
- General: all answers rely on a baseline at `56fabd9e` (generated 2026-11-28). The routing rule 7 check against current source was not run, as instructed.

## Code verification (run 148, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The listed-not-entered rule for a symlink was stated. The test that covers it was declined. |
| 2 | PARTIAL | The `canList` outcomes were stated. Not verified in this pass. |
| 3 | PARTIAL | The macOS-only fallback and newest-mtime rule were stated. The unreadable-folder case was declined. |
| 4 | PARTIAL | `isProcessAlive` delegates to `mayBeRunning` (`src/pid-monitor.ts:237-239`), not to `kill(pid, 0)` as the answer said. The caller list is incomplete: `src/dashboard.ts` also calls it, besides `dashboard-collector.ts`. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | The clone-containment rule for the script path was stated (`src/post-pull.ts:96-99`). The log level was declined. |
| 7 | CORRECT | `isDerivedArtifact` gates a `.pyc` on a proven script (`src/skill-owned-files.ts:80`, `:237`), so the `.pyc` is kept. |
| 8 | PARTIAL | The backup directory builder was named. The path segments were declined. |
| 9 | PARTIAL | The macOS database path was stated. The table wording and the missing-file write behaviour were partly declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. `getProcessComm` exists (`src/pid-monitor.ts:168`) and keeps its result in `processTableRead` (`:53`), which the KB does not record. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q7), PARTIAL 7/12 (Q1, Q2, Q3, Q4, Q6, Q8, Q9), INCORRECT 0/12, NOT_IN_KB 3/12 (Q5, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
