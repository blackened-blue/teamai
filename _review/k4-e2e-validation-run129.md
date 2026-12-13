# K4 E2E validation, run 129

Source questions: `_review/k4-questions-run129.md` (12 questions).
Method: knowledge base only. Started at `README.md`, followed its routing rules, and read only the documents the routing pointed to. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `10_Hooks_Design.md`, Configuration CF-06; `34_Module_Detail_Root_C.md`, `update-policy.ts` | Budget is `UPDATE_BUDGET_MS`, computed in `src/update-policy.ts:10` as VERSION_CHECK 5 s + INSTALL 60 s + HOOK_REFRESH 15 s + 10 s margin, which is 90 s (sum is derived from KB values). | not checked | pending |
| 2 | 1 (component responsibility) | `17_CLI_Behaviour_Sync_and_Setup.md`, sections 5.4 and 11 (open items); `34_Module_Detail_Root_C.md`, `status.ts` | Declined: the KB does not name the orphan-verdict function or its evidence; the flags for stale or orphan partitions were recorded as not traced. | not checked | pending |
| 3 | 1 (component responsibility) | `23_Module_Index_Root_C.md`, row `update-policy.ts`; `34_Module_Detail_Root_C.md`, `update-policy.ts` (Callers) | Partly declined: `withUpdatePolicy` is listed as an export, but its behaviour (removing `updatePolicy`) and non-test callers are not recorded; the callers line lists only module imports. | not checked | pending |
| 4 | 2 (call relationships) | `34_Module_Detail_Root_C.md`, `update-policy.ts` (Policy); `18_CLI_Behaviour_Machine_and_Hooks.md`, `teamai update` | Partly declined: the KB gives the resolver order (local `updatePolicy` first, then team `autoUpdate`) but does not name the two config loaders that run before it or the local-config fallback. | not checked | pending |
| 5 | 2 (call relationships) | `34_Module_Detail_Root_C.md`, `update.ts` (Registry) | Registry comes from `resolveRegistryForPackage` (`src/update.ts:61-65`, `@tencent/` scope to tnpm, else public npm, `TEAMAI_NPM_REGISTRY` overrides); the KB does not record which function calls it or who calls `checkForUpdate` without a registry argument. | not checked | pending |
| 6 | 3 (allowed or refused) | `34_Module_Detail_Root_C.md`, `update-policy.ts` (Policy) | No, per the KB: local `updatePolicy` is read first, so a member's `auto` is not overridden by team `autoUpdate: false` (`false` gives `skip` only in the team-value branch). This is an inference from the stated order, not a traced branch. | not checked | pending |
| 7 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md`, section 5.3; `13_CLI_Core_Design.md`, BR-01 and CF-04 | Status cannot migrate config: it loads config with `dryRun: true` (`src/status.ts:70`, comment 62-68), and `status` is not a migration-trigger command (only `init`, `pull`, `push` and queueing commands). The KB does not mention a "pre-#546" partition, so that part is declined. | not checked | pending |
| 8 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md`, Writes for push and pull; `34_Module_Detail_Root_C.md`, "Verified names" (`getDataHome`) | Last push and last pull live in `state.json` under the data home (project scope: `<projectRoot>/.teamai` unless `dataHome` is set); the KB cites the path at `src/types.ts:4014-4016` but does not name the path-building function or which field status prints as "last pull". Partial. | not checked | pending |
| 9 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md`, sections 5.4 and 11; `34_Module_Detail_Root_C.md`, `status.ts` (Reads) | `status --all` enumerates partitions under `~/.teamai/projects`; each partition is read through the `config.yaml` file inside its directory (`src/status.ts:271`). The KB does not state the identification rule, and the enumeration and stale/orphan logic were not traced. Partial. | not checked | pending |
| 10 | 5 (error or failure) | `34_Module_Detail_Root_C.md`, `update.ts` (Failure) and `update-policy.ts` (Timeouts); `18_CLI_Behaviour_Machine_and_Hooks.md`, `teamai update` | Declined for the exact result: the KB gives the 5 s version-check timeout and the cache source set (`registry`, `cache`, `last-check`, `unknown`, `src/update.ts:1027`), but does not say which source is returned with no valid cache, nor the text of the unreachable path (only outcome `unreachable`, exit 0). | not checked | pending |
| 11 | 5 (error or failure) | `17_CLI_Behaviour_Sync_and_Setup.md`, sections 5.1 and 5.2 | Per the KB, a git-status failure prints the warning `Could not check git status: ...` (`src/status.ts:106`) and is not in the exit-1 list (only not-initialized or unreadable config), so the command should exit 0; the later sections (Sync state, auto-report, Team resources, Local resources, `--all`) follow in the output order. The exit code for this path is not stated explicitly. Partial. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, Cognitive boundary (not covered); `01_Shared_Utilities_Design.md`, spawn helpers | Declined: Node.js `child_process` defaults are outside this KB; the only related record is teamai's own `createGitWithBlockTimeout()` killing the git process tree (`git.ts:308`), which does not answer the question. Refer to the Node.js documentation. | not checked | pending |

## KB gaps

- The two config loaders that run before `resolveEffectiveUpdatePolicy`, and the local-config fallback (Q4). The update flow is not described in a routed document.
- Callers of `checkForUpdate` and whether it calls `resolveRegistryForPackage` when no registry is passed (Q5).
- Behaviour and non-test callers of `withUpdatePolicy` (Q3). Only its export name is recorded.
- The orphan and stale verdict for `status --all`, and the function that decides it (Q2, Q9). The KB lists this as an open item (17, section 11).
- The identification rule for a project data partition (Q9).
- The name of the function that builds the `state.json` path, and which field `status` prints as "last pull" (Q8).
- "Pre-#546" partition adoption: the KB does not mention issue #546 (Q7).
- The source value and the message when the version check has no valid cache and the registry is unreachable (Q10).
- The exit code of `status` on a git-status failure, stated explicitly (Q11). Inferred from the exit-code table only.
- Node.js `child_process` defaults (Q12). Outside the KB's scope.
- Baseline freshness: the KB is pinned to commit `56fabd9e` (README Rule 7). Any answer above should be checked against the current source before it is trusted. Verification has not been run here (the "Code verification" column is left as "not checked").

## Code verification (run 129, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `UPDATE_BUDGET_MS` is `VERSION_CHECK_TIMEOUT + INSTALL_TIMEOUT + HOOK_REFRESH_TIMEOUT + 10_000` in `src/update-policy.ts:10`, as the answer said. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | The export was named. The callers and the `updatePolicy` removal were declined. |
| 4 | PARTIAL | The resolver order is right: local `updatePolicy` first, then team `autoUpdate` (`src/update-policy.ts:17-27`). The loaders were declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | A local `updatePolicy` of `auto` is returned before the team `autoUpdate: false` check (`src/update-policy.ts:21-25`), so the answer is no. |
| 7 | CORRECT | `status` loads config with `autoDetectInit(..., { dryRun: true })` (`src/status.ts:70`), so it does not migrate. |
| 8 | PARTIAL | The `state.json` location is right. The path-building function and the "last pull" field were declined. |
| 9 | PARTIAL | The per-partition config read was named. The identification rule was declined. |
| 10 | NOT_IN_KB | Declined. The no-cache, unreachable case returns `source: 'unknown'` (`src/update.ts:1057`). |
| 11 | CORRECT | A git-status failure logs `Could not check git status: ...` and continues (`src/status.ts:104-107`), so no error exit. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q6, Q7, Q11), PARTIAL 4/12 (Q3, Q4, Q8, Q9), INCORRECT 0/12, NOT_IN_KB 3/12 (Q2, Q5, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
