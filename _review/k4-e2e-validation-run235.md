# K4 end-to-end validation, run 235

Purpose: a fresh confirmation round after run 234.

Method: the candidate files were chosen by a fixed seed (`random.seed(235)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run235.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 47) | `ImportFromRepo` imports repositories and directories into the teamwiki, through the default workflow `teamai-import-from-repo`. | `ImportFromRepo` (`src/import-from-repo.ts`, class doc at its head); started by `src/import-from-repo.ts:144`. | CORRECT |
| 2 | 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg.md (line 168) | `deliveredTeamSkills` supplies the team skills of a session, when the pull record has a `delivered` entry. The KB does not say what it returns. | `deliveredTeamSkills` (`src/skill-use.ts:357-360`) returns `teamSkills` and `teamSkillInfo`, built from the team skill sources and the member's tool roots. | PARTIAL (the source of team skills is in the KB; the return shape is not) |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 604) | `teamToolInstances` lists the tool instances the team declares in its `tools/` folder. | `teamToolInstances` reads `src/tool-instances.ts:311-312`. | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 225–228) | `runBridgedTeamHooks` runs team hooks for a tool whose host cannot load a Claude hook file, and throws when the tool has no bridge. | `runBridgedTeamHooks` (`src/bridged-team-hooks.ts:376-379`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (lines 341–343) | `isCliOwnedSkillName` is called from `push.ts`. The KB names only that caller. | Callers: `src/push.ts:2390`, `src/uninstall.ts:1222`, `:2177`, `:3186`, `src/agent-skills.ts:112`, `src/resources/skills.ts:1168`, `:1611`. | PARTIAL (one of several callers is named) |
| 6 | 2 (call relationships) | 15_Additional_Modules_Design.md (line 96); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 204) | `queryCodeKnowledge` is called from `recall.ts`. | Call: `src/recall.ts:1343`. | CORRECT |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 198–206) | No: `teamai env remove` refuses a key that is not set, with `Env variable "<key>" not found` and exit 1. | `envRemove` (`src/env-commands.ts:619-660`) fails when the key is not found in the env file, after checking the secret store. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 605) | `personalToolsDir` is `~/.teamai/tools/`. Teamai reads it and never writes it. | `personalToolsDir` (`src/tool-instances.ts:340-344`). | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 229) | `bridgedTeamHookFile(tool)` is `<teamai home>/team-hooks/<tool>.json`. | `bridgedTeamHookFile` (`src/bridged-team-hooks.ts:101-103`). | CORRECT |
| 10 | 5 (error or failure) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 38); 33_Module_Detail_Root_B.md (line 381) | `ImportInputError` marks a rejected input, and the verb exits 65. For example, `draft` throws it when the run directory is not set. | `ImportInputError` (`src/import-from-repo.ts:86`); exit code `INPUT_REJECTED_EXIT` (`src/workflow/protocol.ts:1099`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai env list` timing with 500 variables; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (line 229) | Declined: the repository shows the bridge's file path and its reply, not whether a hook ran in the member's AI tool. | Nothing to verify in the repository: a hook's run in a tool is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 3, 4, 6, 7, 8, 9, 10)
- PARTIAL: 2 (rows 2, 5)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Return shape of `deliveredTeamSkills` (row 2).** The KB names its role only (`src/skill-use.ts:357-360`).
- **Callers of `isCliOwnedSkillName` (row 5).** The KB names only `push.ts:2390`. The other six are `src/uninstall.ts:1222`, `:2177`, `:3186`, `src/agent-skills.ts:112`, `src/resources/skills.ts:1168`, `:1611`.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Runs 232, 233 and 234 were also at or above 80%, so runs 232 to 235 are four consecutive valid sets at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 234 (see the quality report), which this run did not change.
