# K4 end-to-end validation, run 95

Answers come from the knowledge base only (baseline `56fabd9e`). No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (self-improvement.ts); 38_Module_Detail_Providers_Dashboard_Maintenance.md (src/dashboard/self-improvement.ts); 14_Uncovered_Modules_Design.md (section 4) | The choice is made by `SelfImprovement.pick` in src/self-improvement.ts:80; the KB gives no per-failure refusal reason strings, and the only check it names is whether each failure's start commit is present in the checkout | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md (log.ts); 01_Shared_Utilities_Design.md (Configuration) | `writeInfoLine` in packages/shared/src/log.ts:55-63 decides the stream; outside stderr-only mode a line goes to stdout, in stderr-only mode it goes to stderr, and env `TEAMAI_PROGRESS_STREAMS=1` (log.ts:40) adds the stdout-meant mark | not checked | pending |
| 3 | 1 (component responsibility) | 02_Default_Resources_Design.md (Architecture inventory; Known inconsistency 6); 07_Resource_Sync_Design.md (per-type loop) | The default prompt is `agents/teamai-recall.md`, delivered by src/builtin-agents.ts (`deployBuiltinAgents` :226, `shippedAgentRender` :160); a team `agents/` file of the same name replaces it where it can reach a tool's agents directory (`builtinAgentsReplacedByTeam` :62, caller src/resources/agents.ts:433) | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (section 4); 12_Dashboard_Design.md (API-18); 38_Module_Detail_Providers_Dashboard_Maintenance.md (src/dashboard/self-improvement.ts); 34_Module_Detail_Root_C.md (self-improvement.ts) | Digest path: src/index.ts:1423-1446, then src/digest-failures.ts (`print` :50, plan call :61), then `SelfImprovement.plan` (src/self-improvement.ts:217), then `pick` (:80). Dashboard path: src/dashboard.ts route `/api/self-improvement` (:749, handler :424), then src/dashboard/self-improvement.ts `selfImprovementView` (:390), then `pick` via the SelfImprovement object (call at :446); both end at the same `pick` | not checked | pending |
| 5 | 2 (call relationships) | 39_Module_Detail_Session_Flow_Pkg.md (archive.ts: Callers, Restore, State); 36_Module_Detail_Workflow_Runtime.md (runPromptStep, line 332); 08_Workflow_Engine_Design.md (Flow A) | The handle is opened by `openSessionArchive` (src/session-flow/archive.ts:59) at src/workflow/drivers/local/local-driver.ts:1028 and passed as `archive` into `runPromptStep` (prompt.ts:282); the KB verifies this hand-off only for the fleet member (member.ts:1001), not for the local driver; restore reaches `AgentSession.copy` at prompt.ts:187; release is `close()` (archive.ts:116-120), and the KB does not name the caller that invokes it for the local driver | not checked | pending |
| 6 | 3 (allowed or refused) | 35_Module_Detail_Workflow_Core.md (parse.ts section, lines 691-718); 02_Default_Resources_Design.md (Architecture; Flow 1; layer table) | The team copy is kept, because a team file replaces the default of the same name as a whole; `invoke: allow` is a valid value (parse.ts accepts allow, ask and deny), so it is not refused and carries no diagnostic; `bad_invoke` (parse.ts:313) applies only to other values; the KB records no pull-time refusal for this file | not checked | pending |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (section 4, workspace child notes); 14_Uncovered_Modules_Design.md (section 2); teamai-cli-Deployment-Architecture.md (Team repo checkout row) | Declined: the KB does not say whether a workspace counts a self-mode folder as one of its children, or where the workspace read records it; it names `readWorkspaceChildren` (src/workspace-children.ts:83) but the body was not traced | not checked | pending |
| 8 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md (log.ts: `log.persist`; debug-log.ts; home.ts) | `log.persist` (log.ts:83-85) writes a WARN line to `<getUserHome()>/.teamai/debug.log` (debug-log.ts:26-28) without printing; `getUserHome` returns the install home once `useInstallHome` sets it (home.ts:42-54), but the path is resolved on first use and cached in `_logFilePath` (debug-log.ts:36-42), so the first write decides the directory | not checked | pending |
| 9 | 4 (where data is stored) | 39_Module_Detail_Session_Flow_Pkg.md (archive.ts: Where the archive lives, Push, State, Failures) | The clone is made under the OS temp dir (`os.tmpdir()`, archive.ts:131-141, `--shared --no-checkout`); it is removed by `close()` (archive.ts:116-120) or by the `finally` in `alreadyArchived` (:286-288); when the fetch fails, `fetchLatest` returns `failed` without throwing (:147) and the archive reports a stale warning (:78, :112); the KB does not say whether a clone is left behind on that path | not checked | pending |
| 10 | 5 (error or failure case) | 34_Module_Detail_Root_C.md (self-improvement.ts, Lock); 14_Uncovered_Modules_Design.md (section 4); 07_Resource_Sync_Design.md (Mutual exclusion) | The plan returns `busy` in place of an improvement (self-improvement.ts:170); the lock check is `coveringTasks` (self-improvement.ts:168-175), which takes the sync lock under the scope's data home and releases it in `finally`; the KB does not show how `plan` wraps `busy` into its return envelope | not checked | pending |
| 11 | 5 (error or failure case) | 39_Module_Detail_Session_Flow_Pkg.md (archive.ts: Push, Write, Failures) | `archiveSessions` (src/session-flow/archive.ts:158-216) fails the push with the joined unreadable messages (:202) when a chain has no readable session and no archived copy; the KB does not say whether the loop goes on to the second chain, so whether anything is written for it is not settled | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md (Cognitive boundary, "Explicitly not covered": third-party libraries) | Declined: the chalk library is outside the knowledge base, which records only how teamai calls third-party libraries, so the environment variables and their order are not answered here | not checked | pending |

## KB gaps

- Q1: the body of `pick` (src/self-improvement.ts:80) is not in the KB, so the per-failure refusal reasons are missing.
- Q3: the pull-side call that invokes `deployBuiltinAgents` is not named; what happens to an already-deployed default copy when a team file replaces it is not stated.
- Q4: the dashboard's `pick` call (:446) is located by line number only; the KB does not name the function on that line directly.
- Q5: the local driver's hand-off of the archive handle to `runPromptStep` is not traced; the caller of `close()` is not named.
- Q6: no KB entry covers what pull does with a team workflow file that fails to parse.
- Q7: workspace child logic (`readWorkspaceChildren` at src/workspace-children.ts:83 and its helpers) is not traced, and self-mode child handling is absent.
- Q9: whether a partial temporary clone is left behind after a failed fetch is not stated.
- Q10: the return envelope `plan` gives when the lock is busy is not shown.
- Q11: whether `archiveSessions` continues past a failed chain is not stated.
- Q12: third-party library behaviour (chalk) is outside the KB by design.
- All answers rely on the KB baseline `56fabd9e`; none was checked against the code (verification column is "not checked").

## Code verification (run 95, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `pick` at `src/self-improvement.ts:80` is right; the refusal reasons were added to the knowledge base (`Unusable`, `refused`). |
| 2 | CORRECT | `writeInfoLine` (`packages/shared/src/log.ts:55-63`) and `TEAMAI_PROGRESS_STREAMS` (`:40`). |
| 3 | CORRECT | `deployBuiltinAgents` (`src/builtin-agents.ts:226`), `builtinAgentsReplacedByTeam` (`:62`). |
| 4 | PARTIAL | Both paths reach `pick`; the dashboard call is by line only. |
| 5 | PARTIAL | `openSessionArchive` (`src/session-flow/archive.ts:59`) at `src/workflow/drivers/local/local-driver.ts:1028` is right; the release caller was not named. |
| 6 | CORRECT | `bad_invoke` (`src/workflow/parse.ts:313`) rejects values other than allow/ask/deny; `allow` is accepted, so no refusal. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | `log.persist` writes WARN to `debug.log` (`packages/shared/src/log.ts:83-84`); the directory rule is in the knowledge base now. |
| 9 | PARTIAL | `close()` (`src/session-flow/archive.ts:116-120`) removes the clone; the temporary clone creation is at `:131-141`. Fetch-failure cleanup not confirmed. |
| 10 | PARTIAL | `coveringTasks` lock check (`src/self-improvement.ts:167-170`) returns `busy`; the envelope is at `:233-234`. |
| 11 | PARTIAL | `archiveSessions` (`src/session-flow/archive.ts:158`) is right; whether the loop continues to the second chain was not confirmed. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q2, Q3, Q6), PARTIAL 7/12 (Q1, Q4, Q5, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q7), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
KB fix made after this run: docs 34, 39 and 41 (refusal reasons, busy envelope, debug log directory, archive handle and clone location).
