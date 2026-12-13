| No. | Type | Question |
| --- | --- | --- |
| 1 | Type 1 (component responsibility) | Which module rewrites the marketplace manifest after a skill push or removal, and which plugin entries does it leave untouched? |
| 2 | Type 1 (component responsibility) | Which function builds the list of checks that `teamai doctor` runs, and how does its stage argument change that list? |
| 3 | Type 1 (component responsibility) | Which module builds the run detail that `GET /api/workflows/run` returns to the dashboard, and which module routes that request to it? |
| 4 | Type 2 (call relationships) | When `teamai pull` runs at session start, how does it decide to skip the team-repo fetch, and which constant sets that window? |
| 5 | Type 2 (call relationships) | How does `teamai contribute` choose the learnings namespace subdirectory for a new learning, and which module supplies the namespaces it chooses from? |
| 6 | Type 2 (call relationships) | When `teamai hooks remove` runs, which function removes the hooks from each AI tool's settings, and which option tells it to remove all of them? |
| 7 | Type 3 (allowed or refused in a given state) | What does `teamai source add` refuse when the name or the repo URL is already configured, and where is that check made? |
| 8 | Type 3 (allowed or refused in a given state) | Does `teamai hooks remove` accept `--dry-run`, and if not, which module records the reason? |
| 9 | Type 4 (where data is stored or written) | Where does the scorer label store write its labels and pending labels, and which setting roots that directory? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai contribute --file` keep a learning in the queue before it is published, in self mode and in team-repo mode? |
| 11 | Type 5 (error or failure case) | What happens when a local-agent plugin install fails: what is recorded, and when is the next install attempt allowed? |
| 12 | Type 6 (knowledge boundary) | How does esbuild's chunk-splitting logic decide which modules go into a shared chunk in tsup's ESM build? |
