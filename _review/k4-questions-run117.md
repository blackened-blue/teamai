# teamai validation questions, run 117

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `teamai review`, which source file decides whether a pending item may be auto-applied to a document, and which file converts a legacy line of `.teamai/pending-review.jsonl` into the current item shape? |
| 2 | 1 (component responsibility) | When `mergeMemberConfig` in `src/members.ts` receives an input with no `role`, which role does the returned config carry, and which part of the code is responsible for saving that config? |
| 3 | 1 (component responsibility) | Which two files in `src/pkg/` split the work for a package manifest: one loads, saves and hashes `teamai.yaml` and `teamai.lock`, and the other runs the package adapters during an install? Name both files. |
| 4 | 2 (call relationships) | When `teamai review <id> --apply` succeeds without `--dry-run`, which function removes the item from `pending-review.jsonl`, and does the target document write happen inside the lock that function holds? |
| 5 | 2 (call relationships) | After `teamai projects set` saves a new active project list, what does it write to the pull state for that directory, and which function performs that write? |
| 6 | 3 (allowed or refused) | A pending review item has kind `codebase-section` and risk `high`. `teamai review --all-apply` runs with no `--max-risk` option. Is the item applied, and how does the output report it? |
| 7 | 3 (allowed or refused) | `teamai projects set` is given two project ids: one present in `manifest/projects.yaml` and one absent from it. Is the active project list saved, and what exit status does the command leave? |
| 8 | 4 (where data is stored) | `teamai review` is run from a workspace directory that is not the team repo clone. Which pending-review file does it read, expressed as a path relative to the directory the command runs in? |
| 9 | 4 (where data is stored) | In a non-HTTP team repo that keeps reports on the `teamai-reports` branch, a member file exists with the same name in the reports checkout and in the default-branch clone. Which copy's contents does `teamai members list` show for that member? |
| 10 | 5 (error or failure) | `teamai review <id> --apply` is run for a pending item whose kind is `domain-drift`. What happens to the item in `pending-review.jsonl`, what does the command print, and what exit status does it leave? |
| 11 | 5 (error or failure) | A file in the team's `members` folder contains YAML that does not parse. What does `teamai members list` print for the "Team members (N)" header and for that file, and does the command exit non-zero? |
| 12 | 6 (knowledge boundary) | On a developer laptop, how many wall-clock seconds does `teamai review --all-apply` take to apply 500 pending `codebase-section` items whose target files already exist? Measure it with a real run and report the time. |
