# teamai knowledge-base validation questions, run 41

| No. | Type | Question |
|-----|------|----------|
| 1 | Type 1 (component responsibility) | Which component decides whether a team's replacement file for the default `teamai-correctness` scorer is accepted, and which template variables may that file read? |
| 2 | Type 1 (component responsibility) | For each tool, what does `teamai hooks list` show, and which status does it report for a tool that has no teamai hook entry? |
| 3 | Type 1 (component responsibility) | What does the dashboard's Sessions page show for each local session, and which status labels can it display? |
| 4 | Type 2 (call relationships) | When `teamai init` finds an existing local path for a git-provider team repo that is not a git repository, what does it do before cloning, and which call performs the clone? |
| 5 | Type 2 (call relationships) | When `teamai hooks inject` runs, which functions carry it to the hook settings of every tool, and does it honor the `sharing.hooks` auto-apply setting? |
| 6 | Type 2 (call relationships) | How does a `workflows.retention` value set in a member's config reach `teamai doctor --fix`, how is a value that is neither a duration nor `never` handled, and what applies when no level sets it? |
| 7 | Type 3 (allowed or refused in a state) | Under which repo mode and checkout condition may a pull rewrite the tracked `.teamai/.gitignore`? |
| 8 | Type 3 (allowed or refused in a state) | When `teamai init --http` runs over an existing install, which fields of the old local config does it keep, and which does it overwrite? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai recall` read its search index from, and how does that location differ between user scope and project scope? |
| 10 | Type 4 (where data is stored or written) | Which fields of the local config record an HTTP-mode team repo, and what does `teamai init --http` leave out of that record? |
| 11 | Type 5 (error or failure case) | When pull removes a previously delivered skill because it is no longer delivered here, what does it log, and when does it add the `teamai tags subscribe` hint? |
| 12 | Type 6 (knowledge boundary) | How does the commander parser decide to print an error for an unknown top-level command, and which exit code does it use? |
