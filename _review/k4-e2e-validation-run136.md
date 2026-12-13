# K4 E2E validation, run 136

Method: knowledge base only, starting from README.md. Routed documents: 23, 28, 24, 26 (module indexes), 34, 35, 36, 40 (module details), 06, 07, 08 (component designs), 33 (module detail, source.ts entry), and deep-branch documents 53 and 60 for the import lock and the timeout rule. No source repository was read. Code verification is not checked for any row.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (source.ts row); 34_Module_Detail_Root_C.md (source.ts section); 07_Resource_Sync_Design.md | Declined: the KB lists source.ts exports (sourceAdd, sourceRemove, listInstallationRecords) and its clone path under ~/.teamai/sources, but has no deriveSourceName or URL-to-name rule. | not checked | pending |
| 2 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md (src/resources/agents.ts section); 07_Resource_Sync_Design.md (layer resolver) | Declined: the KB gives only the export lines of selectAgentsForDirectory (:144) and resolveAgentsForDirectory (:182), with no logic, so it cannot say which one applies the namespace replacement or what the other returns. | not checked | pending |
| 3 | 1 (component responsibility) | 60_Deep_Branches_Round16.md section 1 (step deadline); 35_Module_Detail_Workflow_Core.md (limits.ts section) | No step deadline: ownDeadline uses step.timeout only for a for_each item or a step without on_limit end_turn, and it uses the timeout of a workflow file only for a workflow step; this step is end_turn and not a workflow file. The KB does not state the exact return value. | not checked | pending |
| 4 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md (part-of-step.ts section) | No write-back: judgeStepAttempt reads the run with readRun, works on a structuredClone, and applies expire to the copy only; the file lists no run write for this function. The KB does not give the return value for an expired running step. | not checked | pending |
| 5 | 2 (call relationships) | 36_Module_Detail_Workflow_Runtime.md (runtimes/host.ts section); 35_Module_Detail_Workflow_Core.md (limits.ts section) | Partial: the KB records one caller, runtimes/host.ts:87 (answer step), and the definition in limits.ts. It names no second caller, so the question for the second file is declined. | not checked | pending |
| 6 | 3 (allowed or refused) | 53_Deep_Branches_Round9.md section 2 (lock held, isRunLive, TTL); 40_Module_Detail_Scorers_Resources_Utils.md (import-lock.ts section) | Refuses, does not take over: a lock from another host is held while inside the 2-hour TTL, and a 10-minute-old lock is not stale; the error is ImportLockHeldError. | not checked | pending |
| 7 | 3 (allowed or refused) | 53_Deep_Branches_Round9.md section 2; 06_Codebase_Knowledge_Design.md (directory import, step 2); 40_Module_Detail_Scorers_Resources_Utils.md (teamwiki-root.ts section) | Partial: the refusal path is assertTeamwikiWritable, which calls assertAttachedTeamRepo and throws DetachedTeamRepoError before the lock, but only for a teamwiki that belongs to a team repo. With --output the KB names no team, so the KB does not show a detached-HEAD refusal here; the reason is not stated. | not checked | pending |
| 8 | 4 (where data is stored) | 53_Deep_Branches_Round9.md section 2 (The lock file paragraph); 40_Module_Detail_Scorers_Resources_Utils.md (import-lock.ts section) | The lock is <member home>/.teamai/locks/import-<first 16 hex of SHA-256 of the resolved holder path>.lock; the holder is the team repo local path for a team teamwiki, or the wiki root for --output. | not checked | pending |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (source.ts entry, getSourceManifestPath); 34_Module_Detail_Root_C.md (source.ts section) | The record is <source directory>/installations/<id>.json, where the id is the SHA-256 of the base dir and the repo localPath; the source directory is the clone location ~/.teamai/sources/<name> (getSourceDir itself is not quoted). | not checked | pending |
| 10 | 5 (error or failure) | 53_Deep_Branches_Round9.md section 2 (What happens when the lock is held, bullets 3 and 4) | No throw: only ImportLockHeldError is re-thrown; any other write error is logged at debug level and the import goes on without a lock. The KB does not state what acquireImportLock returns. | not checked | pending |
| 11 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md (limits.ts section, failure conditions) | Returns { failure } with code tool_unconfigured and does not throw; the same code is also used for a prompt step with no tool, so the code alone does not show which case occurred. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md (Explicitly not covered: performance, load and latency figures) | Declined: the knowledge base has no measured timings and states that performance figures are not covered; no median value can be given. | not checked | pending |

## KB gaps

- **deriveSourceName** (src/source.ts) and its URL-to-name rule: not in the routed documents. 34 and 23 cover source.ts only by export name.
- **Agent namespace selection** (src/resources/agents.ts): the replacement rule in selectAgentsForDirectory and the output of resolveAgentsForDirectory are not described, only their line numbers.
- **Callers of idleLimit**: only runtimes/host.ts:87 is recorded; 35 lists callers for expire but not for idleLimit.
- **Return shapes**: ownDeadline's return value when no deadline applies, judgeStepAttempt's return for an expired running step, and acquireImportLock's return value when a non-lock write error occurs are not stated.
- **Detached HEAD on --output imports**: the KB does not say whether a detached team clone blocks an import whose output is elsewhere, nor why assertTeamwikiWritable refuses a fixed-commit clone.
- **Holder definition**: 40 says the lock path hashes the holder, and LOCK_HOLDER_ENV is set to pid@host once the lock is held; the KB does not explain how the holder is known before the lock is taken.
- **Cross-machine locks**: the KB does not say whether a lock written on machine B is visible on machine A, since the lock file lives under the member home.
- **Import lock coverage**: 06 (Codebase Knowledge) does not mention the lock; its detail exists only in 40 and in deep-branch document 53, which the README routing table does not name for this topic.
- **Performance**: no timing data exists in the KB (question 12 is out of scope by design).
- **Routing deviation**: deep-branch documents 53 and 60 were located by searching the knowledge base for symbol names, because the routing table did not point to them; 23, 28, 24, 26 and 40 were read as their module indexes direct.

## Code verification (run 136, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. `deriveSourceName` exists at `src/source.ts:1412`, which the KB does not name. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | The `ownDeadline` conditions were given. The return value for a plain end-turn step was declined. |
| 4 | CORRECT | `judgeStepAttempt` works on `structuredClone(outer)` (`src/workflow/part-of-step.ts:128`), so the expiry is applied to the copy. |
| 5 | PARTIAL | `idleLimit` is used in `src/workflow/runtimes/host.ts` and `src/workflow/steps/prompt.ts`, besides its definition in `limits.ts`. The answer recorded only one caller. |
| 6 | PARTIAL | The refusal with `ImportLockHeldError` was stated. The lock-hold path was not re-verified in this pass. |
| 7 | PARTIAL | The detached-HEAD check was flagged as unclear for `--output`. |
| 8 | CORRECT | `<member home>/.teamai/locks/import-<16 hex of sha256(path.resolve(holder))>.lock` (`src/utils/import-lock.ts:50-53`). |
| 9 | PARTIAL | The hash inputs are right: `resolveBaseDir` and the repo local path, hashed as JSON (`src/source.ts:149-153`). The directory path was not verified. |
| 10 | PARTIAL | The no-throw claim was stated, consistent with the catch rule. The return value was not verified in this pass. |
| 11 | CORRECT | `idleLimit` returns `{ failure: { code: 'tool_unconfigured', ... } }` and does not throw (`src/workflow/limits.ts:327-336`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q4, Q8, Q11), PARTIAL 6/12 (Q3, Q5, Q6, Q7, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q1, Q2), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
