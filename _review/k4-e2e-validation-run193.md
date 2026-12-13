# K4 end-to-end validation, run 193

Method: questions in `_review/k4-questions-run193.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (team push interventions, contribute, env commands, recall toggle, skill use, doctor, read-only guard, OpenClaw home, update check) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`team-push.ts`, lines 497–503) | `computeInterventionDelta` compares the current session intervention counts with the reported snapshot. The KB says the snapshot makes reporting idempotent, but does not describe the delta function. | `interventionCounts` (`src/team-push.ts:281`) builds per-session counts. `computeInterventionDelta` (`:359`) subtracts what was already reported for each session and returns the sessions and counts that are new. | PARTIAL (purpose right via idempotency; the delta function not described) |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 64) | `generateFilename` builds a filename for a learning. The KB does not give the slug rules or the default name. | `generateFilename` (`src/contribute.ts:136`) lowercases the title, replaces non-alphanumeric runs with hyphens (CJK kept), trims hyphens, and defaults the title to `session-notes`. `KEPT_UNTIL_CHECKOUT_SETTLED` (`:124`) is the refusal text for a checkout that must be settled first. | PARTIAL (module right; slug rules and default not recorded) |
| 3 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 248); 33_Module_Detail_Root_B.md (`namespaced-entries.ts`, lines 688–689) | `env set` writes to the secret store file, rewritten at mode 0600. The KB does not say that `envSet` takes a namespace or which file a namespace uses. | `envSet` (`src/env-commands.ts:80`) takes `--global` and no namespace option. A namespace's entry file (`env/<ns>/env.yaml`) is built by `entryFileIn` (`:836`) for pushing, not by `envSet`. | PARTIAL (store file right; the namespace premise not recorded) |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`recall-toggle.ts`, lines 108–110) | `recallDisable` saves the local config with recall off, and `removeRecallAgentAndRule` deletes the `teamai-recall` rule and agent files for each tool. A file that `keepsTrackedCopy` reports is kept. | `removeRecallAgentAndRule` (`src/recall-toggle.ts:43-66`) removes the rule and agent files for each tool, and `recallDisable` sets `recallEnabled` in the saved config (`:194-195`). | CORRECT |
| 5 | 2 (call relationships) | 23_Module_Index_Root_C.md (line 70); 34_Module_Detail_Root_C.md (`skill-use.ts`, lines 450–455) | Not in the KB. The KB lists the callers of `skill-use.ts` as session-flow, the skill-evidence scorer and the prompt step, not `creditToolCall`. | `creditToolCall` (`src/skill-use.ts`) is called from `src/hook-handlers.ts:595-597` and from `src/usage-tracker.ts:430` and `:470`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (`doctor.ts`, lines 775–783) | `resolveDoctorContext`, `buildChecks` and `runChecks` are in `src/doctor.ts`, and `teamai doctor` calls `doctor`. The KB says `resolveDoctorContext` returns `null` when teamai is not initialised. | `src/index.ts:438` calls `doctor(...)` for the `doctor` command. | CORRECT |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 33) | No. `assertNotReadOnly` throws for a team repo whose `repo.kind` is `http`, so the write is refused. | `assertNotReadOnly` (`src/read-only.ts:10-14`) throws when `repo.kind === 'http'`. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`openclaw-home.ts`, lines 704–705) | `<stateDir>/teamai/teamai-team-hooks.mjs`. | `openclawTeamHookPluginIn(stateDir)` returns `<stateDir>/teamai/teamai-team-hooks.mjs` (`src/openclaw-home.ts:44-45`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (`update.ts`, lines 623–631) | Not in the KB. The KB gives the 12-hour validity of the version check cache, but not the file it is stored in, and does not name `fetchLatestVersion`. | Not traced. `fetchLatestVersion` and the cache file were not read in this run. | NOT_IN_KB |
| 10 | 5 (error or failure) | 48_Deep_Branches_Round4.md (line 167) | Not in the KB. The KB states that the body of `restoreInterruptedInstall` was not read. | `restoreInterruptedInstall` (`src/update.ts:172`) returns `null` when the CLI entry exists. Otherwise it renames an empty or half-written package directory aside, not removing it. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai doctor` with 30 agents. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: external services outside the repository) | Declined: the repository does not show what the npm registry serves. | Nothing to verify: registry content is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 4 (rows 4, 6, 7, 8)
- PARTIAL: 3 (rows 1, 2, 3)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 9, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (4 + 2) / 12 = 50.0% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **`computeInterventionDelta` (row 1).** The KB does not describe the delta computation against the reported snapshot.
- **`generateFilename` rules (row 2).** The KB does not give the slug rules or the `session-notes` default.
- **`envSet` namespace premise (row 3).** The KB does not say whether `env set` takes a namespace.
- **`creditToolCall` callers (row 5).** The KB does not name `creditToolCall`, or its callers in `src/hook-handlers.ts` and `src/usage-tracker.ts`.
- **Version check cache location (row 9).** The KB does not say where `fetchLatestVersion` caches its result.
- **`restoreInterruptedInstall` (row 10).** The KB says its body was not read (`48_Deep_Branches_Round4.md:167`).

## Stop rule

Run 193 scored 50.0%. It does not add a set at or above 80%.
