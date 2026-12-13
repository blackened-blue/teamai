# K4 end-to-end validation, run 94

Scope: answers from the knowledge base only. Routing followed from `README.md`. No file in the teamai-cli source repository was read. Questions: `_review/k4-questions-run94.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (leave as 'not checked') | Result (leave as 'pending') |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §11.2; 16_CLI_Command_Reference.md §5 | src/tags.ts holds the subscribe logic (tags.ts:119-158, writes subscribedTags); the command is registered at src/index.ts:607. | not checked | pending |
| 2 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (Code entry, call sequence); 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.1, §4.3 | src/import-from-repo.ts starts the run (ImportFromRepo.start at line 118, runShortcut at line 144, to workflow-commands.ts:816); importCmd at src/import.ts:96 dispatches the flag, but the KB names no import.ts function for --from-repo specifically (only the --dir call at import.ts:273). Partly covered. | not checked | pending |
| 3 | 1 (component responsibility) | 02_Default_Resources_Design.md (AI Quick Reference, scorers row, Flow 3); 09_Sessions_and_Scoring_Design.md (Default scorers row) | src/default-scorers.ts reads the shipped rubrics: shipped(name) reads scorers/<name>.md (default-scorers.ts:57-65) from the scorers/ folder in the package (teamai-routing, teamai-adoption, teamai-correctness). defaultScorerRubric in src/scorers/cache.ts:90-104 falls back to them (15_Additional_Modules_Design.md §7). | not checked | pending |
| 4 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md §11.2, §4.6; 07_Resource_Sync_Design.md | src/tags.ts writes subscribedTags to the scope config (saveTagsScopeConfig at tags.ts:33-38, called at :156) and clears state.lastPullRev (tags.ts:44), so the next pull is a full sync. How pull then filters resources by tag is not covered. Partly covered. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md §11.1; 07_Resource_Sync_Design.md | Declined: the KB covers what tags list prints (subscriptions and a tag table), not an untagged-skill count, and 07 documents layer resolution but not the tag-filtering resolver. | not checked | pending |
| 6 | 3 (allowed or refused) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.2, §4.3, §5.1; 06_Codebase_Knowledge_Design.md (settings.team_repo note) | A detached team repo is refused with DetachedTeamRepoError (utils/git.ts:782-799), exit 1. The KB says --output (hidden) skips the team-repo writability check (§4.2) and that settings.team_repo is set only without --output (06, import-from-repo.ts:140), but does not state this for --from-repo. Partly covered. | not checked | pending |
| 7 | 3 (allowed or refused) | 16_CLI_Command_Reference.md §5 (tags add row); 17_CLI_Behaviour_Sync_and_Setup.md §11.3 | Declined on the refusal: the KB records only the help text (type must be skills or rules). No refusal path, exit code or output for other types is documented. | not checked | pending |
| 8 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md §11.3, §3.4 (Writes); 07_Resource_Sync_Design.md (Team clone row) | tags add writes tags.yaml in the team clone (saveTagsConfig, src/utils/tags.ts:113-121) and does not commit or push it. The clone is localConfig.repo.localPath. Which checkout resolveTagsScope picks is not traced in the KB. Partly covered. | not checked | pending |
| 9 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.2, §5.1; 06_Codebase_Knowledge_Design.md (settings.team_repo note) | The teamwiki is written to <team clone>/teamwiki by default, or to <output path>/teamwiki with --output; the choice is made in src/utils/teamwiki-root.ts:30-36. The repo clone cache is a separate location (§4.3). | not checked | pending |
| 10 | 5 (error or failure case) | 17_CLI_Behaviour_Sync_and_Setup.md §11.3 | tags add leaves the file unchanged and exits 1 with "tags.yaml in <repo> could not be read, so it was left unchanged. Fix it, then run the command again." The error is printed by src/tags.ts:232-233. | not checked | pending |
| 11 | 5 (error or failure case) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.1, §4.3; 06_Codebase_Knowledge_Design.md | src/import.ts prints the closing line "The import of <url> did not finish; the failed step is named above." (import.ts:171), exit 1. The failed step prints its own message, and a thrown ImportRunFailed is not reprinted (import.ts:296-306). Whether the step text appears twice is not stated. Partly covered. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md (Cognitive boundary, Explicitly not covered: performance, load and latency); 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.3 | Declined: the KB excludes performance, load and latency figures and records no timing or memory data. It notes only that the clone depth is always 1 (§4.3), which is not a timing figure. | not checked | pending |

## KB gaps

1. Pull-side tag filtering: how subscriptions select skills and rules at pull time, and the untagged-skill count (Q4, Q5). Document 07 covers layers and delivery but not tags.
2. The resolver behind tags commands (resolveTagsScope) and which checkout it picks (Q8).
3. Validation of tags add for types other than skills or rules: the refusal, its exit code and its output (Q7). The KB has only the help text.
4. The import.ts function that hands --from-repo to the run. Only the --dir path is named (ImportFromRepo.start at import.ts:273) (Q2).
5. Whether --output lets import --from-repo bypass the detached-team-repo refusal. Implied for --dir, not stated for --from-repo (Q6).
6. Whether a failed import prints the step's message and the closing line twice (Q11).
7. Performance, load and latency of import --from-repo (Q12). This is excluded by design, so the KB cannot answer it.

## Code verification (run 94, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `tagsSubscribe` is at `src/tags.ts:119`; the command calls it at `src/index.ts:611-612` (registration nearby at `:607`). |
| 2 | PARTIAL | `ImportFromRepo.start` (`src/import-from-repo.ts:118`) is right. The `src/import.ts` function that hands `--from-repo` to it was not named. |
| 3 | CORRECT | `shipped(name)` reads `defaultsDir()/<name>.md` (`src/default-scorers.ts:57-61`). |
| 4 | PARTIAL | `saveTagsScopeConfig` (`src/tags.ts:33-38`) and `state.lastPullRev` (`:44`) are right; the pull-side filter was not covered. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | `DetachedTeamRepoError` (`src/utils/git.ts:782`) is right. Whether `--output` bypasses the check was not stated for `--from-repo`. |
| 7 | NOT_IN_KB | Declined. The type check is at `src/index.ts:638` and `:661`, which the answer did not find. |
| 8 | PARTIAL | `saveTagsConfig` (`src/utils/tags.ts:113-121`) is right; `resolveTagsScope` was not traced. |
| 9 | CORRECT | `resolveTeamwiki` (`src/utils/teamwiki-root.ts:30-36`) chooses the location. |
| 10 | CORRECT | `tags.yaml in <repo> could not be read, so it was left unchanged. ...` is logged and exit 1 at `src/tags.ts:232-233`. |
| 11 | PARTIAL | The closing line is at `src/import.ts:171`; whether the failed step's text is printed twice was not settled. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q3, Q9, Q10), PARTIAL 5/12 (Q2, Q4, Q6, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q5, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
Note: this set's topics differ from run 93, so the comparison with run 93 is noisy and does not by itself show whether the open-gap closure raised the score.
