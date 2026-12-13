# K4 end-to-end validation, run 271

Purpose: a fresh confirmation round after run 270.

Method: the candidate files were chosen by a fixed seed (`random.seed(271)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run271.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. `src/deep-enrich.ts` was chosen but no question was drawn from it.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 82); 33_Module_Detail_Root_B.md (line 752) | `entryLayout` gives the namespace layout for an entry type (env, hooks, MCP, models). The KB names its callers but does not say what the returned layout holds. | `entryLayout` (`src/namespaced-entries.ts:74-82`) returns the directory, file, activation, label, noun and a "kept" message for the type. | PARTIAL (the function and its role are named; the returned fields are not) |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 294) | `getMachineSecretsPath` locates `<teamai home>/secrets/machine.json`, the values for every team on the machine. | `getMachineSecretsPath` (`src/secret-store.ts:145-147`) returns `path.join(getTeamaiHomeDir(), 'secrets', 'machine.json')`. | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `extractRepoUrlFromMrUrl`; none. The KB row for `import-mr.ts` (22_Module_Index_Root_B.md, line 50) lists `fetchMR`, `formatMrThreads` and `parseLearningDraft` only. | The KB does not describe `extractRepoUrlFromMrUrl`. | `extractRepoUrlFromMrUrl` (`src/import-mr.ts:178-200`) turns a GitHub, TGit or GitLab merge request URL into the repository's `.git` URL, and returns an empty string when it cannot. | NOT_IN_KB |
| 4 | 1 (component responsibility) | Searched the KB for `reconcileTeamwiki`; none. The KB names `reconcileKnowledge` as the codebase reconcile step (20_CLI_Behaviour_Knowledge_and_Dashboard.md, line 570). | The KB does not describe `reconcileTeamwiki`. | `reconcileTeamwiki` (`src/import-codebase.ts:644`) runs `reconcileKnowledge` on the wiki root and is non-blocking. | NOT_IN_KB |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 832) | `local-agent.ts` calls `reconcilePlugins` with the desired plugin list. | Callers: `src/local-agent.ts:1941` and `:2049`. No caller in any other module. | CORRECT (the only calling module is named; the second call site at `:2049` is in the same module and is not named) |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 302); 15_Additional_Modules_Design.md (line 115) | `env-commands.ts` (line 155) and `env-resolution.ts` (lines 132–133) read the team and machine stores. | Callers: `src/env-commands.ts:155` and `:209`, `src/env-resolution.ts:132`, `:133`, `:237`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `publishStaging` behaviour with an unstaged slug; none. The KB gives only the signature (06_Codebase_Knowledge_Design.md, line 57). | The KB does not say whether `publishStaging` checks that the slug was staged. | `publishStaging` (`src/import-codebase.ts:460`) has no check that the slug was staged in this run. It removes the published evidence under `evidence/code/<slug>` except `.indices` (`:600-606`), then calls `copyRegularTree` from the staged path. A missing staged tree makes `copyRegularTree` fail on `lstat` (`packages/shared/src/regular-file.ts:360-370`), after the published copy is already gone. Whether a caller can reach this with nothing staged was not traced. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 39_Module_Detail_Session_Flow_Pkg.md (line 1170) | `sharedSnapshotPath(name)` returns `~/.teamai/dashboard/reported-<name>.json`. | `sharedSnapshotPath` (`src/session-owners.ts:41-43`) joins `getMachineDashboardDir()` (`src/types.ts:2001-2002`, `<teamai home>/dashboard`) with `reported-<name>.json`. | CORRECT |
| 9 | 4 (where data is stored) | 06_Codebase_Knowledge_Design.md (lines 13, 16, 54) | `importCmd` dispatches the `--dir` import to `ImportFromRepo`, which stages evidence and publishes it under `teamwiki/evidence/code/<slug>/`. The KB does not state which teamwiki `--dir` writes to. | `importCmd` (`src/import.ts:243-273`) resolves the target with `resolveTeamwiki({ output })`: `<output>/teamwiki`, else the team repo's `teamwiki/`, never the source directory. The publish step is `publishStaging` (`src/import-codebase.ts:460`). | PARTIAL (the dispatch and the evidence destination are named; the teamwiki resolution rule is not) |
| 10 | 5 (error or failure) | Searched the KB for `parseGetConfig`; none. | The KB does not describe `parseGetConfig`. | `parseGetConfig` (`src/plugin-lifecycle.ts:324`) is `GetConfigSchema.parse`, a zod parse. Invalid input throws the zod error. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai import --from-mr` timing with 200 review threads; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 828–832) | Declined: the repository shows the teardown code, not that it ran on this member's machine. | Nothing to verify in the repository: whether a teardown ran on a given machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 4 (rows 2, 5, 6, 8)
- PARTIAL: 2 (rows 1, 9)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 3, 4, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (4 + 2) / 12 = 50.0%.

## KB gaps

- **`extractRepoUrlFromMrUrl` (row 3).** Not in the KB (`src/import-mr.ts:178-200`).
- **`reconcileTeamwiki` (row 4).** Not in the KB (`src/import-codebase.ts:644`). The KB names only `reconcileKnowledge` (20_CLI_Behaviour_Knowledge_and_Dashboard.md, line 570).
- **`publishStaging` with an unstaged slug (row 7).** The KB gives the signature only. No behaviour is recorded for a slug that was not staged (`src/import-codebase.ts:600-612`).
- **`parseGetConfig` (row 10).** Not in the KB (`src/plugin-lifecycle.ts:324`).
- **Returned fields of `entryLayout` (row 1).** The KB names the function and its callers, not what it returns (`src/namespaced-entries.ts:74-82`).
- **Teamwiki resolution for `--dir` (row 9).** The KB does not state the `<output>/teamwiki` or team-repo rule (`src/import.ts:250-251`).

## Code observation (not a KB gap, not fixed)

`publishStaging` does not check that the slug was staged in this run. It empties the published `evidence/code/<slug>` (keeping `.indices`) before it copies from the staged tree, so a missing staged tree leaves the published evidence removed and the copy fails (`src/import-codebase.ts:600-612`; `packages/shared/src/regular-file.ts:360-370`). Whether any caller can reach it with nothing staged was not traced. The teamai repo was not changed. Raise it with a maintainer only after confirming the caller path.

## Stop rule

This run is valid. It scored 50.0%, below 80%. Run 270 (75.0%) came immediately before it, so runs 270 and 271 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 272 and 273 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 270 (see the quality report), which this run did not change.
