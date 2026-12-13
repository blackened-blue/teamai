# teamai validation questions, run 73

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a member runs `teamai list skills --source local`, which module decides which installed AI agents' skill directories the command reads, and which module prints the local-agent section? Give both file paths and the path of the command's action in `src/index.ts`. |
| 2 | 1 (component responsibility) | `teamai recall promote`, run without a learning id, prints the learnings ready to promote. Which module computes that candidate list, where do its thresholds come from, and how does the command's action reach that module? |
| 3 | 1 (component responsibility) | `teamai hooks list` shows an install status for each AI tool. Which function computes the status for one tool's hook file, in which module is it defined, and which function calls it for the listing? |
| 4 | 2 (call relationships) | When `teamai ci extract-mr --url <GitLab MR URL> --mode comment` runs, which module posts the merge request comment, and what decides whether a second run adds a new comment or updates the existing one? |
| 5 | 2 (call relationships) | Which two AI tool hook events lead into the learnings adoption code, which function does each one call, and where in the code is the adoption join done? |
| 6 | 3 (allowed or refused) | Can `teamai remove docs <name>` remove a doc from the team repo? If it cannot, which code refuses it, what does the member see, and with which process exit code does it end? |
| 7 | 3 (allowed or refused) | Can a member label one pass of a workflow run by hand from the command line, with `teamai score --run <run id> --step <step> --pass <n> --scorer <name> --label <value>`? If not, which module refuses it, what error code appears in the output, and what exit code does the process end with? |
| 8 | 4 (where data is stored) | Where on disk does teamai write a member's per-user adoption credit file (the votes file), and which conditions in the code choose between the candidate directories? |
| 9 | 4 (where data is stored) | For a workspace folder, on which exact path does teamai look for the `.teamai` self-mode marker file, relative to the directory it is given, and which function reads it? |
| 10 | 5 (error or failure) | `teamai update --check` runs while the registry the update check queries cannot be reached and no earlier check is saved. What does the member see, which module prints it, and with which process exit code does the command end? |
| 11 | 5 (error or failure) | `teamai remove skills <name>` runs when the team repo clone cannot be refreshed first. What happens to the resource, which function reports the failure, and what exit code does the process end with? |
| 12 | 6 (knowledge boundary) | In a team repo of 300 skills on a 100 Mbps connection, how many seconds does `teamai pull --silent` take when the team repo has one new commit since the last pull? |
