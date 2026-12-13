# K4 end-to-end validation, run 236

Purpose: a fresh confirmation round after run 235.

Method: the candidate files were chosen by a fixed seed (`random.seed(236)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/cli.ts` has no export, so its question was written from the file name only. The questions were written first, in `_review/k4-questions-run236.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 13_CLI_Core_Design.md (lines 14, 37) | `cli.ts` loads the CLI bundle `index.js`, or runs the fleet guardian when its environment variable is set. | `src/cli.ts:1-19`. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 349); 23_Module_Index_Root_C.md (line 57) | `SessionOutcomes` folds each finished session's outcomes into the usage report once, and marks them reported. | `SessionOutcomes` exports `fold`, `markReported` and `summarize` (`src/session-outcomes.ts:426`). | CORRECT |
| 3 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 53); 33_Module_Detail_Root_B.md (line 440) | `detectCrossRepoEdges` detects edges between repositories for the graph aggregator. | `detectCrossRepoEdges` (`src/import-repo.ts:51`), called at `src/graph-aggregate.ts:65`. | CORRECT |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 85); 33_Module_Detail_Root_B.md (line 773) | `injectOpenClawHooks` writes the OpenClaw status hook, and refreshes the A2A control first for `openclaw`. | `injectOpenClawHooks` (`src/openclaw-hooks.ts:175-195`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 506–507) | `showStats` is called by the `stats` command in `index.ts`. | Call: `src/index.ts:1387`. | CORRECT |
| 6 | 2 (call relationships) | Searched the KB for `resolveInheritUserScope`; none. | Not in the KB. | Its calls are all in `src/init.ts` (`:987`, `:1632`, `:2157`, `:2266`). No caller in another file was found. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 434) | No: `previewRepoImport` is a dry run. It logs one line and does not write the evidence folder. | `previewRepoImport` (`src/import-repo.ts:266-300`). | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 772) | `OPENCLAW_A2A_CONTROL_RECORD` is the file `openclaw-a2a-control.json`. The KB does not give its directory. | `OPENCLAW_A2A_CONTROL_RECORD` is `openclaw-a2a-control.json` (`src/openclaw-hooks.ts:64`); its path is `~/.teamai/local-agent/` (`src/openclaw-hooks.ts:230`). | PARTIAL (the file name is in the KB; the directory is not) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 435) | `recordRepoSync` writes the last sync SHA into the cache directory and touches the cache index entry. | `recordRepoSync` (`src/import-repo.ts:371-377`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 437–445) | The KB covers `describeSkillDirectoryBlock`, which gives the reason for a block. It does not describe the full message. | `describeSkippedSkillDirectory` (`src/skill-directory.ts:67-78`) prints `Skipped <skill> (<tool>): <reason>.` and a next step: move the file aside, remove the link, or point the directory inside the repository. | PARTIAL (the reason is in the KB; the message and next step are not) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai stats` timing with 50,000 sessions; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 773) | Declined: the repository shows when the hook is written, not whether it ran in a member's session. | Nothing to verify in the repository: a hook run is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 5, 7, 9)
- PARTIAL: 2 (rows 8, 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `resolveInheritUserScope` (row 6).** Not in the KB. All its calls are in `src/init.ts` (`:987`, `:1632`, `:2157`, `:2266`).
- **Directory of the OpenClaw A2A record (row 8).** The KB gives the file name only (`src/openclaw-hooks.ts:64`). The path is `~/.teamai/local-agent/` (`src/openclaw-hooks.ts:230`).
- **Message of `describeSkippedSkillDirectory` (row 10).** The KB covers only the reason text (`src/skill-directory.ts:67-78`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The stop rule is recorded as met at runs 232 to 235 (same session, not independent). Run 236 is below 80%, so it does not extend that run of four valid sets.

Open from earlier runs, not fixed: the backlog from runs 218 to 235 (see the quality report), which this run did not change.
