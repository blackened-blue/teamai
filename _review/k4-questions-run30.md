# Validation questions, run 30

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 | When `teamai members` reads one member's config, which function builds the list of roots it searches, and which function reads that member's config from those roots? |
| 2 | Type 1 | Which input folders and manifest file does `teamai codebase --deep-enrich` read, and which module reads them? |
| 3 | Type 1 | Which module parses a workflow's `timeout` header and a step's `timeout`, and which module enforces the limit while a run is in progress? |
| 4 | Type 2 | When `teamai skill get` receives several names, which module does it call to resolve each name, and which module renders the content it prints? |
| 5 | Type 2 | How does `teamai benchmark run <suite>` reach the `teamai-benchmark` workflow: which functions in `workflow-commands.ts` pass the suite and its options into the run? |
| 6 | Type 2 | When `teamai source add <repo>` is given a git repository, which provider decides the clone target, and where is that decision made? |
| 7 | Type 3 | If `TEAMAI_RECALL_DISABLED=1` is set in the environment, is `teamai recall enable` allowed to turn recall back on, and what does recall report while the variable is set? |
| 8 | Type 3 | When a scope has no `teamai.yaml` team config, does `teamai pull` stop the whole run or skip that scope, and what does it log? |
| 9 | Type 4 | Where does `teamai benchmark report` write its benchmark record for each run directory, and which function builds the report object before it is written? |
| 10 | Type 4 | For a project-scope install, which directory layout does teamai write under the project root, and which module computes the per-tool paths inside it? |
| 11 | Type 5 | What message and exit result does `teamai dashboard --port 70000` produce, and which function raises that error? |
| 12 | Type 6 | How does the commander library's internal option parser handle an unknown option, and in which commander version did that behaviour change? |
