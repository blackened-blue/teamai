# K4 E2E validation, run 85

Answers from the knowledge base only. Routing followed: README.md, then the component and CLI behaviour documents it points to. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 19_CLI_Behaviour_Workflows_and_Scoring.md §5 score; 34_Module_Detail_Root_C.md (score-commands.ts) | `envelopeOf` in `src/scorers/score-answer.ts` builds it; with one label the success `data` holds `run` and `label` (several labels give `run` and `labels`; `--push` adds delivery keys) | not checked | pending |
| 2 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §7.2 skill get; 34_Module_Detail_Root_C.md (skill-content.ts) | `src/skill-content.ts` builds it; with `--full` it appends each skill's `references/` files, then its `templates/` files, after the SKILL.md text | not checked | pending |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (install-prefix.ts, installations.ts); 22_Module_Index_Root_B.md; 18_CLI_Behaviour_Machine_and_Hooks.md §update | Partly covered: the KB names no function called "install method"; `isVoltaPackageImage` decides the Volta case, `prefixFromEntryPath` decides the npm layout, and `describeInstallation` (installations.ts) sets `managedByVolta` from them | not checked | pending |
| 4 | 2 (call relationships) | 16_CLI_Command_Reference.md (env exec); 32_Module_Detail_Root_A.md (env-exec.ts); 18_CLI_Behaviour_Machine_and_Hooks.md §env exec | Registered at `src/index.ts:867` as variadic `<command...>`; the words reach `envExec(words, options, cwd)` in `src/env-exec.ts:87`, called from `src/index.ts:870-874` (the KB lists a declared argument, so the question's premise may differ from the code) | not checked | pending |
| 5 | 2 (call relationships) | 19_CLI_Behaviour_Workflows_and_Scoring.md §7 digest; 32_Module_Detail_Root_A.md (digest-failures.ts) | Plain `teamai digest` is handled by `src/digest.ts`; `teamai digest --json` is handled by `src/digest-failures.ts` (dispatch at `src/index.ts:1429-1441`) | not checked | pending |
| 6 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md §5 score (refusals); 34_Module_Detail_Root_C.md (score-commands.ts) | Not settled: no listed refusal covers `--team-session` with `--session`; the only session-flag refusal recorded is `--run` with a session flag (`src/score-commands.ts:159`), and the validation inside `score()` is not documented | not checked | pending |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md §4.3 and pull options; 34_Module_Detail_Root_C.md (team-ref.ts); 07_Resource_Sync_Design.md | Not covered: `--team-ref` refusals and their exit 1 are documented, but the behaviour for a ref that is missing or lacks teamai.yaml, and whether the checkout moves (`transitionTeamRepo`), is not recorded | not checked | pending |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (installations.ts); 22_Module_Index_Root_B.md; 45_Deep_Branches_Config_Stores_Ledger.md (getDataHome); 01_Shared_Utilities_Design.md | The record is `<teamai home>/installations.json` (`src/installations.ts:44-45`); the directory comes from the teamai home (`getTeamaiHome`, under `getDataHome`), and the member home from HOME, USERPROFILE or `os.homedir()`; the body of `getTeamaiHome` is not recorded | not checked | pending |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (cache-cmd.ts); 40_Module_Detail_Scorers_Resources_Utils.md (cache-index.ts); 01_Shared_Utilities_Design.md (Data Model) | The index is `.cache-index.json` (`src/utils/cache-index.ts:13`) in the cache root, which is `TEAMAI_CACHE_DIR` or `~/.teamai/cache/repos` (`cache-index.ts:96-98`) | not checked | pending |
| 10 | 5 (error or failure case) | 18_CLI_Behaviour_Machine_and_Hooks.md §hooks inject; 33_Module_Detail_Root_B.md (hooks-cmd.ts, hooks.ts); 10_Hooks_Design.md | Partly covered: `hooks inject` exits 1 when reconcile is not ok (`src/hooks-cmd.ts:169-171`); `readHookFile` in `src/hooks.ts` throws on an unparsable hook file and says teamai left it as it is, but the KB does not confirm that Claude's settings.json is read through it | not checked | pending |
| 11 | 5 (error or failure case) | 18_CLI_Behaviour_Machine_and_Hooks.md §update (other installed copy, Volta); 33_Module_Detail_Root_B.md (installations.ts) | For a registered Volta-managed copy, update does not install; it records `skipped` in `installations.json`, outcome `ok`, exit 0, message printed by `src/update.ts:1127-1135`; the KB does not say whether the running Volta copy takes the same path | not checked | pending |
| 12 | 6 (knowledge boundary) | 18_CLI_Behaviour_Machine_and_Hooks.md §env exec (exit codes); 16_CLI_Command_Reference.md; 32_Module_Detail_Root_A.md (env-exec.ts) | Partly answered: exit 2 when no command follows (`src/env-exec.ts:101-103`); the KB does not record the error text or which component prints it, so that part is declined | not checked | pending |

## KB gaps

- **No install-method function (Q3):** the KB has no term or function for "install method"; the answer is assembled from `isVoltaPackageImage`, `prefixFromEntryPath` and `describeInstallation`.
- **Body of `getTeamaiHome` (Q8):** the docs name it, but its resolution logic is not recorded in the documents read.
- **`score()` validation (Q6):** the refusal list covers `--run` with session flags only; checks for `--session` with `--team-session` are not documented.
- **Team ref failure path (Q7):** `resolveTeamRef` is recorded only as running git; the result for an unknown ref and the effect of `transitionTeamRepo` on the checkout are not recorded.
- **Claude settings parse failure (Q10):** the parse-failure behaviour is documented for hook files (`readHookFile`), not explicitly for Claude's settings.json.
- **Running Volta copy (Q11):** the Volta branch is documented for another registered copy; the running copy's path is not separated out.
- **env exec error text (Q12):** exit codes are recorded, but the message text and the printing component are not.
- **Premise check (Q4):** the KB lists `env exec <command...>` as a variadic argument, which differs from the question's premise of no declared parameters. Not verified against source.
- **Baseline freshness:** every answer is as of commit `56fabd9e`; the code checks are still pending.

## Code verification (run 85, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `envelopeOf` is at `src/scorers/score-answer.ts:197`. The success keys (`run`, `label`) were not verified in this pass. |
| 2 | CORRECT | `src/skill-content.ts:33`: `SUPPLEMENTARY_DIRS = ['references', 'templates']`. |
| 3 | PARTIAL | `describeInstallation` and the Volta and prefix helpers were named; the answer did not give a single "install method" function, which the question assumed. |
| 4 | PARTIAL | `exec <command...>` is registered at `src/index.ts:867`. The words reach `envExec` through `process.argv` after `exec` (`src/index.ts:872-874`), which the answer did not describe. |
| 5 | PARTIAL | `--json` goes to `DigestFailures.print` (`src/index.ts:1429-1431`, `src/digest-failures.ts`). The plain form's module was not verified. |
| 6 | INCORRECT | The answer said no refusal covers `--team-session` with `--session`. `score()` refuses it with `invalid_arguments` (`src/score-commands.ts:73`). Doc 19 already listed the `:73` refusal; it was not found. |
| 7 | NOT_IN_KB | Not covered in the KB; declined. |
| 8 | CORRECT | `installationsPath()` (`src/installations.ts:43-45`) is `<teamai home>/installations.json`. |
| 9 | CORRECT | `.cache-index.json` (`src/utils/cache-index.ts:13`); `getCacheRoot` (`:96-98`) uses `TEAMAI_CACHE_DIR` or `~/.teamai/cache/repos`. |
| 10 | PARTIAL | Exit 1 on reconcile failure is right. The Claude settings parse path was not confirmed. |
| 11 | PARTIAL | The Volta skip for a registered copy is right (`src/update.ts:1127-1135`, `setInstallationUpdate(..., 'skipped')`). The running copy's path and the outcome field were not verified. |
| 12 | PARTIAL | The exit 2 is right (`src/env-exec.ts:101-103`). The message is in `envExec` and the answer did not give it. The question is repo-answerable, so it is not a boundary item. |

Score: CORRECT 3/12 (Q2, Q8, Q9), PARTIAL 7 (Q1, Q3, Q4, Q5, Q10, Q11, Q12), INCORRECT 1 (Q6), NOT_IN_KB 1 (Q7), BOUNDARY_OK 0 (none typed as boundary once Q12 is regraded).
E2E accuracy = (3 + 0) / 12 = 25.0% (target at least 80%: NOT met). Note: Q12 was typed as knowledge-boundary by its author but the commander-free part (the message and printer) is in this repository, so it is graded as PARTIAL, not BOUNDARY_OK.

KB fixes made after this run: doc 19 (`--team-session` with `--session` or `--source` refusal at `src/score-commands.ts:73`); doc 18 (env exec error text, and the words coming from `process.argv`).
