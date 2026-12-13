# K4 end-to-end validation, run 192

Method: questions in `_review/k4-questions-run192.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (session owners, usage stats, namespaced entries, built-in agents, bridged team hooks, agent skills, tool homes, source installs, org import) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`session-owners.ts`, lines 338–347) | `readSnapshotsIn` reads the scope's three snapshot files: `interventions`, `prompt-tokens` and `daily-sessions`. The KB does not describe the fallback to the machine dashboard directory when no data home is given. | `readSnapshotsIn` (`src/session-owners.ts:122-126`) reads the three names from the scope's data home, or from the machine dashboard directory when `dataHome` is undefined. | PARTIAL (files right; the no-data-home fallback not recorded) |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`stats.ts`, line 475); 18_CLI_Behaviour_Machine_and_Hooks.md (line 501) | `aggregateUsage` folds usage events into per-skill stats: a count of uses and the last use. | `aggregateUsage` (`src/stats.ts:24-36`) keeps a count per skill and the latest timestamp. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`namespaced-entries.ts`, lines 688–689) | For a team entry (no namespace), `entryFilePath` gives `<type>/<type>.yaml`, for example `env/env.yaml`. A namespaced file is `<type>/<ns>/<type>.yaml`. | `entryFilePath` (`src/namespaced-entries.ts:90-94`) returns `${dir}/${file}` when the namespace is null, and `${dir}/${namespace}/${file}` otherwise. | CORRECT |
| 4 | 1 (component responsibility) | 02_Default_Resources_Design.md (lines 55, 136); 32_Module_Detail_Root_A.md (line 235) | `deployBuiltinAgents` writes the built-in agent files, including `teamai-recall.md`, rendered for each tool. | `deployBuiltinAgents` (`src/builtin-agents.ts:226`) loops over the install's tools, skips a tool whose gates are not met, and renders each agent by the tool's format. | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (`bridged-team-hooks.ts`, lines 218–232) | `runBridgedTeamHooks` is called by the `--team-hooks` command in `src/index.ts` and by the agy branch of `src/hook-dispatch-cli.ts`. | Callers are `src/index.ts:1504` and `src/hook-dispatch-cli.ts:692`. | CORRECT |
| 6 | 2 (call relationships) | Searched for `collectTeamRepoSkills` and `team-push`; no passage names the importer. 21_Module_Index_Root_A.md (line 28) and 32_Module_Detail_Root_A.md (lines 116–121) cover `agent-skills.ts` without naming it. | Not in the KB. | `collectTeamRepoSkills` (`src/agent-skills.ts:96`) is imported by `src/team-push.ts:8` and called at `:148`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (`tool-home.ts`, lines 556–561) | Not in the KB. The KB covers the record files and the lock, not whether a tool outside teamai's list is refused. | Not traced. `toolHome` takes a `ToolId` (`src/tool-home.ts:282`), but the record writer `recordToolHomes` (`src/tool-home-record.ts`) was not read for unknown tools. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (`bridged-team-hooks.ts`, line 226) | Under the teamai home, in the `team-hooks` directory, one `<tool>.json` file per tool. | `bridgedTeamHookDir` returns `path.join(getTeamaiHomeDir(), 'team-hooks')` (`src/bridged-team-hooks.ts:96-98`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (`source.ts`, lines 462, 464) | `~/.teamai/sources/<name>/installations/<sha256 id>.json`. | `getSourceManifestPath` (`src/source.ts:149-155`) hashes the base dir and repo path. `getSourceDir` (`:97-100`) returns `~/.teamai/sources/<name>`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (`import-org.ts`, lines 396–400) | `importFromOrg` rethrows a failed `listOrgRepos` call as `listOrgRepos failed: ...`, and throws when the provider has no `listOrgRepos`. | `src/import-org.ts:166-169` (no `listOrgRepos`) and `:178-179` (rethrow with the `listOrgRepos failed` prefix). | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai stats` over a year of data. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: the repository holds no billing data) | Declined: the repository counts tokens from session files, not the provider's billed usage. | Nothing to verify: billed usage is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 5, 8, 9, 10)
- PARTIAL: 1 (row 1)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **`readSnapshotsIn` fallback (row 1).** The KB does not say that a missing data home reads the machine dashboard directory (`src/session-owners.ts:124`).
- **`collectTeamRepoSkills` importer (row 6).** No passage names `collectTeamRepoSkills`, or its import by `src/team-push.ts:8`.
- **Unknown tool home (row 7).** The KB does not say whether `teamai` refuses a tool it does not know when a member records a home. The record writer was not traced in this run.

## Stop rule

Run 192 scored 75.0%. It does not add a set at or above 80%.
