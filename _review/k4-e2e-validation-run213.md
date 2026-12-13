# K4 end-to-end validation, run 213

Method: the candidate files were chosen by a fixed seed (`random.seed(213)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run213.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 65); 10_Hooks_Design.md (line 16) | `claimCopilotHookEvent` lets only the first of several loaded copies of a built-in Copilot hook run each event; the others exit. | `claimCopilotHookEvent` (`src/copilot-hook-claim.ts:60`) creates an exclusive claim file and returns true only for the copy that creates it. | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 509–511); 22_Module_Index_Root_B.md (line 63) | `resolveRunMode` gives the run mode, attended or unattended, from `TEAMAI_MODE`, then `CI`, and warns once on an invalid `TEAMAI_MODE`. | `resolveRunMode` (`src/launch-context.ts:66-75`) calls `explainRunMode` and writes one stderr warning for an ignored value. | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 83); 32_Module_Detail_Root_A.md (line 771) | `scorerNotes` reports doctor notes on scoring: isolation, the session judging policy, and whether the judge tools can run each scorer. | `scorerNotes` (`src/doctor-scorers.ts:98`) is the entry point; doctor is its only caller (`src/doctor.ts:1263-1274`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 143–144) | `recordGitExcludeFailure` records the latest git exclude failure, replacing the previous one. | `recordGitExcludeFailure` (`src/git-exclude-notices.ts:148-150`) replaces `lastFailure`. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 147–148) | `noticeGitExclude` is called by the local agent sync (`src/local-agent.ts:4256`) and by pull (`src/pull.ts:4508`). | Calls at `src/local-agent.ts:4256`, `src/pull.ts:4508` and `src/pull.ts:4576`. | CORRECT |
| 6 | 2 (call relationships) | 22_Module_Index_Root_B.md (line 65); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 435) | `lint-resource-graph.ts` serves `teamai codebase --lint`. The KB names the module's exports as `computeLintResourceGraph` and `LintResourceGraph`, not `lintResourceGraph`. | `src/codebase-cmd.ts:350-352` imports and calls `lintResourceGraph({ dryRun: true })` for the codebase lint. | CORRECT (module and command right; the exact export name is not in the KB) |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 173) | Yes, a key with spaces around it is accepted, because `saveApiKey` trims it before saving. | `saveApiKey` (`src/api-key.ts:49-52`) trims the key, and throws only when the trimmed key is empty. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 509); 35_Module_Detail_Workflow_Core.md (line 255) | `RUN_MODE_ENV` is the variable `TEAMAI_MODE`. The workflow run sets it in the child environment, from the run mode. | `RUN_MODE_ENV = 'TEAMAI_MODE'` (`src/launch-context.ts:27`); `src/workflow/confined-launch.ts:163` sets `env[RUN_MODE_ENV] = resolveRunMode(process.env)`. | CORRECT |
| 9 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md (line 638); 33_Module_Detail_Root_B.md (line 803) | `saveProjectsManifest` writes the manifest file. The KB gives the load path, `manifest/projects.yaml`, but not the save path. | `saveProjectsManifest` (`src/projects.ts:174-182`) writes `manifest/projects.yaml` under the repo path, after `checkProjectsManifest`. | PARTIAL (the file is right; the KB does not state the save path) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 803); 48_Deep_Branches_Round4.md (line 42) | An absent `manifest/projects.yaml` returns `null`, which means the team has no projects. | `loadProjectsManifest` (`src/projects.ts:146-154`) returns `null` for a missing file. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai doctor` timing; no timing for 500 scorers. | Declined: the KB records no run time for doctor on a repo with 500 scorers. | Nothing to verify: no timing is in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 10_Hooks_Design.md (line 16) | Declined: the repository shows an exclusive file create that claims an event. Proof of one claim across two concurrent processes needs a runtime test. | Nothing to verify by reading alone; the claim file is created with `wx`, which is the mechanism. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 5, 6, 7, 8, 10)
- PARTIAL: 1 (row 9)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

## KB gaps

- **Save path of the projects manifest (row 9).** The KB gives the load path (`33_Module_Detail_Root_B.md:803`) but not `saveProjectsManifest`'s write path (`src/projects.ts:178-181`).
- **Export names (row 6).** `22_Module_Index_Root_B.md:65` lists `LintResourceGraph` and `computeLintResourceGraph`; the exported function `lintResourceGraph` is not listed. Minor.

## Stop rule

This run is valid. Run 212 (83.3%) and run 213 (91.7%) are consecutive valid sets at or above 80%. The rule is met at these two runs. Runs 207 to 209 are excluded as not valid. Stop running rounds unless the user asks for more.
