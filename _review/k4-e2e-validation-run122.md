# K4 E2E validation, run 122

Answers come from the knowledge base only. Source files were not read. Questions: `_review/k4-questions-run122.md`. Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 36_Module_Detail_Workflow_Runtime.md, section runtimes/layers.ts (Types, Layout rule); 05_Runtimes_Design.md (context only) | Three values: personal, team and teamai; the teamai layer reads a kind's definitions from teamai's own package, and the KB names no subfolder for it | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section Package shared, log.ts (writeInfoLine); 01_Shared_Utilities_Design.md, log.ts module map and Configuration | writeInfoLine writes to stderr with no progress prefix, because the mark is added only when TEAMAI_PROGRESS_STREAMS is '1' | not checked | pending |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, section types.ts; teamai-cli-Deployment-Architecture.md §7 (self mode local path) | Declined for the repo.localPath comment and the businessRepoRoot link, which the KB does not record; partial: self mode uses `<repo>/.teamai` as its local path (src/init.ts:1614) | not checked | pending |
| 4 | 2 (call relationships) | 34_Module_Detail_Root_C.md, sections read-only.ts and save-session.ts; 38_Module_Detail_Providers_Dashboard_Maintenance.md, assertCanPromote | Import sites are push, save-session, contribute, push-file, remove and maintenance/promotion-publish; direct calls are recorded only at save-session.ts:146 and promotion-publish.ts:25; the operation string that teamai remove passes is not recorded | not checked | pending |
| 5 | 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/teamwiki-root.ts; 06_Codebase_Knowledge_Design.md, Mutual exclusion | lockTeamwiki takes the import lock and calls acquireImportLock via a dynamic import at teamwiki-root.ts:57; the KB does not record the call made before it or the holder path, so those parts are declined | not checked | pending |
| 6 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md, section read-only.ts; 07_Resource_Sync_Design.md, Flow A step 3; teamai-cli-Deployment-Architecture.md §3.2 | assertNotReadOnly refuses only the http kind; pull is not among its recorded import sites, while contribute and remove are; the first sentence of each refusal message is not in the KB, so it is declined | not checked | pending |
| 7 | 3 (allowed or refused) | 06_Codebase_Knowledge_Design.md, Core Flows (assertTeamwikiWritable); 40_Module_Detail_Scorers_Resources_Utils.md, sections teamwiki-root.ts and git.ts (assertAttachedTeamRepo) | A write into a team clone's teamwiki/ is refused on the import path when the clone is checked out at a fixed commit; whether the same check applies to a teamwiki passed with --output is not stated, so that part is unsettled | not checked | pending |
| 8 | 4 (where data is stored) | teamai-cli-Deployment-Architecture.md §7 (~/.teamai/config.yaml); 01_Shared_Utilities_Design.md, home.ts (getUserHome, memberHome); 38_Module_Detail_Providers_Dashboard_Maintenance.md (getUserConfigPath cited as the machine file) | Probably ~/.teamai/config.yaml; the KB never quotes getUserConfigPath's body, so this is inferred; the home comes from the install home if set, else HOME, then USERPROFILE, then os.homedir() | not checked | pending |
| 9 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/import-lock.ts; 01_Shared_Utilities_Design.md, Mutual exclusion (import-lock.ts uses memberHome) | Stored at `<member home>/.teamai/locks/import-<first 16 hex chars of sha256(holder)>.lock`; the name depends only on the holder string, and the KB does not say what holder a teamwiki import uses | not checked | pending |
| 10 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/git.ts (getDefaultBranch); 03_Git_Providers_Design.md (context only) | getDefaultBranch returns main (the final fallback); a later call for the same path in the same process reuses that cached answer | not checked | pending |
| 11 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/import-lock.ts; 01_Shared_Utilities_Design.md, Mutual exclusion and Error types | Probably no lock: a 30-minute-old lock is under the 2-hour LOCK_TTL_MS, and a lock that cannot be taken throws ImportLockHeldError; how a lock from another host is judged live is not recorded, so this is unsettled | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (performance, load and latency; runtime behaviour not verified by running the CLI) | Declined: the KB has no measured timing for teamai pull or for a 500-skill team repo, and it states the CLI was never run against a real home | not checked | pending |

## KB gaps

- **types.ts (Q3, Q8):** the module detail does not record the getUserConfigPath body, the comment on repo.localPath, or how businessRepoRoot relates to it.
- **assertNotReadOnly (Q4, Q6):** the operation strings passed at call sites and the refusal message texts are not recorded; contribute and remove are known only as import sites.
- **lockTeamwiki (Q5):** the function that runs before acquireImportLock and the holder argument are not recorded.
- **Import lock (Q9, Q11):** the holder value for a teamwiki import and the rule for judging a lock from another host as live are not recorded.
- **Teamwiki write with --output (Q7):** the KB does not say whether assertTeamwikiWritable applies to a root given by --output.
- **layers.ts (Q1):** the subfolder of teamai's package that the teamai layer reads is not named.
- **Timing data (Q12):** no measured figures exist. This is an expected boundary, not a retrieval miss.
- **Code freshness:** nothing was checked against source, as the run rules required; Rule 7 applies to every answer above.

## Code verification (run 122, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `Layer = 'personal' | 'team' | 'teamai'` (`src/workflow/runtimes/layers.ts:28`) is right. The teamai layer's directory was not given. |
| 2 | CORRECT | Without `stderrMode` the line goes to stdout. In stderr mode without `TEAMAI_PROGRESS_STREAMS='1'`, it goes to stderr with no prefix (`packages/shared/src/log.ts:55-63`). The answer gave the stderr case without prefix. |
| 3 | PARTIAL | The self-mode local path `<repo>/.teamai` is named. The `repo.localPath` comment and `businessRepoRoot` link were declined. |
| 4 | PARTIAL | Import sites were named. The operation string for `remove` was declined. |
| 5 | PARTIAL | `acquireImportLock` is reached through a dynamic import at `src/utils/teamwiki-root.ts:57`. The call before it and the holder path were declined. |
| 6 | PARTIAL | `assertNotReadOnly` refuses the `http` kind (`src/read-only.ts:11`). The refusal message texts were declined. |
| 7 | PARTIAL | Unsettled, as the answer said. |
| 8 | CORRECT | `getUserConfigPath()` is `getTeamaiHomeDir()` joined with `config.yaml` (`src/types.ts:1988-1990`), so `~/.teamai/config.yaml`. |
| 9 | CORRECT | The lock is `<memberHome>/.teamai/locks/import-<first 16 hex of sha256(path.resolve(holder))>.lock` (`src/utils/import-lock.ts:47-53`). The answer missed the `path.resolve` step. |
| 10 | PARTIAL | The `origin/main` then `origin/master` order is documented (`src/utils/git.ts:881-882`). The final `main` fallback and the cache were not verified. |
| 11 | PARTIAL | `LOCK_TTL_MS` is 2 hours (`src/utils/import-lock.ts:13`), so a 30-minute lock is live. The cross-host rule was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q2, Q8, Q9), PARTIAL 8/12 (Q1, Q3, Q4, Q5, Q6, Q7, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
