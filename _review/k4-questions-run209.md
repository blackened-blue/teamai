# teamai validation questions, run 209

**Method flag (read before scoring):** the candidate modules for this set were checked against the knowledge base before these questions were written. That breaks the rule that questions come from export names alone. This run is recorded but is not valid for the stop rule. See the run 209 entry in `k4-quality-report.md`.

Questions were written from the source file and export names listed below.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `recordRecallQuality`, and what does it record for a session? |
| 2 | 1 (component responsibility) | Which module exports `readRecallQuality`, and what does it return when no hits or misses were recorded? |
| 3 | 1 (component responsibility) | Which module exports `recallEnable` and `recallDisable`, and what does each one write? |
| 4 | 1 (component responsibility) | Which module exports `restoreInterruptedBins`, and what does it do? |
| 5 | 2 (call relationships) | Which commands run through `runManifestEdit`? |
| 6 | 2 (call relationships) | Which module uses `STEP_LAUNCH_ADAPTERS` to decide whether a tool name can run a workflow step? |
| 7 | 3 (allowed or refused) | Can `teamai push --file` send a file to a team path that `destinationOf` refuses? |
| 8 | 4 (where data is stored) | Where does `recordRecallQuality` store the per-session recall cache? |
| 9 | 4 (where data is stored) | Which files does `recallDisable` remove for each tool? |
| 10 | 5 (error or failure) | What does `readRecallQuality` return when the session cache is stale? |
| 11 | 6 (knowledge boundary) | How quickly does `teamai recall enable` finish on a team with 300 skills? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a recall hit changes what an AI tool answers? |
