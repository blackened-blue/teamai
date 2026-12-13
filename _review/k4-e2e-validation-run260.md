# K4 end-to-end validation, run 260

Purpose: a fresh confirmation round after run 259.

Method: the candidate files were chosen by a fixed seed (`random.seed(260)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run260.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 756) | `readGateChecks` returns one doctor check per gate. The check passes when the verdict is met, warns when it is unanswered, and fails when it is blocked. | `readGateChecks` (`src/doctor-delivery.ts:256-268`), which reads each gate's verdict. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 57–60) | `rebuildWikiIndex` reads the per-project evidence under `teamwikiRoot/evidence/code/` and writes `router.md` and `index.md`. | `rebuildWikiIndex` (`src/rebuild-wiki-index.ts:34-253`). | CORRECT |
| 3 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 248) | `recallStatus` reports `enabled` or `disabled`, and shows the env override, the team config setting and the user override. It makes no change. | `recallStatus` (`src/recall-toggle.ts:203-224`). | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 398–399) | `existingSharedInstructionDirs` reads each shared-instruction directory and reports which exist. A missing directory is not an error, and the preferred directory sorts first. | `existingSharedInstructionDirs` (`src/shared-instruction-source.ts:38-42`, `:63`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 746) | `entryFilePath` is called from `env-commands.ts` and from `namespaced-entries.ts` itself. The KB names no other caller. | Callers in other modules: `src/env-commands.ts:837`, `src/remove.ts:435`, `src/resources/mcp.ts:432`, `src/resources/hooks.ts:142`. The KB names `env-commands.ts` and does not name `remove.ts` or `resources/mcp.ts`. The KB's line for `env-commands.ts` is out of date (841 in the KB; 837 in source). | PARTIAL (the KB names some callers; `remove.ts` and `resources/mcp.ts` are missing) |
| 6 | 2 (call relationships) | Searched the KB for `shadowedSharedInstructionFiles`; no passage. The KB names callers of `existingSharedInstructionDirs` only (34_Module_Detail_Root_C.md, line 399). | The KB does not describe `shadowedSharedInstructionFiles` or its callers. | Caller: `src/doctor-delivery.ts:2935`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 328) | No. `parseIntOption` accepts only digits, with optional surrounding whitespace, so `2.5` is refused. | `parseIntOption` (`src/cli-int.ts:7-16`) rejects anything that is not a safe integer. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 399) | `agentsmd` is the preferred shared-instruction directory and wins a name conflict. The KB does not name the constant. | `SHARED_INSTRUCTION_PREFERRED_DIR` (`src/shared-instruction-source.ts:26`) is `'agentsmd'`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 746) | Premise corrected from the KB: `entryFileAbsolutePath` writes nothing. It joins the entry file path onto the repo path and returns the result. | `entryFileAbsolutePath` (`src/namespaced-entries.ts:97-99`) returns `path.join(repoPath, ...)`. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 246) | `recallEnable` sets `recallEnabled` to true, resets the full-sync marker, and deploys the rules, agents, skills and instruction blocks. The KB mentions the team-replaces-agent message (`20_CLI_Behaviour_Knowledge_and_Dashboard.md`, line 250), but does not say what enable does with an existing agent file. | `recallEnable` (`src/recall-toggle.ts:185-201`) calls `deployRecallArtifacts` (`:120-134`), which deploys the agent with a record of delivered hashes and logs the team-replaces message. | PARTIAL (the enable steps and the team-replaces message are covered; what enable does with an existing file is not) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai doctor` timing with 40 tools; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 23_Module_Index_Root_C.md (line 62) | Declined: the repository shows which shared-instruction files exist, not whether an AI tool read them. | Nothing to verify in the repository: an AI tool's reading of a file is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 7, 8, 9)
- PARTIAL: 2 (rows 5, 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `entryFilePath` (row 5).** The KB names `env-commands.ts` and `namespaced-entries.ts`, and its `env-commands.ts` line is stale. `src/remove.ts:435` and `src/resources/mcp.ts:432` are missing.
- **`shadowedSharedInstructionFiles` (row 6).** The KB does not describe it or its caller (`src/shared-instruction-source.ts:77`, `src/doctor-delivery.ts:2935`).
- **`recallEnable` with a present agent file (row 10).** The KB covers the enable steps, not this branch (`src/recall-toggle.ts:185-201`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 259 (75.0%) came immediately before it, so runs 259 and 260 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 261 and 262 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 259 (see the quality report), which this run did not change.
