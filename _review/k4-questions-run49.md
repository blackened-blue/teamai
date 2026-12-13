# teamai validation questions, run 49

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module owns the team's `manifest/members.yaml` file, and what roles does a member who is not listed in it get? |
| 2 | Type 1 (component responsibility) | What does `teamai codebase --lint --json` output, what does `--severity` filter, and which function builds the lint report? |
| 3 | Type 1 (component responsibility) | What is the responsibility of `runShortcut` in `src/workflow-commands.ts`, and how does it end when the started run does not succeed? |
| 4 | Type 2 (call relationships between modules) | When `teamai recall promote <learning-id>` runs without `--dry-run`, which workflow does it start, and which inputs does it pass, including the `--category` value? |
| 5 | Type 2 (call relationships between modules) | How does `teamai hooks inject` install the OpenCode plugin file, and where does the file land for project scope compared with user scope? |
| 6 | Type 2 (call relationships between modules) | When a default scorer such as `teamai-score` fills in its rubric, which function decides between a team's replacement file and the rubric teamai ships, and where does each come from? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under what conditions does the `contribute` step of `teamai-share-learnings` run, and what happens to it when the list of learnings is empty? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which changes to a team file named like a default scorer does pull refuse, such as one that changes the inputs or outputs teamai's default offers? |
| 9 | Type 4 (where data is stored or written) | Where does teamai's git hook live on Git 2.54 or newer compared with older Git, and which events does it register? |
| 10 | Type 4 (where data is stored or written) | When `teamai uninstall` runs, what does it remove from the data home directory, and what does it keep there? |
| 11 | Type 5 (error or failure case and how it is reported) | What HTTP status and message does the dashboard return for `GET /api/workflows/run` when the run id is not in the selected workspace, and what does it return when no workspace config is selected? |
| 12 | Type 6 (knowledge boundary) | How does OpenCode's plugin loader internally discover the `teamai-hooks.ts` file, and how does it decide which of its event handlers to call? |
