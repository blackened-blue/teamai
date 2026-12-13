# K4 end-to-end validation, run 251

Purpose: a fresh confirmation round after run 250.

Method: the candidate files were chosen by a fixed seed (`random.seed(251)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run251.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (section `section-patcher.ts`, Patch bullet) | `patchManagedSection` replaces the body of a managed section, found by its open and close anchors. A missing anchor throws `section not found`. | `patchManagedSection` (`src/section-patcher.ts:297`) matches the anchors and the body. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 506) | `aggregateUsage` folds usage events into skill stats. | `aggregateUsage` (`src/stats.ts:24`). | CORRECT |
| 3 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 32) | `appendRecallLine` appends one line to the per-scope recall log. The KB says the module "appends and reads" the log and names the function, but describes no line format or write path for it. | `appendRecallLine` is in `src/recall-log.ts`. The KB has no passage on its body. | PARTIAL (module and purpose named; function content missing from the KB) |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 900, 905–906) | `envSet` sets an env value. Without `--global` it goes to the team secrets file; with `--global` it goes to the machine secrets file. | `envSet` (`src/env-commands.ts:80`). | CORRECT |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md (line 188); 33_Module_Detail_Root_B.md (line 639) | `excludeFromGit` is called from `src/mcp-reconcile.ts`, in `protectProjectMcpConfigs`. | Callers: `src/mcp-reconcile.ts:3132` and `:3230`, both inside `protectProjectMcpConfigs` (from line 3143). | CORRECT |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 679) | `memberEnvironment` is called by `env-resolution.ts` at line 131. | Call: `src/env-resolution.ts:131`. No other caller. | CORRECT |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 137) | Premise corrected from the KB: there is no read-only marker. `env set` on a reserved team key warns and continues; it does not refuse. The key must still be one the team declares. | `envSet` (`src/env-commands.ts:89-91`) warns on a reserved key and goes on. The source has no read-only marker on env keys. | CORRECT (premise corrected from the KB) |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 80) | `recallLogPath` is `dashboard/recall.jsonl` under the data home. A project config with neither `dataHome` nor `projectRoot` uses the teamai home. | `recallLogPath` (`src/recall-log.ts:170-175`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 123, 158, 638) | `ensureExcludedFromGit` writes the `mcp-exclude` block into the repository's exclude file, `.git/info/exclude` in the usual case. | `ensureExcludedFromGit` (`src/mcp-git-exclude.ts:147`) calls `ensure` for the MCP owner. | CORRECT |
| 10 | 5 (error or failure) | 49_Deep_Branches_Round5.md (line 111) | `recallDisable` sets `recallEnabled` to false, resets the full-sync marker and calls `removeRecallArtifacts`. The KB does not say what happens when the agent file is missing. | `recallDisable` (`src/recall-toggle.ts:146-162`). `removeRecallAgentAndRule` (`:30`) removes a rule only where its directory exists (`rulesDir?.kind === 'dir'`). | PARTIAL (disable steps covered; the missing-file branch is not in the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai stats` timing with ten years of logs; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 15_Additional_Modules_Design.md (line 177) | Declined: the repository shows what teamai writes and reads, not whether an AI tool read the injected section at run time. | Nothing to verify in the repository: a tool's reading of a file is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 4, 5, 6, 7, 8, 9)
- PARTIAL: 2 (rows 3, 10)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **`appendRecallLine` (row 3).** The KB names it in the module index but describes no line format or write path for it (`src/recall-log.ts`).
- **Missing recall agent file on disable (row 10).** The KB describes the steps of `recallDisable` but not the branch when a file is missing (`src/recall-toggle.ts:30`, `:146-162`).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 250 (100.0%) came immediately before it. That makes runs 250 and 251 a consecutive pair, both at or above 80%.

Under the recorded definition (two consecutive valid sets at or above 80%), this pair meets the rule.

The stop rule was already recorded as met at runs 232 to 235. The pair 250 and 251 is a second recording. Both runs share one session with the questions and grading, so neither is an independent check.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 250 (see the quality report), which this run did not change.
