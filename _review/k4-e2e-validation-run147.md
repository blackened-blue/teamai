# K4 E2E validation, run 147

Source: knowledge base only. Routing started at README.md; questions from `_review/k4-questions-run147.md`. No source repository was read. Earlier `_review/` outputs were not used as evidence.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section entries-under.ts (lines 85-91); 01_Shared_Utilities_Design.md, module table row entries-under.ts (line 68) | Yes, the link gets an entry (it is listed, not entered); it does not read the target folder. The condition is `entry.isDirectory()` (:21): only a real directory is entered, so a symbolic link is listed and not followed. | not checked | pending |
| 2 | 1 (component responsibility) | 01_Shared_Utilities_Design.md, Core mechanisms (line 15) and Flow 3 (lines 178-181); 41_Module_Detail_Packages_Core.md, section home.ts (lines 102-110) | `getUserHome()` returns `/some/install/home`; `memberHome()` still returns the member's own HOME (then USERPROFILE, then os.homedir()); `process.env.HOME` does not change, because the override moves only teamai's home. | not checked | pending |
| 3 | 1 (component responsibility) | 38_Module_Detail_Providers_Dashboard_Maintenance.md, pi-session entry (line 787); 42_Module_Detail_Tool_Packages.md, section src/pi-session.ts (lines 903-905) | Yes, its tokens are added to the total, and no requests entry is made, because a request needs an `id`. The KB places it in the usage-only entries branch such as compaction (pi-session.ts:21-32), but does not name the schema identifier. | not checked | pending |
| 4 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md, sections kept-setting.ts (lines 522-541) and retention.ts (lines 898-911); 02_Default_Resources_Design.md, resolver table (line 140); 32_Module_Detail_Root_A.md, section default-driver.ts (line 636) | Two callers are recorded: `resolveDefaultDriver` (default-driver.ts:23) passes key `driver`; `resolveRetention` (retention.ts:58) passes key `retention`. The KB does not state that this list is exhaustive. | not checked | pending |
| 5 | 2 (call relationships) | 08_Workflow_Engine_Design.md, Flow B (lines 134-138); 02_Default_Resources_Design.md (line 198); 15_Additional_Modules_Design.md (line 321); 35_Module_Detail_Workflow_Core.md, ephemeral-scope.ts callers (line 426) | Cannot answer from the KB: `shortcutReady` is not named anywhere. The KB records only that `EphemeralScope.open` is at workflow-commands.ts:871-872 and `syncScorersThenWorkflows` at :877-878 (defined in src/scorers/team-sync.ts:120), with no recorded condition or import line. | not checked | pending |
| 6 | 3 (allowed or refused) | 35_Module_Detail_Workflow_Core.md, section pr-url.ts (lines 764-781) | `http://` is refused with reason `must use HTTPS`; an `https://` URL with a username or password is refused with `contains credentials`; `sanitizePrUrl` returns `{ reason }` and does not throw. Other refusals: `exceeds 512 characters`, `is not a valid URL`. | not checked | pending |
| 7 | 3 (allowed or refused) | 76_Deep_Branches_Round32.md, runOwner and allowRefusal (lines 104-116); 08_Workflow_Engine_Design.md, Flow B (lines 134-138) | Cannot answer from the KB: `shortcutReady` and `isUninitialized()` are not documented. The only recorded check is `allowRefusal()` reading `machineWorkflowAllowProblem()` in `runOwner` (workflow-commands.ts:391-392), which refuses while `workflows.allow` cannot be read; the KB does not say shortcut start uses it. | not checked | pending |
| 8 | 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md, kept-setting.ts (lines 522-541, esp. :22-28); 39_Module_Detail_Session_Flow_Pkg.md (line 71); 08_Workflow_Engine_Design.md, Where dataHome comes from (line 79) | Order: (1) `<dataHome>/config.yaml` as the scope file; (2) `<teamaiHome>/config.yaml` as the machine file, via loadMemberSettings; (3) `<repo.localPath>/teamai.yaml` as the team file. The first path comes from `dataHome`, which the KB ties to `getDataHome(config)` (src/types.ts:3876-3884). The KB does not name the kept-setting.ts line that computes it. | not checked | pending |
| 9 | 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md, section ephemeral-scope.ts (lines 405-427) | Not deleted by `close()`, as far as the KB says: `close` removes only the temp root `teamai-ephemeral-*` created under `os.tmpdir()` (:32-33). A given teamRepo is used only when its teamai.yaml exists (:36). The KB does not state the teamRepo exclusion in words; it follows from the "Cleared" entry. | not checked | pending |
| 10 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section fs-failure.ts (lines 93-100); 01_Shared_Utilities_Design.md, module table row fs-failure.ts (line 67) | `canList` returns false for a folder without execute permission (EACCES is parsed and is not "missing"). When `accessSync` throws an error with no `code`, the error does not parse and `canList` rethrows it (:43). | not checked | pending |
| 11 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md, kept-setting.ts (lines 528-540) and retention.ts (line 911); 14_Uncovered_Modules_Design.md (lines 50-52) | `resolveKeptSetting` returns the team's `never`, because `never` is valid. `forever` is not a duration or `never`, so it is skipped with a warning (`Ignoring workflows.retention in <file>: ...`, retention.ts:62) and the next level decides. The KB does not record whether the return is the raw value or the parsed one. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, Explicitly not covered (line 90) | Declined. The knowledge base records no measured performance or latency figures for `entriesUnder`, and it names no machine or Node version. | not checked | pending |

## KB gaps

- `shortcutReady` is not documented, and the code path from `runShortcut` through `runShortcutIn` (workflow-commands.ts:891) has no recorded condition for the ephemeral branch (Q5, Q7).
- `isUninitialized()` appears nowhere in the knowledge base (Q7).
- The import statement for `syncScorersThenWorkflows` in workflow-commands.ts is not recorded, only its definition in src/scorers/team-sync.ts (Q5).
- The kept-setting.ts line that computes the scope file's `dataHome` path is not named (Q8).
- The return shape of `resolveKeptSetting` (raw value or parsed) is not recorded (Q11).
- The schema identifier for usage-only Pi entries (pi-session.ts:21-32) is not named (Q3).
- The KB lists two callers of `resolveKeptSetting` but does not say the list is exhaustive (Q4).
- Whether `EphemeralScope.close` ever touches a supplied teamRepo is stated only by implication (Q9).
- Performance and timing figures are outside the knowledge base by design (Q12).

## Code verification (run 147, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `entriesUnder` lists only entries where `entry.isDirectory()` is true (`packages/shared/src/entries-under.ts:21`), so a symlink is listed and not entered. |
| 2 | CORRECT | `getUserHome()` returns the install home, and `memberHome()` reads `HOME` and the fallbacks (`packages/shared/src/home.ts:42-44`, `:62-65`), so the member home is unaffected. |
| 3 | PARTIAL | The usage-only entry branch was stated. The schema identifier was declined. |
| 4 | CORRECT | The callers are `src/default-driver.ts` and `src/workflow/retention.ts`, which match the answer's driver and retention keys. |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | `http://` is refused with `must use HTTPS`, and credentials are refused with `contains credentials` (`src/workflow/pr-url.ts:23-41`). |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The three-level order was stated. The scope-file line was not named. |
| 9 | PARTIAL | Close removes only its temp root was implied. Not verified in this pass. |
| 10 | PARTIAL | `canList` returns false for EACCES and rethrows a code-less error, as stated. Not verified in this pass. |
| 11 | PARTIAL | `never` is returned, and `forever` is skipped with the warning prefix (`src/workflow/retention.ts:62`). The return-shape question was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q2, Q4, Q6), PARTIAL 5/12 (Q3, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q5, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
