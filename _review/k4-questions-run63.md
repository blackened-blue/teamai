# K4 validation questions, run 63

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `src/git-hook.ts` own for the `post-checkout`, `post-merge` and `post-rewrite` events, and why does its shell command end in `|| :`? |
| 2 | Type 1 (component responsibility) | What does `rebuildIndexAfterContribute` in `src/contribute.ts` index, and in what order relative to the published roots? |
| 3 | Type 1 (component responsibility) | What time budget does the detached session-start pull get in `src/hook-handlers.ts`, compared with the foreground session-start handlers, and why is the pull's budget larger? |
| 4 | Type 2 (call relationships between modules) | Trace how `teamai recall promote <learning-id>` reaches the `teamai-promote-learning` workflow and its `promote-candidate` step: which commands and modules are involved? |
| 5 | Type 2 (call relationships between modules) | When `teamai codebase --deep-enrich` runs in a team repo, which function starts the run, which lock does it take, and which workflow id does it name? |
| 6 | Type 2 (call relationships between modules) | During `teamai init` for a project-scope install, which functions carry the request down to `installGitHook` in `src/git-hook.ts`? |
| 7 | Type 3 (what is allowed or refused in a given state) | Which `prompt_file` paths does the workflow parser refuse, and how does the rule differ for a step inside a workflow folder versus a flat workflow file? |
| 8 | Type 3 (what is allowed or refused in a given state) | When `teamai uninstall` finds a project data home whose recorded checkout is missing, does it delete that data home, and what does it tell the member to do? |
| 9 | Type 4 (where data is stored or written) | For a user-scope install, which file holds the excluded-skills list that `teamai skill exclude add` writes, and which pull state field does the command clear so the next pull applies the change? |
| 10 | Type 4 (where data is stored or written) | Where in the team repo does `teamai codebase --deep-enrich --project <slug>` write its component docs? |
| 11 | Type 5 (error or failure case and how it is reported) | What exit code does `teamai recall maintenance promote-candidate --learning <id>` return for a learning that is not a candidate, and how does the workflow step classify that failure? |
| 12 | Type 6 (knowledge boundary) | How does Git itself execute a `hook.<name>.command` config hook internally, including which C source function forks the shell? |
