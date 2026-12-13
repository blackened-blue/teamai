# K4 E2E validation, run 160

Answers were drawn from the knowledge base only. Route: README.md routing rules, then the module index and module detail documents for each file named in the question. Questions with no coverage are declined in the summary column.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, folder-markers.ts (lines 106-114); 22_Module_Index_Root_B.md, folder-markers.ts row | FOLDER_MARKERS is the constant (twelve entries; rules maps to RULE.md, workflows to WORKFLOW.yaml). The benchmarks marker is not stated. holdsMarker does an exact string match on the directory listing, so per the KB mcp.yaml does not match MCP.yaml; case-insensitive file-system behaviour is not covered. Partial. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, type-of-service.ts (lines 150-156); 01_Shared_Utilities_Design.md, module map | It adds an optional setTypeOfService to net.Socket and wraps the prototype method. An EINVAL error is swallowed and this is returned; any other error is rethrown. A marker symbol on the prototype makes a second call return early. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, entries-under.ts (lines 85-91) | A symbolic link to a folder is listed as an entry but not entered, so the linked folder's contents are not listed. The KB does not give the reason for walking one folder at a time instead of readdirSync with recursive. Partial. | not checked | pending |
| 4 | 2 (call relationships) | 32_Module_Detail_Root_A.md, dsh-hooks.ts (lines 827-838); 21_Module_Index_Root_A.md, dsh-hooks.ts row | Partial. reconcileDshHooks returns null when the agent is excluded, DSH is not installed, or DSH_PERMISSION_MODE is danger-full-access; mountDshHooks reads the patch file under the DSH home. The KB does not give the writes after reconcileHooks, their order, the function that builds the patch row, or its id. Declined for those parts. | not checked | pending |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md, digest-failures.ts (lines 694-703); 14_Uncovered_Modules_Design.md, digest entry points and read; 38_Module_Detail_Providers_Dashboard_Maintenance.md, readScorerLabels (lines 1064-1069) | DigestFailures.read passes refresh to readScorerLabels, which defaults to true (the KB does not show the CLI path passing it explicitly). readScorerLabels refreshes the reports checkout only when the repo uses a branch worktree, with dryRun set to not refresh. | not checked | pending |
| 6 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md, dry-run-guard.ts (lines 815-825); 20_CLI_Behaviour_Knowledge_and_Dashboard.md, import flags (line 392); 19_CLI_Behaviour_Workflows_and_Scoring.md, global --dry-run note (line 78) | Partial. dryRunRefusal refuses the import sources that ask a person per item, and --from-tools (alias --from-claude) is named among them, so that case is refused. The exact return text, the effect of a missing --dir, and the case with --from-mr are not in the KB. Declined for those. | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, lookpath.ts (lines 135-144) | No path is returned. findOnPath returns null for any name that does not match SAFE_BIN_RE before it tries any directory, and '../bin/uvx' fails that check because of the slash. The KB does not name a statSync call; it places the rejection before any candidate is checked. | not checked | pending |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, dsh-hooks.ts (lines 827-838); 42_Module_Detail_Tool_Packages.md, tool-dsh (lines 568-578) | Patch file: ~/.dsh/cordis.patch.yml (DSH home .dsh; DSH_HOME moves it). The generated hook config is hooks.json under the "data home", but the KB does not give that directory relative to the home. Partial. | not checked | pending |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, tool-home.ts (lines 548-555) and tool-home-record.ts (lines 538-544); 23_Module_Index_Root_C.md, tool-home-record.ts row | The replaced home is kept in ~/.teamai/tool-homes-history.json, which the KB says is written with writeJsonAtomic (tool-home.ts:515). The current record is ~/.teamai/tool-homes.json, replaced by saveToolHomes. The KB does not name reloadToolHomesHistory or its two callers. Partial. | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md, digest-failures.ts (lines 694-703); 19_CLI_Behaviour_Workflows_and_Scoring.md, section 7 digest (lines 465-477); 14_Uncovered_Modules_Design.md, digest output | With --json --scorer, a failed plan writes {"error": ...} to stdout, the message to stderr, and the exit code is 1. Without --json, --scorer is refused with "invalid_arguments: --scorer and --proposal print with --json. Add --json.", exit 1. The KB does not describe a separate branch for an error value with a code property; the stream for the refusal is not stated. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, fs-failure.ts (lines 93-100) | canList runs fs.accessSync with R_OK and X_OK. For an existing folder that fails with EACCES, a parsed non-missing failure, it returns false. An error with no code field does not parse against FsFailureSchema, so it is rethrown. | not checked | pending |
| 12 | 6 (knowledge boundary) | 41_Module_Detail_Packages_Core.md, type-of-service.ts (lines 153-155); 01_Shared_Utilities_Design.md, type-of-service row; README.md, explicitly not covered (third-party libraries) | Declined. The KB has no undici commit or changelog entry for this guard. Its own text implies the setTypeOfService guard applies before Node 24, but it gives no Node 24 release number. | not checked | pending |

## KB gaps

- Q1: the benchmarks entry and the full FOLDER_MARKERS table (only rules and workflows are shown in the KB); holdsMarker behaviour on case-insensitive file systems.
- Q3: why entriesUnder walks folders one at a time instead of using recursive readdirSync.
- Q4: the writes after reconcileHooks and their order; the function that builds the patch row and the id it carries.
- Q5: whether the CLI digest path passes refresh explicitly or relies on the default.
- Q6: the exact return text of dryRunRefusal for import special cases; the effect of --dir; the --from-mr case.
- Q8: the directory of the generated DSH hook config under the "data home", relative to the home.
- Q9: reloadToolHomesHistory, the two files that call it, and the function that writes tool-homes-history.json.
- Q10: handling of an error value that carries a code property; the stream used by the refusal message.
- Q12: the undici guard commit or changelog entry, and the first Node 24 release that shipped setTypeOfService (third-party boundary).

## Code verification (run 160, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `FOLDER_MARKERS` is the table (`src/folder-markers.ts:16`). The `benchmarks` marker is `SUITE.yaml` (`:24`), which the answer did not state. The exact-match rule was right. |
| 2 | CORRECT | The optional `setTypeOfService` is wrapped (`packages/shared/src/type-of-service.ts:6`, `:22-26`). `EINVAL` returns `this` (`:30`), other errors are rethrown, and the `IGNORED` symbol gates repeat calls (`:11`). |
| 3 | PARTIAL | A symlink to a folder is listed and not entered (`packages/shared/src/entries-under.ts:21`). The reason for the one-folder-at-a-time walk was declined. |
| 4 | PARTIAL | The early-return conditions were stated but not verified. The patch file is `DSH_PATCH_FILE` (`src/dsh-hooks.ts:21`). The write order and the row builder were declined. |
| 5 | PARTIAL | The `refresh` default was stated. The CLI-path claim was not verified. |
| 6 | PARTIAL | `--from-tools` is a refused source per the answer. The exact return text was declined. |
| 7 | CORRECT | `SAFE_BIN_RE` rejects `../bin/uvx` before any candidate is checked (`packages/shared/src/lookpath.ts:31`, `:104`). `statSync` is only called inside `isPresent` (`:68`). |
| 8 | PARTIAL | `~/.dsh/cordis.patch.yml` is right: the home is `.dsh` and `DSH_HOME` moves it (`packages/tool-dsh/src/definitions.ts:7`, `src/dsh-hooks.ts:21`). The `hooks.json` directory was declined. |
| 9 | PARTIAL | The file is `~/.teamai/tool-homes-history.json` (`src/tool-home.ts:474`). The callers of `reloadToolHomesHistory` are `src/init.ts:429` and `src/uninstall.ts:1824`, plus `src/tool-home.ts`. The answer did not name them. |
| 10 | PARTIAL | The refusal text `invalid_arguments: --scorer and --proposal print with --json. Add --json.` matches `src/index.ts:1438`. The stdout and stderr split for the envelope was not verified. |
| 11 | CORRECT | `canList` runs `accessSync` with `R_OK | X_OK` (`packages/shared/src/fs-failure.ts:37`). A parsed non-missing failure returns false, and an error without a `code` fails the schema and is rethrown (`:41-43`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q2, Q7, Q11), PARTIAL 8/12 (Q1, Q3, Q4, Q5, Q6, Q8, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
