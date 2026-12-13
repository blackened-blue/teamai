# K4 end-to-end validation, run 280

Purpose: a fresh confirmation round after run 279 (58.3%). Runs 279 and 280 are not a pair. Run 280 starts a new pair candidate only if run 281 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(280)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run280.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. All eight chosen files produced at least one question: `hook-command.ts` (row 1), `mcp-reconcile.ts` (row 2), `team-ref.ts` (row 3), `env-reserved.ts` (rows 4, 7), `clone.ts` (row 5), `mcp-resolved-files.ts` (rows 6, 8), `secret-store.ts` (row 9) and `roles.ts` (row 10).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 38); 33_Module_Detail_Root_B.md (line 269) | `runHookCommand` runs one team hook command through a shell in the session directory, writing stdin to it and applying a timeout. | `runHookCommand` (`src/hook-command.ts:21`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 645) | `teamMcpRefusal` refuses an MCP server that the team's sharing settings do not allow: a stdio command not in `allowedCommands`, or a URL host not in `allowedHosts`. | `teamMcpRefusal` (`src/mcp-reconcile.ts:309-311`) applies `policyViolation` to the sharing settings. | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 546, 859, 867) | `resolveTeamRef` resolves a team ref: it runs git to list the remote refs, check the ref, and confirm `teamai.yaml` exists at that commit. | `resolveTeamRef` (`src/team-ref.ts:37-38`) runs `for-each-ref`, and the rest of its git calls, through `createGit`. | CORRECT |
| 4 | 1 (component responsibility) | Searched the KB for `reservedTeamEnvKeys`; none. The KB describes `isReservedTeamEnvKey` and the reserved names only (15_Additional_Modules_Design.md, lines 123–124). | The KB does not describe `reservedTeamEnvKeys`. | `reservedTeamEnvKeys` (`src/env-reserved.ts:33-35`) returns the unique keys among the input that `isReservedTeamEnvKey` accepts. | NOT_IN_KB |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 365) | `shallowFetch` is used by `import-repo.ts`. | Caller: `src/import-repo.ts:339`. No other caller. | CORRECT (the KB line is an import reference at `:6`, not the call site; the module is correct) |
| 6 | 2 (call relationships) | Searched the KB for `untrackResolvedMcpFiles`; none. | The KB does not describe `untrackResolvedMcpFiles` or its callers. | Caller: `src/mcp-reconcile.ts:3887`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 124); 32_Module_Detail_Root_A.md (line 940) | Yes. The check is case-insensitive, so a lowercase name such as `home` is reserved when its upper-case form matches a reserved name. | `isReservedTeamEnvKey` (`src/env-reserved.ts:25-31`) compares the upper-cased key with each reserved name. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 669) | `resolvedMcpFilesPath` points at `managed-mcp-files.json` beside the managed MCP manifest, for project scope with a project root. It returns null otherwise. | `resolvedMcpFilesPath` (`src/mcp-resolved-files.ts:63-67`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 803); 15_Additional_Modules_Design.md (line 108) | `getTeamSecretsPath` stores the team's secret values in a file under the teamai home, named by a hash of the team repo identity. | `getTeamSecretsPath` (`src/secret-store.ts:63-69`), keyed by the repo's identity. | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 227); 52_Deep_Branches_Round8.md (line 192) | `loadRolesManifest` throws `RolesManifestNotFoundError` when `manifest/roles.yaml` is absent. | `loadRolesManifest` (`src/roles.ts:145-153`) throws that error when the file is absent. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai pull` timing with 300 roles; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 269) | Declined: the KB and the repository show the clone code, not that a clone finished on this member's network. | Nothing to verify in the repository: a network result is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 5, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 4, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **`reservedTeamEnvKeys` (row 4).** Not in the KB (`src/env-reserved.ts:33-35`).
- **`untrackResolvedMcpFiles` and its caller (row 6).** Not in the KB (`src/mcp-resolved-files.ts:147`; caller `src/mcp-reconcile.ts:3887`).
- **Callers of `shallowFetch` (row 5, precision).** The KB lists `import-repo.ts:6`, which is an import line. The call is at `src/import-repo.ts:339`. The module is named correctly, but the KB does not give the call site.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 279 (58.3%) came immediately before it, so runs 279 and 280 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. Run 280 is the first run at or above 80% since run 272 that could start a pair. The pair is runs 280 and 281: it forms only if run 281 is also at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 279 (see the quality report), which this run did not change.
