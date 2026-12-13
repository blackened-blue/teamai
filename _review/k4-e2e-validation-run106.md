# K4 E2E validation, run 106

Method: knowledge base only. Entry point `README.md` (routing rules 1 to 4, cognitive boundary). No source repository was read. Questions from `_review/k4-questions-run106.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `12_Dashboard_Design.md` (BR-01, BR-02, Core mechanisms, NA-04, error table); `README.md` routing row "Dashboard" | `isLocalWrite` in `src/dashboard/http.ts:31-45` decides whether a non-GET request may proceed; `handleRequest` in `src/dashboard.ts:505-509` sends the 403 refusal. | not checked | pending |
| 2 | 1 (component responsibility) | `33_Module_Detail_Root_B.md` ("Update lock" section 3, "Verified names"); `18_CLI_Behaviour_Machine_and_Hooks.md` (lock row, `:428`) | `lockState` (`src/update.ts:465`) returns live, stale or missing, built on `inspectLock` (`:472-506`); the KB records no write inside `lockState`, so it reads as read-only, but no sentence says so explicitly. | not checked | pending |
| 3 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md` (progress marker, `PROGRESS_STREAMS_ENV`); `01_Shared_Utilities_Design.md` (env table, line 196) | Defined in `packages/shared/src/log.ts:40`; set to `'1'` in the env of each local command-step child by `src/workflow/drivers/local/local-driver.ts:1536`. | not checked | pending |
| 4 | 2 (call relationships) | `15_Additional_Modules_Design.md` (secret store, line 111); `45_Deep_Branches_Config_Stores_Ledger.md` (section 6, "Not verified"); `59_Deep_Branches_Round15.md` | `writeJsonAtomic` (`src/utils/fs.ts:392-422`) carries its own temp-file code: random-named temp, `wx` flag, chmod, then rename. The KB does not say it delegates to `writeFileAtomic`, and no fs-extra call list is recorded for it. | not checked | pending |
| 5 | 2 (call relationships) | `56_Deep_Branches_Round12.md` (steps 1 and 2); `18_CLI_Behaviour_Machine_and_Hooks.md` (`source add`, refusals); `34_Module_Detail_Root_C.md` (`source.ts`) | `sourceAdd` (`src/source.ts:454`) loads config, checks the team repo is editable, then runs `sourceAddLocked` under the source lock; inside, name derivation (`:469`) and name validation (`:477`) run before the duplicate-name check (`:486`). The earlier exits are the detached-clone refusal, lock failure, and the name refusals. | not checked | pending |
| 6 | 3 (allowed or refused) | `12_Dashboard_Design.md` (BR-02, Flow A, error table row 403, Common issues item 2) | Refused: the Origin is `https:`, but `isLocalWrite` accepts only a same-origin `http:` Origin (`src/dashboard/http.ts:31-45`), so the server returns 403 with `{"error":"Write requests must come from the local dashboard."}` (`src/dashboard.ts:507`). | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md` (`source add` refusals and exit codes); `56_Deep_Branches_Round12.md` (step 2 order) | Refused at `src/source.ts:492` ("already configured as alpha") before the remote clone at `:504`, so the remote is not contacted; exit code 1 via `refuse()`. | not checked | pending |
| 8 | 4 (where data is stored) | `01_Shared_Utilities_Design.md` (`writeFileAtomic` at `:272`); `59_Deep_Branches_Round15.md` (mode at `:279`) | KB gap: it records only the line number and mode of `writeFileAtomic`; the temp file's location and name are not documented. | not checked | pending |
| 9 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md` (`:428`); `33_Module_Detail_Root_B.md` (sections 1 and 3) | Lock at `~/.teamai/.update-lock` (`src/types.ts:2019-2021`). The KB names the holder's pid and the pid-namespace and host checks, but does not list the JSON field names of the payload. | not checked | pending |
| 10 | 5 (error or failure) | `33_Module_Detail_Root_B.md` (section 3, "Stale detection"; section 2, busy-lock warning) | Counted as held (live), since an unparseable file or one with no owner is live (`src/update.ts:490-493`); the user sees `Another update is in progress, skipping` with outcome skipped and exit 0. The text of the warning at `:490-493` is not recorded. | not checked | pending |
| 11 | 5 (error or failure) | `32_Module_Detail_Root_A.md` (doctor-git-exclude.ts); `76_Deep_Branches_Round32.md` (check ids table) | KB gap for the check title and fix text. It records only that the doctor-git-exclude module is read-only (writes no lock file and no `info/`), so the check does not remove the re-including rule; the re-include case is not described. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` (cognitive boundary, "Performance, load and latency figures"); `12_Dashboard_Design.md` | Declined: the KB has no performance or latency measurement, and no measurement file is recorded anywhere in it. | not checked | pending |

## KB gaps

- **Q4 and Q8, `writeFileAtomic` internals:** the temp-file path and name, and the fs-extra calls it makes, are not documented. Only its line (`src/utils/fs.ts:272`) and mode (`:279`) are recorded.
- **Q4, `writeJsonAtomic` fs-extra calls:** the KB describes its steps (random temp name, `wx`, chmod, rename) but not which fs-extra functions perform them.
- **Q2, lock writes:** no sentence states whether `lockState` writes. Read-only is inferred from the call chain.
- **Q9, update lock payload:** the JSON field names of the lock payload are not listed. The owner-token and holder-pid fields are only implied.
- **Q10, warning text:** the text of the warning for an unparseable or ownerless lock (`src/update.ts:490-493`) is not quoted.
- **Q11, doctor git-exclude check:** the check title "Delivered team resources are kept out of git", its fix text, and the handling of a re-including ignore rule are not documented.
- **Q5, call order:** the full ordered call list between `sourceAdd` and the duplicate-name check is not recorded. The order above comes from the Round 12 note and the line numbers.
- **Q12, performance:** not covered by design (declared boundary). No measurement data exists in the KB.
- **Baseline:** all answers reflect commit `56fabd9e` (KB README). Rule 7 applies to any claim a later reviewer checks against current source.

## Code verification (run 106, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `isLocalWrite` (`src/dashboard/http.ts:31-45`) decides; the 403 is written in `src/dashboard.ts:505-509`. |
| 2 | PARTIAL | `lockState` (`src/update.ts:465`) returns `inspectLock(...).state`, and `inspectLock` is at `:472-506`. The read-only conclusion was inferred; the answer did not check `inspectLock` for writes. |
| 3 | CORRECT | `PROGRESS_STREAMS_ENV` is defined at `packages/shared/src/log.ts:40`; the local driver sets it in the child env (`src/workflow/drivers/local/local-driver.ts:1536-1537`). |
| 4 | PARTIAL | `writeJsonAtomic` (`src/utils/fs.ts:392-422`) does not delegate: it writes a random-named temp with `wx`, chmods, and renames. The fs-extra call list was declined. |
| 5 | PARTIAL | The name and origin checks come before the clone; the complete call order was declined in the KB gap list. |
| 6 | CORRECT | `isLocalWrite` accepts only an `http:` Origin on the same host, so the `https:` Origin is refused; the 403 body matches `src/dashboard.ts:507`. |
| 7 | CORRECT | The repo-URL match refuses at `src/source.ts:492` before the remote clone at `:504`. The exit code was not re-checked. |
| 8 | NOT_IN_KB | Declined. The temp-file location and name are not in the KB. |
| 9 | PARTIAL | The path `~/.teamai/.update-lock` is right (`src/types.ts:2018-2020`). The payload field names were not given. |
| 10 | PARTIAL | An ownerless lock is counted as held (`src/update.ts:490-493`). The warning text at `:490-493` ("names no owner; treating it as held") was not quoted. |
| 11 | NOT_IN_KB | Declined. The check title "Delivered team resources are kept out of git" is in `src/doctor-git-exclude.ts:159` and `:178`. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q3, Q6, Q7), PARTIAL 5/12 (Q2, Q4, Q5, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q8, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
