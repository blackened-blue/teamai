# K4 validation questions, run 54

| No. | Type | Question |
|-----|------|----------|
| 1 | Type 1 (component responsibility) | In `src/pull.ts`, what does `removeUndeliveredSkillCopy` check before it deletes a skill copy that pull no longer delivers, and which outcomes leave the copy in place? |
| 2 | Type 1 (component responsibility) | Which module builds the response of the dashboard's `/api/member-settings` route, and what does the route return when the workspace has no config? |
| 3 | Type 1 (component responsibility) | What does `parseHitl` in `src/workflow/parse-hitl.ts` accept as the short form of an `approve` declaration, and what fields does the resulting request get by default? |
| 4 | Type 2 (call relationships between modules) | How does `teamai hooks inject --silent` reach the hook installation code: which command handler sets silent mode, and where is the success message skipped? |
| 5 | Type 2 (call relationships between modules) | How does `teamai recall <query>` turn its ranked results into the text it prints, and which function writes that text to stdout? |
| 6 | Type 2 (call relationships between modules) | Which helper does the `teamai doctor` check "Contributed learnings are published" call to read its queue, and which directory does that helper list? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under what condition does teamai refuse a GitLab command because `TEAMAI_GITLAB_HOST` and `GITLAB_URL` disagree, and what must the member change to continue? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which namespace declarations does the manifest schema refuse, and what text does it show for a refused one? |
| 9 | Type 4 (where data is stored or written) | Where does teamai look for a sandbox profile that a driver names, in what order are those places searched, and where does a member's personal profile go? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai contribute` keep a learning that cannot be published yet, and how does that location differ between self mode and a team repo? |
| 11 | Type 5 (error or failure case and how it is reported) | When a learning's `related:` frontmatter cannot be parsed during `teamai contribute`, is the contribution refused, and what message does the member see? |
| 12 | Type 6 (knowledge boundary) | How does Claude Code decide when to compact a long conversation, and what token threshold triggers it? |
