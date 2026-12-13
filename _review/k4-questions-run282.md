# teamai validation questions, run 282

Method: the candidate files were chosen by a fixed seed (`random.seed(282)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 281 (83.3%). Runs 280 and 281 already formed the stop-rule pair; run 282 is checked against run 281 as a consecutive set.

Chosen files: `src/session-collector.ts`, `src/builtin-agents.ts`, `src/session-analytics.ts`, `src/namespace-resolver.ts`, `src/skill-owned-files.ts`, `src/session-share.ts`, `src/index.ts`, `src/hook-dispatch-cli.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `collectSession`, and what does it collect? |
| 2 | 1 (component responsibility) | Which module exports `deployBuiltinAgents`, and what does it deploy? |
| 3 | 1 (component responsibility) | Which module exports `attributeByRepo`, and what does it attribute? |
| 4 | 1 (component responsibility) | Which module exports `resolveNamespacedItems`, and what does it resolve? |
| 5 | 2 (call relationships) | Which module calls `removeOwnedFiles`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `reportCommandError`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isActiveNamespace` count a namespace as active when it is not in the active set? |
| 8 | 4 (where data is stored) | Where does `appendMonthlyLog` write? |
| 9 | 4 (where data is stored) | Where does `SessionShare` keep the shared session data? |
| 10 | 5 (error or failure) | What does `parseStdin` do when the hook's stdin is not valid JSON? |
| 11 | 6 (knowledge boundary) | How many sessions per minute can `session-analytics` process on a 2 GB log? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a hook's stdin arrived complete from Claude Code? |
