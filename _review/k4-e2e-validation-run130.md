# K4 E2E validation, run 130

Method: start from README.md routing (Rules 1 to 4, quick navigation table, cognitive boundary). Routed documents: 01, 14, 18, 32, 33, 34, 35, 40, 41, 50, 51, 69, plus the README boundary table. Passages were located by searching inside those documents and then read in context. No source repository was read. Code verification is not checked for any row, as instructed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 01_Shared_Utilities_Design.md (Flow 3, home.ts row); 41_Module_Detail_Packages_Core.md (home.ts) | `memberHome()` (home.ts:62-75) returns the member's home; it reads HOME, then USERPROFILE, then os.homedir(), normalises the result, and throws "Unable to determine the user home directory" when all three are empty. `getUserHome()` is the one that prefers the install home. | not checked | pending |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (doctor-sandboxes.ts section) | Partial: an unlocated profile fails with the locator's message, and a located one gets a `canStart()` check. The check name text and the source of the fix text are not recorded in the KB, so those parts are declined. | not checked | pending |
| 3 | 1 (component responsibility) | 51_Deep_Branches_Round7.md (Mapping, Rule); 50_Deep_Branches_Round6.md (§1, runChecks shape) | A `'warn'` outcome becomes `{ ok: true, warning: true, fix }`; a plain `false` gives `ok: false`. The KB does not state the fix value for a plain `false`, and it does not verify which checks return `'warn'`. | not checked | pending |
| 4 | 2 (call relationships) | 69_Deep_Branches_Round25.md (§ on the preAction hook, src/index.ts:142-147); 41_Module_Detail_Packages_Core.md | Declined for `attemptCloneHome`: the KB does not mention it. It records only that the preAction hook sets an in-process install home at src/index.ts:142-147. The import source, arguments, first call, and the unparsed-marker return are not covered. | not checked | pending |
| 5 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md (doctor, Writes with --fix); 14_Uncovered_Modules_Design.md (sweepLeftovers, sweepRunLeftovers); 33_Module_Detail_Root_B.md (removeZombieLocks) | Under `--fix`, before the checks are built (doctor.ts:1226-1243, buildChecks at 1250): 1) `removeZombieLocks` for lock files, with roots at the teamai home and the business repo's `.teamai` (doctor.ts:845-851); 2) `sweepRunLeftovers` (doctor.ts:1237); 3) `releaseRemovedCheckoutHooks` (doctor.ts:1241, not read further). The enclosing function that supplies the lock roots and the step skipped without a team config are not in the KB. | not checked | pending |
| 6 | 3 (allowed or refused) | 69_Deep_Branches_Round25.md (Earlier exit); 50_Deep_Branches_Round6.md (§1, not-initialized report at doctor.ts:1203); 18_CLI_Behaviour_Machine_and_Hooks.md (Exit codes) | Inferred, not stated outright: the not-initialised exit (doctor.ts:1195-1213) returns before the `--fix` block (doctor.ts:1226), so no cleanup should run. The result is a single check, "TeamAI is not initialized", with exit code 1. | not checked | pending |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (tool-home.ts section); 23_Module_Index_Root_C.md; 43_Module_Detail_Scripts_Plugin_Website.md (imports) | Declined: the KB lists `realHost` only as an export and an import, and does not describe its body. It records only that `toolHome()` returns the moved home or the default, and that the XDG variables never move. The mechanism for the host environment is not covered. | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md (src/utils/cache-index.ts section: `.cache-index.json` at :13, getCacheRoot at :96-98, loadCacheIndex at :125-148); 01_Shared_Utilities_Design.md (config table) | The index is read from `.cache-index.json` under the cache root, which is `TEAMAI_CACHE_DIR` when set, else `<home>/.teamai/cache/repos`. Partial: the KB writes `<home>` without naming the home function, so whether the install home applies is not recorded. | not checked | pending |
| 9 | 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md (run-location.ts section) | `projectPartitions()` scans `projectsRootDir(memberHome())`, which is the member's home and not the install home. A partition's `config.yaml` must be a readable regular file that parses with `LocalConfigSchema` and has `scope: 'project'`. The memberHome-not-install-home point follows from 41, where `memberHome` does not read `installHome`. | not checked | pending |
| 10 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md (run-location.ts failure conditions); 37_Module_Detail_WikiEngine_Benchmark_CI.md | Declined for `attemptCloneHome`: the KB does not cover it. It records that `findAttemptRun` returns `invalid_arguments`, `wrong_attempt`, or the `findRunConfig` error object (run-location.ts:116-125), but not what `attemptCloneHome` returns, prints, or how the preAction hook handles it. | not checked | pending |
| 11 | 5 (error or failure) | 50_Deep_Branches_Round6.md (§1, report type); 69_Deep_Branches_Round25.md (Earlier exit); 18_CLI_Behaviour_Machine_and_Hooks.md (Exit codes) | The top-level JSON keys are `ok`, `scope`, `runMode`, and `checks`; `packages`, `notes`, and `memberSettings` are absent on this path. The exit code is 1. The KB does not record the `scope` value on this path (the type is `string \| null`, and the normal path defaults to `'user'` at doctor.ts:1217). | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md (Cognitive boundary: "Performance, load and latency figures"); 01_Shared_Utilities_Design.md (no timing data) | Declined: the KB has no timing or benchmark measurements. The README states that performance and latency figures are not covered, and `attemptCloneHome` is not in the KB at all. | not checked | pending |

## KB gaps

- `attemptCloneHome`: no entry anywhere in the KB. This blocks Q4 and Q10, and the Q12 measurement is outside the KB's scope.
- The preAction hook's call into `attemptCloneHome` and its import source (Q4). The KB records only the install-home set at src/index.ts:142-147.
- `realHost()`: its body and the way it keeps tool-home variables under an active install home (Q7).
- `buildSandboxProfileChecks`: the check name text, and where the fix text comes from (Q2).
- The fix value for a plain `false` outcome in `runChecks` (Q3). The KB also says it did not verify which checks return `'warn'`.
- The enclosing function that supplies the lock-file roots at doctor.ts:845-851 (Q5).
- Which cleanup step is skipped when the team config is absent (Q5). `releaseRemovedCheckoutHooks` was not read further.
- An explicit statement that `--fix` cleanup is skipped on the not-initialised path (Q6). The answer rests on line order.
- The `scope` value on the not-initialised JSON report (Q11).
- Whether `getCacheRoot`'s `<home>` uses the install home or the member home (Q8).
- Routing note: the README routes these questions to component documents that cover them only partly. I located passages inside the routed documents with search and read each one in context. The routed documents were not read end to end.

## Code verification (run 130, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `memberHome` (`packages/shared/src/home.ts:62-75`) reads `HOME`, then `USERPROFILE`, then `os.homedir()`, and throws when all are empty. |
| 2 | PARTIAL | The locator-message case was named. The check name and fix source were declined. |
| 3 | PARTIAL | The `'warn'` mapping was named. The fix value for a plain `false` was declined. |
| 4 | NOT_IN_KB | Declined. `attemptCloneHome` exists (`src/index.ts`, `src/workflow/place/clone.ts`), which the KB does not name. |
| 5 | PARTIAL | The order is right: `removeZombieLocks` (`src/doctor.ts:1226-1228`), then `sweepRunLeftovers` (`:1237`), then `releaseRemovedCheckoutHooks` (`:1241`). The enclosing roots function and the skipped step were not given. |
| 6 | PARTIAL | The not-initialised path is inferred from line order. The answer said so. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The cache index path is right. Whether the install home applies was flagged as unknown. |
| 9 | PARTIAL | The `config.yaml` requirement is stated. The memberHome scan was not verified. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | The `scope` field is `string | null` (`src/doctor.ts:175`). The exact keys on this path were not confirmed. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q1), PARTIAL 7/12 (Q2, Q3, Q5, Q6, Q8, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 3/12 (Q4, Q7, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
