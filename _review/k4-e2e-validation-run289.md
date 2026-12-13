# K4 end-to-end validation, run 289

Purpose: a fresh confirmation round after run 288 (58.3%). Runs 288 and 289 are not a pair. Run 289 starts a pair candidate only if run 290 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(289)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run289.md`, from export and file names only. The knowledge base was read after the questions were fixed. Six of the eight chosen files produced questions: `team-scripts.ts` (rows 1, 10, 11), `exclude.ts` (rows 2, 7), `viz.ts` (rows 3, 8, 12), `agent-skills.ts` (rows 4, 6), `clone.ts` (row 5), and `default-folders.ts` (row 9). `src/mcp-git-exclude.ts` and `src/session-to-task.ts` were chosen but contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 77) | `runTeamScript` runs the team's declared scripts (preInit, postInit, prePull, postPull, postDeploy) from inside the team repo, and refuses a path that leaves it. | `runTeamScript` (`src/team-scripts.ts:111`); path check at `:117-124`. | CORRECT |
| 2 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md (line 506); 32_Module_Detail_Root_A.md (line 976) | `excludeList` lists the skills kept out of delivery, reading the config read-only. | `excludeList` (`src/exclude.ts:36-39`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 711) | `aggregateTeamVotes` sums the recall and upvote counts per document over the vote files, keeps the latest recall time, and counts active contributors. | `aggregateTeamVotes` (`src/viz.ts:315-318`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 28); 32_Module_Detail_Root_A.md (line 122) | `classifySkill` returns the origin of a skill: team repo, CLI built-in, or local. | `classifySkill` (`src/agent-skills.ts:109`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 365) | `shallowFetch` is used by `import-repo.ts`. The KB gives the import line `:6`. | Caller: `src/import-repo.ts:339`. No other caller. | CORRECT (module correct; KB line is an import, as in run 280) |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 126) | `scanAgentSkills` is called from `status.ts` (at `:680`). | Callers: `src/status.ts:680` and `src/agent-skills.ts:228` (inside its own file, `scanInstalledAgents`). Outside the file: `status.ts` only. | CORRECT |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 200) | No duplicate is added: a name already present is skipped with "Already excluded.". | `excludeAdd` (`src/exclude.ts:52-66`). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 707) | `resolveVizRoot` uses an explicit `--repo` path as given; otherwise it uses the team's `votes`, `learnings`, `stats` and `knowledge` folders. | `resolveVizRoot` (`src/viz.ts:183-200`). | CORRECT |
| 9 | 4 (where data is stored) | 02_Default_Resources_Design.md (line 139); 21_Module_Index_Root_A.md (line 74) | The KB says `DefaultFolders` loads folders from `params.yaml` and text variables. It does not say where the folder names are defined. | `DefaultFolders` (`src/default-folders.ts:519`); the names are the keys of the `PARAMS` table for each kind, filtered by `TEXTS` (`src/default-folders.ts:189-191`, `:194-195`). | NOT_IN_KB |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 559); 18_CLI_Behaviour_Machine_and_Hooks.md (line 153) | Not in the KB: the KB gives the budget variable and the absent-script case, not what happens on a timeout. | `runTeamScript` (`src/team-scripts.ts:302-310`): on timeout it detaches the child, which keeps running, logs a debug line, and returns null. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for team-script parallelism at 500 members; none. | Declined: the KB records no parallel limit for that input. | Nothing to verify: no parallelism figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 12_Dashboard_Design.md (line 51) | Declined: the KB and the repository show how the report HTML is generated, not how a member's browser renders it. | Nothing to verify in the repository: rendering in a member's browser is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 6, 7, 8)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 9, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Where `DefaultFolders` names are defined (row 9).** The KB does not say (`src/default-folders.ts:189-195`).
- **Outcome of a team-script timeout (row 10).** Not in the KB (`src/team-scripts.ts:302-310`): the child is detached and keeps running, and the function returns null.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%.

Run 288 (58.3%) came immediately before it, so runs 288 and 289 do not form a pair. The stop rule stays recorded at runs 280 and 281, at runs 283 to 286, at the pair 250 and 251, and at runs 232 to 235.

The pair is runs 289 and 290. It forms only if run 290 is also at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 288 (see the quality report), which this run did not change.
