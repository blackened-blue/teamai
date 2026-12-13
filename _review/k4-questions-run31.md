# teamai knowledge base validation questions, run 31

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module owns the per-source freshness verdict that `teamai codebase` reports, and what does it compare to decide between `current` and `stale`? |
| 2 | Type 1 (component responsibility) | Which module writes teamai's post-merge block into a checkout's git hooks, and which handler does the hook table register for the `post-merge` event? |
| 3 | Type 1 (component responsibility) | What does the hidden `teamai contribute-check` command do, and which module implements it? |
| 4 | Type 2 (call relationships) | When the dashboard serves `/api/kb-summary` and `/kb-report`, which modules does it call to aggregate the knowledge-base data and to render the report? |
| 5 | Type 2 (call relationships) | How does `teamai uninstall` build its removal plan, and which function prints the plan summary before anything is deleted? |
| 6 | Type 2 (call relationships) | In the `teamai-codebase-enrich` workflow, which steps receive `wiki_root` and `project` through their environment, and which step produces the `modules` and `domain` outputs? |
| 7 | Type 3 (allowed or refused in a state) | A source file that a codebase freshness check looks for has been deleted from the repo. Under what conditions does the verdict become `missing` rather than `unknown`? |
| 8 | Type 3 (allowed or refused in a state) | Can `teamai status --all` remove orphan project partitions under the data home, and what does it rely on to decide a partition is orphaned? |
| 9 | Type 4 (where data is stored or written) | In which files does the teamai git hook write its post-merge block, and which git config section does `teamai uninstall` name when a member must remove the hook record by hand? |
| 10 | Type 4 (where data is stored or written) | Where does the `teamai-codebase-enrich` workflow write the module pages it generates, and which workflow input determines that location? |
| 11 | Type 5 (error or failure case) | When `teamai pull` cannot reach the team repo, what exit code does a member's manual pull return, and why does a hook-started pull not fail the session in the same way? |
| 12 | Type 6 (knowledge boundary) | How does Claude Code's own harness decide to fire a Stop hook at the end of a session, and how does it retry when a hook command times out? |
