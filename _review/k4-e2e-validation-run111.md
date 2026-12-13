# K4 E2E validation, run 111

Source: knowledge base only (README routing, then the documents the routing points to). Questions: `_review/k4-questions-run111.md`. Repository code was not read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `45_Deep_Branches_Config_Stores_Ledger.md` §1 (workspace children, reader table) | `readWorkspaceChildren` attaches `children` to the workspace (`src/workspace-children.ts:86-130`); `deliveredMembers` returns the workspace's own selection, then each child's. The KB does not name a function that turns children into a per-child config list, and says nothing about a child's project that the projects manifest does not declare: declined for that part. | not checked | pending |
| 2 | 1 (component responsibility) | `07_Resource_Sync_Design.md` (step list, line 28); `40_Module_Detail_Scorers_Resources_Utils.md` (`claudemd` handler, line 624) | Not covered. The KB names the `claudemd` handler and the shared-instructions step (`:3074`) but records no rule for a `claudemd/` versus `agentsmd/` folder collision; declined. | not checked | pending |
| 3 | 1 (component responsibility) | `01_Shared_Utilities_Design.md` (`partition.ts` row, line 80); `62_Deep_Branches_Round18.md` §3 | `projectDataHome` (`partition.ts:274`) builds `~/.teamai/projects/<slug>` from the user home; `resolvePartitionDir` (`:322`) returns the partition that holds the data and may rename an older-named partition into place. The KB describes `projectDataHome` as building a path but does not state explicitly that it never touches disk. | not checked | pending |
| 4 | 2 (call relationships) | `45_Deep_Branches_Config_Stores_Ledger.md` §1 | Not covered. `readChildConfig` and `detectProjectConfig` appear nowhere in the routed documents, and the body of `walk()` (the depth and dot-folder rules) was not read; declined. | not checked | pending |
| 5 | 2 (call relationships) | `13_CLI_Core_Design.md` (Code entry, line 14; BR-06, line 96; Debug log, line 211); `01_Shared_Utilities_Design.md` (Exception handling, line 191) | `program.parseAsync()` (`src/index.ts:2728`) rejections are caught by `reportCommandError` (`:91`). The message is one stderr line; the stack goes to `~/.teamai/debug.log` via `log.debug` (`:96`); exit code 1. `-v` is not involved. The KB does not name which logger call writes the message, though `log.error` writes to stderr and the debug log. | not checked | pending |
| 6 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §4.2 (line 296, 393); `06_Codebase_Knowledge_Design.md` (line 54) | Not covered. `--from-iwiki` dispatches to `ImportFromIwiki.start` (`src/import-iwiki.ts:209-222`) and requires `TAI_PAT_TOKEN`, but the KB does not state its `--dry-run` behaviour, printed output or exit code; the iwiki body is listed as open. Declined. | not checked | pending |
| 7 | 3 (allowed or refused) | `45_Deep_Branches_Config_Stores_Ledger.md` §1 | Not determinable from the KB. Children are folders set up with teamai up to `MAX_CHILD_DEPTH = 3` (`src/workspace-children.ts:38`), and `svc/sub` is two levels down, but the walk's nesting and dot-folder rules were not read; declined. | not checked | pending |
| 8 | 4 (where data is stored) | `01_Shared_Utilities_Design.md` (debug-log rows, lines 57, 106-107, 112-116, 202, 217) | Debug messages append to `~/.teamai/debug.log`; once it reaches 5 MB (`MAX_LOG_BYTES`, `debug-log.ts:18`, `:72-82`) it is renamed to `debug.log.1`, and the previous `.1` is overwritten at the next rotation. | not checked | pending |
| 9 | 4 (where data is stored) | `45_Deep_Branches_Config_Stores_Ledger.md` §6 | `<dataHome>/benchmarks/cache/nightly.json` (`src/benchmark/suite-cache.ts:95`, `:98-99`), with the file named after the suite's directory. The base `dataHome` fallback past `src/types.ts:3882` was not read, so the data home itself is only partly verified. | not checked | pending |
| 10 | 5 (error or failure) | `37_Module_Detail_WikiEngine_Benchmark_CI.md` (`loadCachedSuite`, line 411); `45_Deep_Branches_Config_Stores_Ledger.md` §6 | `null`: `loadCachedSuite` rejects a suite whose name differs from the file name (`src/benchmark/suite-cache.ts:121`). | not checked | pending |
| 11 | 5 (error or failure) | `07_Resource_Sync_Design.md` (line 28); `40_Module_Detail_Scorers_Resources_Utils.md` | Not covered. `existingSharedInstructionDirs` is named in no routed document, and the KB records no throw or error code for a regular file at `claudemd`; declined. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, Cognitive boundary (Explicitly not covered: performance, load and latency figures; runtime behaviour not verified by running the CLI) | Not covered: the KB states that it has no performance or latency figures, so it gives no timing. Declined. | not checked | pending |

## KB gaps

- **Q1, Q4, Q7 (workspace children):** the body of `walk()` in `src/workspace-children.ts` (depth and dot-folder rules) was not read. `readChildConfig` and `detectProjectConfig` are not documented. No rule covers a child's project that the projects manifest does not declare.
- **Q2, Q11 (team repo shared-instruction folders):** no document covers the `claudemd/` and `agentsmd/` folder layout, its collision rule, or `existingSharedInstructionDirs` and its error codes. `07_Resource_Sync_Design.md` names only the step at `:3074`.
- **Q3 (partition):** the KB does not state whether `projectDataHome` avoids disk I/O.
- **Q5 (error path):** the KB does not name the logger call that `reportCommandError` uses for the message line.
- **Q6 (iwiki import):** the `--from-iwiki` body, its `--dry-run` behaviour and its exit codes are open in `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (open items 1 and 7 of the gaps list).
- **Q9 (data home):** the `getDataHome` fallback past `src/types.ts:3882` was not read, so the non-partition data home path is unverified.
- **Q12 (performance):** out of scope by design. No timing data exists in the KB.

## Code verification (run 111, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. The per-child config list and the undeclared-project rule are not in the KB. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | `projectDataHome` (`src/utils/partition.ts:274`) and `resolvePartitionDir` (`:322`) are identified correctly. The no-disk-I/O claim was declined. |
| 4 | NOT_IN_KB | Declined. |
| 5 | CORRECT | `reportCommandError` (`src/index.ts:91-97`) writes the message with `log.error` and the stack with `log.debug`, then sets exit 1. The answer's routing matches. |
| 6 | NOT_IN_KB | Declined. |
| 7 | NOT_IN_KB | Declined. The `MAX_CHILD_DEPTH` value the answer cited was not checked. |
| 8 | CORRECT | At 5 MB (`packages/shared/src/debug-log.ts:18`, `:76`), `debug.log` is renamed to `debug.log.1` (`:77`), which overwrites the previous `.1`. |
| 9 | CORRECT | Non-self mode uses `<dataHome>/benchmarks/cache`, with `${name}.json` (`src/benchmark/suite-cache.ts:91-100`). |
| 10 | CORRECT | `loadCachedSuite` returns `null` when the parsed suite name differs from the file name (`src/benchmark/suite-cache.ts:121`). |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q5, Q8, Q9, Q10), PARTIAL 1/12 (Q3), INCORRECT 0/12, NOT_IN_KB 6/12 (Q1, Q2, Q4, Q6, Q7, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
