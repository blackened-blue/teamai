# teamai validation questions, run 76

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai recall promote <learning-id>` runs with a learning id, which function decides whether that learning is a promotion candidate, in which source file is it defined, and which function in the command's action builds the list it is checked against? |
| 2 | 1 (component responsibility) | `teamai review <id>` acts on items stored in `.teamai/pending-review.jsonl`. Which function loads those items and from which file, and which function applies a codebase-section item when `--apply` is given? |
| 3 | 1 (component responsibility) | For each team env variable that `teamai env list --reveal` prints, which function decides whether the line shows the plaintext value or the masked one, and which function emits the warning that plaintext values will be shown? |
| 4 | 2 (call relationships) | A member adds a file under `learnings/` in the team clone and runs `teamai push --dry-run`. Starting from the loop in `src/push.ts` over the pushable types, which handler method is called for that type, and which function does that handler method hand the scan to? |
| 5 | 2 (call relationships) | When `teamai pull --dry-run` runs while contributed learnings are queued, which function does pull call to handle the queue, and what does that queue function do with the queued items under a dry run instead of calling the learnings-branch publisher? |
| 6 | 3 (allowed or refused) | Can `teamai bind-project --dry-run` preview a binding? If it is refused, which table in which file lists the refusal, which function builds the refusal message, and what exit code does the refusal set? |
| 7 | 3 (allowed or refused) | Does `teamai session push --source <platform> --session <id> --dry-run` change the teamai-reports branch? Name the function that chooses the destination repo, and say whether it runs before or after the dry-run check. |
| 8 | 4 (where data is stored) | Where does recall keep its search index for a user-scope install, and where for a project-scope install in self mode? Name the function in `src/types.ts` that returns each path, and the directory each path sits under. |
| 9 | 4 (where data is stored) | After `teamai session save --push`, where on the teamai-reports branch does the session summary go, and which value in the summary decides the file name? Name the function that computes that value. |
| 10 | 5 (error or failure) | If one line of `.teamai/pending-review.jsonl` is not valid JSON when `teamai review` reads the file, does the command stop? Name the function that handles that line, and say whether the problem is shown to the user or only logged. |
| 11 | 5 (error or failure) | If `teamai bind-project` runs on a machine with no local-agent config, which function throws the error, and which function reports it to the user and sets the process exit code? |
| 12 | 6 (knowledge boundary) | According to Cursor's own published documentation, not this repository, where does Cursor look for user-level rules, and does it read a rules folder under the home directory when the workspace sits outside the home directory? |
