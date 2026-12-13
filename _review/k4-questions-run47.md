# teamai knowledge validation questions, run 47

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `src/dashboard/distribution.ts` own, and which of its exported functions only read the distribution state while which ones change the team config? |
| 2 | Type 1 (component responsibility) | What is `src/workflow/requirements.ts` responsible for when a step declares `network` or `isolation`, and how does it classify each requirement as strict or best-effort? |
| 3 | Type 1 (component responsibility) | What does `skillList` in `src/skill-cmd.ts` do, and which sources does its default output combine when `teamai skill` runs with no arguments? |
| 4 | Type 2 (call relationships between modules) | When a member runs `teamai hooks inject`, which function in `src/index.ts` hands the work to which function in `src/hooks-cmd.ts`, and what does `--silent` change on the way? |
| 5 | Type 2 (call relationships between modules) | How is a workflow step's `with:` input set checked against the child workflow's declared `inputs`, and in which function in `src/workflow/cache.ts` does that check live? |
| 6 | Type 2 (call relationships between modules) | How does `teamai contribute --file` hand a learning to publication: which module writes the queue, and which later command publishes it to the team repo? |
| 7 | Type 3 (what is allowed or refused in a given state) | What does the dashboard's `/api/distribution` endpoint accept, and what does a POST to `/api/distribution/roles` return when no workspace with a teamai config is selected? |
| 8 | Type 3 (what is allowed or refused in a given state) | When a workflow step declares `network` and the driver cannot enforce it, is the step held or run, and what does the run record about it? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai contribute` keep a learning while it waits to be published, and does that location differ between self mode and the other team repo modes? |
| 10 | Type 4 (where data is stored or written) | Where does an accepted learning land in the team repo, and how do `--namespace` and the shared root decide its folder under `learnings/`? |
| 11 | Type 5 (error or failure case and how it is reported) | What happens when `teamai contribute --file` is given an empty file, and does that path set a non-zero exit status? |
| 12 | Type 6 (knowledge boundary) | How does Oxlint's JavaScript plugin loader resolve rule options internally inside the Oxlint binary? |
