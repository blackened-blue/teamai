# K4 E2E validation, run 131

Answers use the knowledge base only (README routing, baseline `56fabd9e`). No source repository was read. Code verification and results are left for the reviewer.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C; 34_Module_Detail_Root_C §scope-selection.ts; 19_CLI_Behaviour_Workflows_and_Scoring (line 256); 17_CLI_Behaviour_Sync_and_Setup (line 571) | It sets `lastPullRev` to null in the scope's state after saving the config (project scope with a projectRoot uses saveLocalConfigForScope, others saveLocalConfig); it runs no pull and no team repo write is listed; a failure in the reset is ignored, but a failed state read is not described. | not checked | pending |
| 2 | 1 (component responsibility) | 01_Shared_Utilities_Design (log surface, debug-log diagram at line 114); 41_Module_Detail_Packages_Core §log.ts | `log.persist` writes a WARN line to debug.log only; `log.warn` prints to the console (stdout, or stderr in stderr mode) and writes no file; `log.debug` always writes to debug.log and prints to the console only with --verbose and not silent, so with --verbose off it prints nothing. | not checked | pending |
| 3 | 1 (component responsibility) | 16_CLI_Command_Reference (tags list row); 17_CLI_Behaviour_Sync_and_Setup §11.1 and §11.3 | Declined: the knowledge base has no untagged-skill count, function or resolver for `tags list`. It records only that the read path uses resolveTagsScope with dryRun (src/tags.ts:57) and that an unreadable tags.yaml prints an error and exits 1. | not checked | pending |
| 4 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks §mcp list, inject, remove (lines 581 to 586) | Order in src/mcp-cmd.ts: reconcileMcpForConfig with removeAll (193-196), then release of clean git exclude blocks (199), then the header and changes (201), then "MCP removal incomplete" and exit 1 (205-206); so the release comes before the failure line, but the record does not say whether it is skipped on failure or give the text for unparsed configs. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup §11.2 (lines 658-667) and §11.3 scope (line 671) | Persists via saveTagsScopeConfig (src/tags.ts:33-38, called at 156), then sets lastPullRev to null (src/tags.ts:44) so the next pull is full; no call to teamai pull is recorded, and no scope resolver is named for subscribe (resolveTagsScope is documented for read and admin commands). | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup §11.3 (lines 669-675) | It prints `Type must be "skills" or "rules"` as a console error and exits 1 at src/index.ts:638; the check sits before the admin function, so tagsAdd is not reached (inferred from the placement; the record does not state it outright). | not checked | pending |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks §mcp inject (line 578); 33_Module_Detail_Root_B §mcp-reconcile (line 597); 16_CLI_Command_Reference (line 229) | Yes, with --force it overwrites the hand-written entry (mcp-reconcile.ts:3996, 4924); without it the entry is skipped with "a server with this name already exists and is not managed by teamai" (151, 3947-3952); ownership is tied to the managed-MCP manifest claims (33, line 597), but the exact condition that --force switches off is not named. | not checked | pending |
| 8 | 4 (where data is stored) | 15_Additional_Modules_Design §3 (line 151); 18_CLI_Behaviour_Machine_and_Hooks (line 586) | The lock file is `~/.teamai/.mcp-lock`; `--dry-run` takes no lock (reconcileMcpForConfig takes withMcpLock only when not a dry run; src/mcp-reconcile.ts:2962). | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks (line 585); 14_Uncovered_Modules_Design (line 313); 33_Module_Detail_Root_B (line 619) | The records are `<data home>/managed-mcp.json` and `<data home>/workspaces/<id>/managed-mcp.json` (user scope uses `~/.teamai/managed-mcp.json`); the record does not use the term "local scope" and does not say which file is the local-scope one, so only the workspace path is identified. | not checked | pending |
| 10 | 5 (error or failure) | 15_Additional_Modules_Design §3 (line 151); 18_CLI_Behaviour_Machine_and_Hooks (lines 577-580); 13_CLI_Core_Design (BR-06, line 96) | The member sees `Timed out waiting to sync MCP configs (<lock>).`, with exit code 1; the stream is not named for this throw, and the general rule is one stderr line for a command error; the wait is 50 attempts 100 ms apart (about 5 s). | not checked | pending |
| 11 | 5 (error or failure) | 17_CLI_Behaviour_Sync_and_Setup §11.3 (lines 675-676) and §11.1 (line 654) | Not covered for the add path: the record gives "could not be read, so it was left unchanged" and exit 1 only for a file that exists but does not parse, and "contains no tags" only on the read path (src/tags.ts:78); whether a zero-byte file counts as unreadable or empty for `tags add` is not stated. | not checked | pending |
| 12 | 6 (knowledge boundary) | README, "Explicitly not covered" (performance, load and latency figures); 18_CLI_Behaviour_Machine_and_Hooks §mcp list | Declined: the knowledge base holds no latency or timing figures for `teamai mcp list`; benchmarks are described, not measured. | not checked | pending |

## KB gaps

- **Untagged count in `tags list`** (Q3): no function, resolver or output line for untagged skills is recorded; the list is covered only through its read path.
- **`tags add` on a zero-byte tags.yaml** (Q11): the record does not say whether an empty file is treated as unreadable or as empty on the write path.
- **`tags subscribe` scope and pull** (Q5): the scope resolver for subscribe and an explicit statement that it runs no pull are missing.
- **Exact `--force` condition in mcp-reconcile.ts** (Q7): the record gives the skip and overwrite lines (151, 3947-3952, 3996, 4924) but not the guard that --force switches off.
- **"Local scope" for MCP manifest records** (Q9): the term is not defined; only user scope and `<data home>/workspaces/<id>/` are documented, and the workspace id source is not given.
- **`mcp remove` with unparsed configs** (Q4): the reason text for `MCP removal incomplete` and whether the exclude release is skipped on failure are missing.
- **Stream and text for the MCP lock timeout** (Q10): the stream is inferred from the general error rule; the lock path substitution is not shown in the source line cited.
- **Timing and performance** (Q12): no measured figures exist by design; this stays a boundary gap.

## Code verification (run 131, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `saveScopeSelection` resets `lastPullRev` to null after saving (`src/scope-selection.ts:20-26`). It runs no pull. |
| 2 | CORRECT | `log.persist` writes WARN to the debug file only, `log.warn` prints, and `log.debug` prints only under verbose and not silent (`packages/shared/src/log.ts:67-93`). |
| 3 | NOT_IN_KB | Declined. The untagged-count function in `src/tags.ts` is not in the KB. |
| 4 | PARTIAL | The release-before-failure order was stated. The skipped-on-failure case and the unparsed-config text were not given. |
| 5 | PARTIAL | `saveTagsScopeConfig` persists the scope (`src/tags.ts:33-38`). The `lastPullRev` reset and scope resolver were not verified. |
| 6 | CORRECT | `Type must be "skills" or "rules"` is printed with exit 1 before `tagsAdd` (`src/index.ts:638`). |
| 7 | PARTIAL | The skip and overwrite lines were named. The guard that `--force` turns off was not identified. |
| 8 | CORRECT | The lock is `~/.teamai/.mcp-lock` (`src/mcp-reconcile.ts:2967`), and a dry run skips `withMcpLock` (`:2960-2962`). |
| 9 | PARTIAL | The user and workspace paths were named. The local-scope file was not identified. |
| 10 | PARTIAL | The message `Timed out waiting to sync MCP configs (<lock>). Try the command again.` is right (`src/mcp-reconcile.ts:2970`). The stream and exit code were not stated. |
| 11 | PARTIAL | The zero-byte case on the add path was flagged as unclear. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q2, Q6, Q8), PARTIAL 6/12 (Q4, Q5, Q7, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q3), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
