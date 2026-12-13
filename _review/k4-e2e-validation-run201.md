# K4 end-to-end validation, run 201

Method: questions in `_review/k4-questions-run201.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (session copy, workflow cache helpers, GitLab pagination, model aliases, git exclude owner lines, secret store, MCP exclude marker) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 04_Tool_Adapters_Design.md (lines 135–140); 19_CLI_Behaviour_Workflows_and_Scoring.md (line 436); 39_Module_Detail_Session_Flow_Pkg.md (lines 222, 226, 283) | `writeCopyOnce` writes one session copy into the target platform and never overwrites: a copy that already exists is reused. `noAdapter` refuses a platform that cannot take the read or write. | `writeCopyOnce` (`src/session-flow/agent-session.ts:304`) probes for an existing copy and returns reused when one exists. `noAdapter` (`:147`) returns the `no_adapter` failure. | CORRECT |
| 2 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md (line 187); 36_Module_Detail_Workflow_Runtime.md (line 692) | `startingAlias` returns the alias a workflow start used. The KB names `namespaceConflictOf` as an export of `cache.ts` without describing it. | `startingAlias` (`src/workflow/cache.ts:188`) returns the alias for a start, or undefined. | CORRECT |
| 3 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 103–111) | It stops when a page holds a `stopWhen` match, when the next-page header is absent, or when `maxPages` is exceeded (it throws rather than truncating). | `paginateGitLab` (`src/ci/gitlab-paginate.ts:25`) returns early on a `stopWhen` match (`:52`), returns when no next page is indicated, and throws past the page limit (`:61-64`). | CORRECT |
| 4 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 155, 161) | `isNativeModelAlias` is true for a model name in the native set: `opus`, `sonnet`, `haiku`, `fable`, `inherit`, `default`, `auto` and `lite`. | `isNativeModelAlias` (`src/models/aliases.ts:72`) returns membership in `NATIVE_MODEL_ALIASES`. | CORRECT |
| 5 | 2 (call relationships) | Searched for `withOwnerLines`; no passage in the KB. The KB covers `git-exclude-delivered.ts` and `mcp-git-exclude.ts` without naming this helper. | Not in the KB. | `withOwnerLines` (`src/git-exclude.ts:189`) is called by `src/git-exclude-delivered.ts:182`, and inside `src/git-exclude.ts` at `:945` and `:965`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 285) | Not in the KB for the callers. The KB describes the lock and the change function of `updateSecretStore`. | `updateSecretStore` is called from `src/env-commands.ts:173` (set) and `:221` (unset). | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 111) | No. `writeSecretStore` writes with mode `0600`, readable by this user only. The KB states the secrets are not encrypted. | `writeSecretStore` (`src/secret-store.ts:196-198`) passes `mode: 0o600` to `writeJsonAtomic`, which creates the temp file with that mode (`src/utils/fs.ts:290-292`). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 761) | The machine secrets file under `~/.teamai/secrets`. The KB gives the directory and does not name the file. | `getMachineSecretsPath` (`src/secret-store.ts:145`) returns `<teamai home>/secrets/machine.json`. | PARTIAL (directory right; the file name `machine.json` not recorded) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 597) | Not in the KB for the marker text. The KB says `mcp-git-exclude.ts` re-exports `MCP_EXCLUDE_START` and `MCP_EXCLUDE_END` from `git-exclude.ts`, but not where the marker sits. | `MCP_EXCLUDE_START` (`src/git-exclude.ts:45`) is a comment line in the git exclude file, `# [teamai:mcp-exclude:start] project MCP configs holding resolved ${VAR} values`. | NOT_IN_KB |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 283–285) | `readSecretStore` returns `ok: false` for invalid JSON, and does not throw. | `readSecretStore` (`src/secret-store.ts:155`) returns `{ ok: false, reason }` with the path and the fix when `JSON.parse` fails (`:177-179`). | CORRECT |
| 11 | 6 (knowledge boundary) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 95–111) | Declined on timing: the KB records no speed. It does record that more than `maxPages` throws, so 50,000 merge requests at 100 per page would throw at the caller's page limit. | Nothing to verify for timing: the README excludes performance figures. The page-limit throw is at `src/ci/gitlab-paginate.ts:61-64`. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 15_Additional_Modules_Design.md (lines 111–115) | Declined: the repository shows that the store is user-only and that teamai reads it, but not what an AI tool reads. | Nothing to verify in the repository: an AI tool's reads are outside it. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 2, 3, 4, 7, 10)
- PARTIAL: 1 (row 8)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 6, 9)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Callers of `withOwnerLines` (row 5).** Not in the KB (`src/git-exclude.ts:189`).
- **Callers of `updateSecretStore` (row 6).** Not in the KB (`src/secret-store.ts:211`; callers `src/env-commands.ts:173`, `:221`).
- **MCP exclude marker (row 9).** The KB does not give the marker text or where it sits in the git exclude file (`src/git-exclude.ts:45-46`).
- **Machine secrets file name (row 8).** The KB does not name `machine.json` (`src/secret-store.ts:145`).

## Stop rule

Run 201 scored 66.7%. It does not add a set at or above 80%.
