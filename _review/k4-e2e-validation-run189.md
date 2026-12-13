# K4 end-to-end validation, run 189

Method: questions in `_review/k4-questions-run189.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (hook fast path, install prefix, Cursor user rules, plugin lifecycle, agent version, dry-run guard, migration, MCP resolved files, MR hints, driver identity) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`hook-fast-path.ts`, line 287); 10_Hooks_Design.md (line 55) | `src/hook-fast-path.ts`. `argvVerdict` accepts only the exact installed commands for the fast path; any other flag goes to the full dispatch. The KB lists `childPayload` but does not say what it builds. | `argvVerdict` accepts only `hook-dispatch post-tool-use` and `prompt-submit` forms and sends every other flag to the full dispatch (`src/hook-fast-path.ts:84-95`). `childPayload` builds the child payload and the session ID (`:123`). | PARTIAL (`argvVerdict` right; `childPayload` purpose not recorded) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`install-prefix.ts`, lines 450–452) | `prefixFromEntryPath` returns the prefix before the last `node_modules` segment, and `null` when there is none or the segment is at the start. It is accepted only when the package exists in that layout. | `src/install-prefix.ts:14-40`: `null` when the marker is missing or at index 0, a `lib` parent counts as a global layout, and `null` unless `<prefix>/lib/node_modules/<pkg>` or the flat layout exists. | CORRECT |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (`cursor-user-rules.ts`, lines 561–567) | `cursorUserRulesText` joins the instruction hook text and the team rules, and returns `null` when both are empty. | `src/cursor-user-rules.ts:50-54`: the two parts are joined with a blank line, and `null` is returned when there are none. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`plugin-lifecycle.ts`, lines 766–771) | `reconcilePlugins` reads local state, installs and runs a plugin that is not ready unless its last attempt is in cooldown, and updates a ready plugin when its version or command fingerprint changes. The KB does not describe `substituteVars`. | `reconcilePlugins` matches the KB. `substituteVars` replaces `${key}` with `vars[key]` and leaves unknown keys (`src/plugin-lifecycle.ts:327-331`). | PARTIAL (`reconcilePlugins` right; `substituteVars` not recorded) |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (`agent-version.ts`, lines 128–140) | `clearVersionCache` empties the map and is labelled for testing. The KB does not name a caller of it. | `clearVersionCache` (`src/agent-version.ts:84`) is called only from test files (`agent-version.test.ts`, `agent-observation.test.ts`). | PARTIAL (purpose right; the callers were not recorded in the answer) |
| 6 | 2 (call relationships) | 13_CLI_Core_Design.md (line 93) | `dryRunRefusal` in `src/dry-run-guard.ts`, called from `src/index.ts:157-158`. | `src/index.ts:17` imports `dryRunRefusal`; `:156` calls it and `:157` exits with code 1 on a refusal. The KB line range is within one line of the call. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (`migrate.ts`, lines 651–656) | No. `planMigration` returns `null` for a non-project scope, for no legacy entries, and for no legacy config, so `maybeMigrate` does nothing. | `src/migrate.ts:249` (scope), `:261` (no legacy entries), `:282` (no legacy config, where `config.yaml` is the un-migrated signal). | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`mcp-resolved-files.ts`, lines 620–625) | `resolvedMcpFilesPath` returns `managed-mcp-files.json` beside the managed MCP manifest, and `null` outside project scope. `local-agent.ts` includes it in its MCP file list. The KB does not name the module that reads the record. | `resolvedMcpFilesPath` (`src/mcp-resolved-files.ts:63-67`) matches the KB. The reader is `readResolvedMcpFiles`, called from `src/mcp-reconcile.ts` (lines 786, 2171, 2252, 2555). | PARTIAL (location right; the actual reader is not recorded) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 291) | The pending hint is kept in the session MR-hint file. The KB does not give the path or the writer. | `stashMrHint` (`src/mr-hint.ts:603`) writes the hint with `writeJsonAtomic` to `pendingPath(sessionId)` when a hint exists. | PARTIAL (the file is named; the writer and path are not recorded) |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (`driver-identity.ts`, lines 788–793) | `driverIdentity` uses `'unknown'` for the host name when it cannot be read, and resolves the workspace path. | `src/driver-identity.ts:9-18`: `os.hostname()` in a `try`, `'unknown'` in the `catch`, and `path.resolve(workspace)`. | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai migrate` on 500 projects. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: runtime behaviour not verified by running the CLI) | Declined: the repository shows what teamai writes for Cursor, not that Cursor loads it. | Nothing to verify: Cursor's own loading is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 2, 3, 6, 7, 10)
- PARTIAL: 5 (rows 1, 4, 5, 8, 9)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3% (target ≥ 80%: NOT met). Partial rows do not count, as in earlier runs.

## KB gaps

- **`childPayload` (row 1).** The KB does not say what the child payload contains.
- **`substituteVars` (row 4).** The KB does not describe the placeholder replacement, or its handling of unknown keys.
- **`clearVersionCache` callers (row 5).** The KB gives the purpose but not the test callers.
- **MCP resolved-file reader (row 8).** The KB does not name `readResolvedMcpFiles` or its callers in `src/mcp-reconcile.ts`.
- **MR hint stash (row 9).** The KB does not record `stashMrHint`, its path or its write condition.

## Stop rule

Run 189 scored 58.3%. It does not add a set at or above 80%.
