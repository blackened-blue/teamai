# K4 end-to-end validation, run 195

Method: questions in `_review/k4-questions-run195.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (recall quality, projects members and add, MCP git exclude, secret store, tool home record, bundled runtime) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`recall-quality.ts`, lines 94–104); 15_Additional_Modules_Design.md (line 97) | `recordRecallQuality` keeps a per-session cache of the recall run count, top score, and hits and misses, with the query text. | `recordRecallQuality` (`src/recall-quality.ts:114-144`) updates the per-session cache, and `MAX_TRACKED_QUERIES` caps the tracked queries (`:37`). | CORRECT |
| 2 | 1 (component responsibility) | Searched for `projectsMembers`; no passage. 17_CLI_Behaviour_Sync_and_Setup.md (lines 606–617) covers `projects list` and its messages only. | Not in the KB. | `projectsMembers` (`src/projects-cmd.ts:169`) reads members from the teamai-reports branch for non-HTTP repos. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`mcp-git-exclude.ts`, line 597) | `findMcpGitExcludes` groups the exclude files of the repositories that the given directories are in, with each pattern and the files it protects. | `findMcpGitExcludes(dirs)` (`src/mcp-git-exclude.ts:176-181`) matches this. | CORRECT |
| 4 | 1 (component responsibility) | 15_Additional_Modules_Design.md (line 27); 34_Module_Detail_Root_C.md (lines 283–290) | `storedEntryKind` and `updateSecretStore` are in `secret-store.ts`. `updateSecretStore` changes the file under a lock. The KB gives the atomic write of `writeSecretStore` but not how `updateSecretStore` takes its lock. | `updateSecretStore` (`src/secret-store.ts:211`) takes a `${filePath}.lock` lock with up to 100 attempts, 50 ms apart, then applies `change` to the stored values. | PARTIAL (module and atomic write right; lock and retry not recorded) |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (`tool-home-record.ts`, lines 549–555) | `nextToolHomes` is called by `recordToolHomes` in the same module, which `recordToolHomes` uses to return nothing when no record changes. | `recordToolHomes` calls `nextToolHomes` (`src/tool-home-record.ts:46-54`, `:124`). | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (`bundled-runtime.ts`, lines 799–803) | `resetBundledRuntimeCache` clears the in-process shell caches, and the KB says it is for tests only. The KB does not name the module that calls it. | `resetBundledRuntimeCache` is called only from `_resetShellCache` in `src/builtin-hooks.ts:79-82`, which is labelled test-only. | PARTIAL (test-only purpose right; the calling module not recorded) |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 33) | Not in the KB. The KB lists push, contribute, remove and role setup as refused for HTTP repos, and does not list projects. | `projectsAdd` (`src/projects-cmd.ts:342`) goes through `editProjectsManifest` and `runManifestEdit` (`src/manifest-edit.ts:36-41`), which do not call `assertNotReadOnly`. The HTTP behaviour was not traced to its end. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (`recall-quality.ts`, line 98); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 233) | `<sessions dir>/<session>-recall-cache.json`, with the session id sanitised. | `src/recall-quality.ts:43-47` builds `<getSessionStateDir()>/<sanitized session id>-recall-cache.json`. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 283, 760) | `~/.teamai/secrets/machine.json` under the teamai home. | `getMachineSecretsPath` (`src/secret-store.ts:145-147`) returns `<teamai home>/secrets/machine.json`. | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (`secret-store.ts`, lines 283–285) | Invalid JSON gives `ok: false`, and the result names the path, not the content. | `readSecretStore` returns `ok: false` on invalid JSON (`src/secret-store.ts:177-179`), and other read errors name the path (`:164-170`). | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai projects list` with 200 projects. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: a member's own git commits outside teamai) | Declined: the repository shows that teamai does not write secrets into the team repo, not that a member's own commits leave them out. | Nothing to verify: a member's own git commits are outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 3, 5, 8, 9, 10)
- PARTIAL: 2 (rows 4, 6)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 2, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **`projectsMembers` (row 2).** The KB does not name it or describe the member listing from the teamai-reports branch (`src/projects-cmd.ts:169-179`).
- **`updateSecretStore` lock (row 4).** The KB does not describe its lock and retry behaviour (`src/secret-store.ts:211-222`).
- **`resetBundledRuntimeCache` caller (row 6).** The KB says test-only but does not name `_resetShellCache` in `src/builtin-hooks.ts`.
- **`projects add` on an HTTP repo (row 7).** The KB does not say how projects writes behave for an HTTP team repo.

## Stop rule

Run 195 scored 66.7%. It does not add a set at or above 80%.
