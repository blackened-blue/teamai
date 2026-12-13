# teamai validation questions, run 261

Method: the candidate files were chosen by a fixed seed (`random.seed(261)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/bin.ts` has no export, so its question is about its top-level behaviour. The questions were written from export and file names only. This is a fresh confirmation round after run 260.

Chosen files: `src/manifest-edit.ts`, `src/bin.ts`, `src/deep-enrich.ts`, `src/bridged-team-hooks.ts`, `src/pull.ts`, `src/workflow-commands.ts`, `src/session-trends.ts`, `src/recall.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `pullLatest`, and what does it pull? |
| 2 | 1 (component responsibility) | Which module exports `DeepEnrich`, and what does it enrich? |
| 3 | 1 (component responsibility) | Which module exports `BRIDGED_TEAM_HOOK_EVENTS`, and what does the list hold? |
| 4 | 1 (component responsibility) | Which module exports `aggregateDailySessions`, and what does it aggregate? |
| 5 | 2 (call relationships) | Which module calls `runBridgedTeamHooks`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `startWorkflow`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `workflow-commands.ts` launch an AI tool directly, outside a workflow? |
| 8 | 4 (where data is stored) | Where does `bridgedTeamHookDir` point? |
| 9 | 4 (where data is stored) | Where does `takeDailySession` write its snapshot? |
| 10 | 5 (error or failure) | What does `workflowRespond` do when no run is waiting for an answer? |
| 11 | 6 (knowledge boundary) | How long does `teamai pull` take with 500 checkouts in one team repo? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a workflow run finished successfully on a real AI tool? |
