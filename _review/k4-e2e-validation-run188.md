# K4 end-to-end validation, run 188

Method: questions in `_review/k4-questions-run188.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only: the README routing was followed to the documents cited in each row, and the answers were fixed before any source file was opened. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (git hooks, post-pull, checkout roles, Copilot claims, Codex trust, folder markers, machine id, projects manifest) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`git-hook.ts`, line 189) | `src/git-hook.ts`. `gitHookStatus` reports `not-a-repository` and `disabled`. The KB does not give the reason for a hook that was never configured. | `gitHookStatus` returns `not-configured` for an unconfigured hook (`src/git-hook.ts:150`, `:153`). `describeMissingGitHook` builds the fix text (`:177`). | PARTIAL (module right; the unconfigured reason is not recorded) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`post-pull.ts`, line 772) | `src/post-pull.ts`. `POST_PULL_BUDGET_SEC` (90 s) is the wait for the script, and `COLD_PULL_WORST_CASE_MS` (25 s) is the cold-pull allowance. The KB does not name the function that reads them. | `POST_PULL_BUDGET_SEC` is used at `src/post-pull.ts:108` and `src/team-scripts.ts:150`. `COLD_PULL_WORST_CASE_MS` has no source reader; it is used only in `src/__tests__/post-pull.test.ts:82`. | PARTIAL (the constant's reader is not recorded; the second constant has no source reader) |
| 3 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (line 102); 33_Module_Detail_Root_B.md | The roles of `checkout-roles.json` are recorded per copy, written by `recordCheckoutRole`. The KB does not say which folder the file sits in. | `src/checkout-roles.ts:2-3` says the file is `checkout-roles.json` "in the data home that governs it". The module file names the record only. | PARTIAL (file name right; folder not recorded) |
| 4 | 1 (component responsibility) | 10_Hooks_Design.md (line 16, line 63) | `claimCopilotHookEvent` lets only one copy of a built-in Copilot hook run each event, so a hook runs once across user and project hooks. | `claimCopilotHookEvent` returns true when this copy claimed the event or when no claim could be made (`src/copilot-hook-claim.ts`, the function below the cleanup). The fail-open case is not in the KB answer, but the main purpose is. | CORRECT |
| 5 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (lines 211, 218) | The KB names `codexProjectTrust`, which is read-only. `readGateVerdict` in `src/read-gates.ts` calls it. The KB does not name the function that builds the fix text. | `codexTrustFix` builds the text (`src/codex-project-trust.ts:65`) and is called from `src/read-gates.ts:85` inside `readGateVerdict`. | PARTIAL (caller right; fix function not named) |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 109, 114); 33 `namespaced-entries.ts` section | `push.ts` (folder-root scan, `push.ts:2292`) and `namespaced-entries.ts` (through `holdsFolderMarker`, `:133-137`). | `holdsMarker` is imported by `src/push.ts`, `src/namespaced-entries.ts`, `src/review-branch.ts`, `src/resources/workflows.ts`, `src/resources/repo-resource.ts`, `src/resources/resolver.ts`, `src/resources/agents.ts`, `src/scorers/settings.ts` and `src/scorers/cache.ts`, among others. The answer lists two of them. | PARTIAL (two of the importers; the list is not complete in the KB) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (`git-hook.ts`, lines 186–199 region) | No. `scriptsToWrite` refuses with `other-hook` for a symlink, a non-executable file, or a file that is not a shell script. | `scriptsToWrite` (`src/git-hook.ts:259-284`) returns `blocked: 'other-hook'` in exactly those three cases, and `hooks-path` when `core.hooksPath` is set. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`machine-id.ts`, line 555) | In process memory only, cached for the process. The ID comes from the platform reader (`IOPlatformUUID` on macOS, `MachineGuid` on Windows), falling back to the hostname. No file. | `src/machine-id.ts` contains no `writeFile`, `appendFile`, `writeFileSync` or `mkdir` call. The platform and fallback reads match the KB. | CORRECT |
| 9 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md (line 638); 22_Module_Index_Root_B.md (line 97) | `saveProjectsManifest` (`src/projects.ts:174`) writes `manifest/projects.yaml`. | `saveProjectsManifest` writes `path.join(repoPath, 'manifest', 'projects.yaml')` (`src/projects.ts:174-182`). | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (`projects.ts`, lines 791–795) | It throws, naming the first structural problem: a non-object, a `projects` value that is not an array, a project that is not an object, invalid `resources`, or a duplicate id. | `loadProjectsManifest` (`src/projects.ts:146`) throws on unreadable or empty content and on YAML that does not parse (`Invalid projects manifest YAML`), and passes parsed content to `checkProjectsManifest`. The YAML-parse case is not in the KB. | PARTIAL (structural case right; YAML-parse case and the absent-file `null` return not recorded) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `git commit` with the hook installed. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 14_Uncovered_Modules_Design.md (line 211); README.md (runtime behaviour not verified) | Declined: the repository shows that teamai checks trust and reads it, not that Codex itself refuses an untrusted project. | Nothing to verify: Codex's own behaviour is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 4 (rows 4, 7, 8, 9)
- PARTIAL: 6 (rows 1, 2, 3, 5, 6, 10)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (4 + 2) / 12 = 50.0% (target ≥ 80%: NOT met). Partial rows do not count, as in earlier runs.

## KB gaps

- **Unconfigured git hook reason (row 1).** The KB does not record `not-configured` from `gitHookStatus` (`src/git-hook.ts:150`, `:153`).
- **Post-pull constant readers (row 2).** The KB does not name the reader of `POST_PULL_BUDGET_SEC` (`src/post-pull.ts:108`, `src/team-scripts.ts:150`). `COLD_PULL_WORST_CASE_MS` has no source reader, which the KB does not say.
- **Checkout-roles folder (row 3).** The data-home folder that holds `checkout-roles.json` is not named.
- **Codex fix text (row 5).** `codexTrustFix` (`src/codex-project-trust.ts:65`) is not in the KB.
- **Folder-marker importers (row 6).** The KB lists two of about ten importers of `holdsMarker`.
- **Projects manifest YAML errors (row 10).** The KB does not record the YAML-parse error or the absent-file `null` return of `loadProjectsManifest`.

## Stop rule

Run 188 scored 50.0%. It does not add a set at or above 80%.
