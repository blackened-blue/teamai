# K4 E2E validation, run 140

Method: knowledge base only. Start at README.md, follow the routing rules, read only the routed documents. No source repository was read. Questions: `_review/k4-questions-run140.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, shared/redact.ts (redactJson); 01_Shared_Utilities_Design.md, module map (redact) | redactJson masks literal env secret values in strings, object keys and values, recursing through arrays and objects; it runs with patterns off, so the built-in secret-shape regexes do not run. | not checked | pending |
| 2 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/path-safety.ts; 01_Shared_Utilities_Design.md, path-safety row | assertSafePath resolves symlinks before its root check; assertWithinRoot compares paths lexically and does not follow symlinks. The KB does not say whether the roots are resolved on both sides. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, shared/fs-failure.ts (cannotReadBecause, isPermissionDenied) | For EACCES, cannotReadBecause returns "it has no permission to read it"; the branch is decided by isPermissionDenied, which matches EACCES or EPERM. | not checked | pending |
| 4 | 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/teamwiki-root.ts; 06_Codebase_Knowledge_Design.md, Core Flows step 2 and Mutual exclusion | Declined for the git.ts part: the KB names no check inside lockTeamwiki and no git.ts function or detached-HEAD throw. It documents lockTeamwiki as taking the import lock (acquireImportLock, teamwiki-root.ts:57-59), and assertTeamwikiWritable (teamwiki-root.ts:42-46) as the refusal of a clone at a fixed commit, called from import.ts:270. | not checked | pending |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md, workflow-commands.ts; 35_Module_Detail_Workflow_Core.md, writeEnvelope note; 19_CLI_Behaviour_Workflows_and_Scoring.md, envelope row | Declined: the KB says writeEnvelope (workflow-commands.ts:58-72) prints the JSON envelope to stdout but names no masking function on that path. The only secret map it documents is resolveWorkflowEnv (env-resolution.ts:405-407), tied to publish, not to stdout. | not checked | pending |
| 6 | 3 (allowed or refused) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/path-safety.ts (assertSafeResourceName) | The KB lists four refusals after one decode (null byte, invalid percent-encoding, path separator, absolute path). None of the three names hits a listed refusal: `...` not refused, `skill%20one` not refused, `%2e%2e` (decodes to `..`) not refused. The KB does not confirm the list is complete, so these verdicts are unconfirmed. | not checked | pending |
| 7 | 3 (allowed or refused) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/import-lock.ts | Declined: the KB gives only the 2-hour stale TTL on startedAt and that a lock with a live run is kept. It does not cover cross-machine locks, run-directory checks, or what isImportInProgress reports in either case. | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/import-lock.ts; 01_Shared_Utilities_Design.md (memberHome) | The lock is `<member home>/.teamai/locks/import-<first 16 hex of sha256(holder)>.lock`. The KB does not define "holder" as the hashed input; it says only that LOCK_HOLDER_ENV is set to `<pid>@<host>` after the lock is held. | not checked | pending |
| 9 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/warn-once.ts | The shown-warning record is a module-level in-memory set (`shown`) for one run; the KB shows no disk persistence, so a later invocation does not see it. resetWarnOnce (warn-once.ts:41) clears it; its callers are not listed in the KB. | not checked | pending |
| 10 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/import-lock.ts | Declined: the KB does not cover EACCES while creating the locks folder. Its only documented failure is ImportLockHeldError when the lock cannot be taken (import-lock.ts:209). | not checked | pending |
| 11 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/import-lock.ts | Declined: the KB does not cover lock files whose content is not valid JSON, and does not say whether mtime or deletion matters. It documents stale detection only by startedAt and the 2-hour TTL. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (performance, load and latency figures) | Declined: the KB states that performance and latency figures are not covered and that benchmarks are described, not measured. No timing for redact is recorded. | not checked | pending |

## KB gaps

- **lockTeamwiki pre-lock check (Q4):** the check that runs before acquireImportLock, and the git.ts function that throws for a detached HEAD, are not documented.
- **Envelope masking (Q5):** the function that masks secrets in the stdout envelope path (writeEnvelope, workflow-commands.ts:58-72) is not documented.
- **assertSafeResourceName check set (Q6):** the KB does not say whether its four listed refusals are the full set, or whether `..` is refused by a separate check.
- **isImportInProgress behaviour (Q7, Q11):** no documentation of how it treats a lock from another machine, a lock whose run directory still exists, or a lock with invalid JSON.
- **Lock file naming input (Q8):** "holder" is not defined in the KB as the value hashed into the lock file name.
- **acquireImportLock error handling (Q10):** no documentation of EACCES handling when creating the locks folder.
- **resetWarnOnce callers (Q9):** the KB names the function but not the code that calls it.
- **redactJson in the shared-utilities table (Q1):** 01_Shared_Utilities_Design.md lists redact, redactWithEnv and collectEnvSecrets, but not redactJson. The answer rests on 41_Module_Detail_Packages_Core.md.
- **Depth of src/utils detail (Q2, Q4, Q7 to Q11):** the utils entries in 40_Module_Detail_Scorers_Resources_Utils.md are one short bullet per file, with no lifecycle or failure-path description for the import lock.
- **Performance figures (Q12):** excluded by the KB's own boundary. This is not a gap to fill, but the question cannot be answered from the KB.

## Code verification (run 140, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `redactJson` calls `redact` with `patterns: false` for strings (`packages/shared/src/redact.ts:199`), so the built-in shape patterns do not run. |
| 2 | PARTIAL | `assertSafePath` resolves both the target and the roots (`src/utils/path-safety.ts:16-17`). The answer said only the target is resolved and did not confirm the roots. |
| 3 | CORRECT | `cannotReadBecause` returns `it has no permission to read it` when `isPermissionDenied` is true, which matches `EACCES` or `EPERM` (`packages/shared/src/fs-failure.ts:22-28`). |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | INCORRECT | `%2e%2e` decodes to `..`, and the dot-only check refuses `.` and `..` (`src/utils/path-safety.ts:135-136`). The answer said it was not refused. `...` and `skill%20one` are accepted, as the answer said. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The lock path is right (`src/utils/import-lock.ts:50-53`). The hashed input is `path.resolve(holder)`, which the answer did not give. |
| 9 | PARTIAL | The in-memory `shown` set is right. The callers of `resetWarnOnce` (`src/pull.ts`, tests) were not named. |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q1, Q3), PARTIAL 3/12 (Q2, Q8, Q9), INCORRECT 1/12 (Q6), NOT_IN_KB 5/12 (Q4, Q5, Q7, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
