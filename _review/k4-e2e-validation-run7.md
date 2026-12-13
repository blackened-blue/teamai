# K4 Step 4 E2E validation, run 7

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Questions: `_review/k4-questions-run7.md`. The answers came from knowledge base documents only; each claim was checked with read-only commands against `/Users/blackened-blue/Desktop/codespaces/teamai-cli`. Question 12 is a boundary check and was not code-verified.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 | 18 (section 6, `packages`) | The `packages` command in `src/pkg/commands.ts` installs npm and Claude plugin packages, and `teamai.lock` is read and written through `src/pkg/manifest.ts`. | `src/pkg/commands.ts:289`, `:304` (installs); `:319` (save lock); `src/pkg/manifest.ts:22` (lock name), `:150` (load), `:162` (save) | CORRECT |
| 2 | Type 1 | 18 (section 8, `hooks list`) | It reads each tool's hook settings file or adapter artifact and prints installed, missing or not configured; the KB gives no skip rule. | `src/hooks-cmd.ts:224` (excluded tools skipped), `:227` and `:233` (kiro and agy skipped when their directory is absent), `:257` (duplicate settings file skipped), `:280` (not configured) | PARTIAL: the skip rules exist in code, but the KB does not state them |
| 3 | Type 1 | 20 (section 6, `review`) | `teamai review` is handled by `src/review-cmd.ts`, and pending items are stored in `<cwd>/.teamai/pending-review.jsonl`. | `src/index.ts:2159-2167` (actions and options); `src/review-cmd.ts:192` (`reviewCmd`); `src/review-store.ts:51` (`PENDING_REVIEW_PATH`) | CORRECT |
| 4 | Type 2 | 20 (section 4.4), with 16 (section 19) and 02 | `import --from-mr` hands off to `src/import-from-mr.ts`, which starts the default workflow `teamai-import-from-mr`. | `src/import.ts:232-242` (handoff to `ImportFromMr.start`); `src/import-from-mr.ts:2` (names the workflow the command starts) | CORRECT (the workflow name comes from 16 and 02, not from 20) |
| 5 | Type 2 | 20 (section 7.1), with 16 | `ci extract-mr` starts `teamai-ci-extract-mr` on the local driver; later steps run the `ci comment`, `ci write` and `ci artifacts` verbs. The KB does not describe how drafting is shared with `teamai-import-from-mr`. | `workflows/teamai-ci-extract-mr.yaml:23-24` (step `extract` runs `teamai-import-from-mr`); `:32-36` (comment); `:43-49` (write); `:57-61` (artifacts); `src/ci/extract-mr.ts:3-4` | PARTIAL: the verbs are right, but the KB omits the import-from-mr drafting step that runs first |
| 6 | Type 2 | 18 (section 7, `update`) | Each outcome is recorded with `setInstallationUpdate` in `installations.json`, then `teamai hooks inject --silent` refreshes the hooks. | `src/update.ts:1460-1462` (hook refresh through the updated entry); `:1473`, `:1480`, `:1518` (running copy outcomes); `src/installations.ts:212` | PARTIAL: the answer covers only the running copy; the code also records `skipped` and `failed` outcomes for other registered copies (`src/update.ts:1133`, `:1178`), which the KB marks not verified |
| 7 | Type 3 | 17 (section 11.3, `tags add`) | If `tags.yaml` exists but does not parse, the command leaves it unchanged, prints "could not be read, so it was left unchanged", and exits 1. | `src/tags.ts:231-233` (file exists, error logged, `process.exitCode = 1`); `src/utils/tags.ts:53-58` (parse failure returns null) | CORRECT |
| 8 | Type 3 | 19 (section 3, `self-improvement run`), with 14 | The run starts `teamai-self-improvement` for a scorer's repeated failures; the KB does not state the one-failure rule or what happens without it. | `workflows/teamai-self-improvement.yaml:15` (`improve` runs with 2 or more failures, or 1 failure when a proposal is open; otherwise it does not run) | NOT_IN_KB: doc 19 marks the workflow steps `[not verified, not read]`, and doc 14 leaves the failure threshold unverified |
| 9 | Type 4 | 20 (section 7.1) | With `--mode write`, the learning is written to `<team repo>/learnings/<YYYY-MM-DD>-<title>.md`; when a source file changed, the teamwiki update is committed and pushed with it. | `src/ci/extract-mr.ts:145-156` (learning path); `:135` (`teamwiki` added to changed files); `:159-166` (one commit and push, `[teamai] CI extract knowledge from MR`) | CORRECT |
| 10 | Type 4 | 18 (section 6, `stats`) | Local events come from `<data home>/usage.jsonl`, or `~/.teamai/user-usage.jsonl` for user scope; the team's figures come from the reports checkout, and the file is not named. | `src/stats.ts:259` (`readUsageEvents`); `src/usage-tracker.ts:34-41` (path rule); `src/stats.ts:73` (`stats/<username>.yaml` in the reports worktree) | PARTIAL: the local half is correct; the KB does not name `stats/<username>.yaml` |
| 11 | Type 5 | 18 (section 6, `script run`) | An unknown event exits 1 with "Unknown script"; a path that leaves the team repo exits 1 with "was not run because its path leaves the team repo". | `src/script-commands.ts:16-19` (unknown event, `exitCode = 1`); `:55-61` (path leaves repo, `exitCode = 1`) | CORRECT |
| 12 | Type 6 | README (cognitive boundary, explicitly not covered) | Declined: the KB does not cover commander.js internals, and records only teamai's calls to it. | Not code-verified (boundary question) | BOUNDARY_OK |

## Statistics

- CORRECT: 6/12 (Q1, Q3, Q4, Q7, Q9, Q11)
- PARTIAL: 4/12 (Q2, Q5, Q6, Q10)
- INCORRECT: 0/12
- NOT_IN_KB: 1/12 (Q8)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (6 + 1) / 12 = 58.3%

## Knowledge base gaps

1. **20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 4.4 (`import --from-mr`).** It does not name `teamai-import-from-mr` as the workflow the command starts. The name appears only in 16 and 02, while `src/import-from-mr.ts:2` states it directly.
2. **20, section 7.1 (`ci extract-mr`).** It does not describe the `extract` step that runs `teamai-import-from-mr` (`workflows/teamai-ci-extract-mr.yaml:23-31`), nor that the `write` step's teamwiki update runs `teamai-import-from-repo` (`src/ci/extract-mr.ts:241`).
3. **18_CLI_Behaviour_Machine_and_Hooks.md, section 8 (`hooks list`).** It gives the status values but not the skip rules (`src/hooks-cmd.ts:224`, `:227`, `:233`, `:257`).
4. **18, section 7 (`update`).** It covers only the running copy. The `skipped` outcome and the other-copy path (`src/update.ts:1133-1210`) are missing, and the KB marks that path not verified.
5. **18, section 6 (`stats`).** It names the reports checkout but not the file read for team figures, `stats/<username>.yaml` (`src/stats.ts:73`).
6. **19_CLI_Behaviour_Workflows_and_Scoring.md, section 3, and 14_Uncovered_Modules_Design.md (ScorerResults note).** The one-failure rule lives in `workflows/teamai-self-improvement.yaml:15`. The KB marks the workflow steps `[not verified, not read]`, so the rule is absent from the KB.
