# K4 end-to-end validation, run 267

Purpose: a fresh confirmation round after run 266.

Method: the candidate files were chosen by a fixed seed (`random.seed(267)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run267.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (lines 176–180) | `DigestFailures` collects the failing score labels of the last 30 days, each with its subject and the commit its work started at, plus each scorer's cohorts. | `DigestFailures` (`src/digest-failures.ts`, `read` at `:29-43`, `print` at `:50`). | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 173–174) | `resolveApiKey` reads `TEAMAI_API_TOKEN`, then `TEAMAI_API_KEY`, and falls back to the key file. | `resolveApiKey` (`src/api-key.ts:30-40`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 640) | `findMcpGitExcludes` groups the exclude files of the repositories the given directories are in, with each pattern and the files it protects. | `findMcpGitExcludes` (`src/mcp-git-exclude.ts:182`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 53); 32_Module_Detail_Root_A.md (line 431) | `annotateCodebaseSourceFreshness` checks, read-only, whether each codebase page's sources are current, stale, missing or unknown against a local git checkout. | `annotateCodebaseSourceFreshness` (`src/codebase-freshness.ts:342`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `ensureExcludedFromGit`; the KB names the function's behaviour (33_Module_Detail_Root_B.md, line 638), not its callers. The KB names `protectProjectMcpConfigs` as a caller of `excludeFromGit`, a different function (15_Additional_Modules_Design.md, line 188). | The KB does not name a caller of `ensureExcludedFromGit`. | Callers in other modules: `src/mcp-reconcile.ts:3642`, `src/doctor-delivery.ts:1866`, `src/local-agent.ts:6132`, `src/mcp-cmd.ts:121`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (lines 110, 137) | `getAgentVersion` is called from `observeLaunch` and from `read-gates.ts` (line 144); the KB names `agent-observation.ts:153` as the call. | Callers in other modules: `src/read-gates.ts:144`, `src/doctor-delivery.ts:3035`, `src/builtin-hooks.ts:578`, `src/local-agent.ts:3386`, `src/agent-observation.ts:153`, `src/session-flow/captures.ts:271`. | PARTIAL (the KB names two of six callers) |
| 7 | 3 (allowed or refused) | 50_Deep_Branches_Round6.md (line 153) | No. `isPlaceableType` is a check against the placeable list, which is the fifteen types `skills` through `scorers` and `benchmarks`. | `isPlaceableType` (`src/push-namespaces.ts:59-61`) returns true only for a member of `PLACEABLE_TYPES` (`:41-56`). | CORRECT |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 172); 17_CLI_Behaviour_Sync_and_Setup.md (line 127) | `getApiKeyPath` returns `<user home>/.teamai/apikey`, mode 0600 when written. | `getApiKeyPath` (`src/api-key.ts:22-24`). | CORRECT |
| 9 | 4 (where data is stored) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 189, 193) | `modelsAdd` stores the new local profile in `~/.teamai/models/models.yaml`, and its secret in the model inputs file. The KB names `saveLocalProfiles` and `saveModelInputs` but not `modelsAdd` as the caller. | `modelsAdd` (`src/models-cmd.ts:458-492`) calls `saveModelInputs` (`:488`) and `saveLocalProfiles` (`:490`). | CORRECT (the KB describes the write without naming `modelsAdd`) |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (line 174) | The KB says `resolveApiKey` reads the key file with `readRegularFileSync`, but does not say what it returns when the file is absent. | `resolveApiKey` (`src/api-key.ts:39-40`): the `catch` falls through and returns null. | PARTIAL (the file read is covered; the absent-file result is not) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai models list` timing with 50 models; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 22_Module_Index_Root_B.md (line 46) | Declined: the repository shows the import workflow that drafts and publishes learnings, not whether a reviewer accepted one. | Nothing to verify in the repository: a reviewer's decision is a fact about the review, not the code. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 7, 8, 9)
- PARTIAL: 2 (rows 6, 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `ensureExcludedFromGit` (row 5).** The KB names the behaviour, not the callers (`src/mcp-reconcile.ts:3642`, `src/doctor-delivery.ts:1866`, `src/local-agent.ts:6132`, `src/mcp-cmd.ts:121`).
- **Other callers of `getAgentVersion` (row 6).** The KB names two of six (`src/read-gates.ts:144`, `src/agent-observation.ts:153`).
- **`resolveApiKey` with no key file (row 10).** The KB does not say the result is null (`src/api-key.ts:39-40`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 266 (75.0%) came immediately before it, so runs 266 and 267 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 268 and 269 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 266 (see the quality report), which this run did not change.
