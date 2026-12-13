# K4 E2E validation, run 121

Source: `_review/k4-questions-run121.md` (12 questions). Answers come from the knowledge base only. Routing started at `README.md`. No source repository was read. Code verification and result columns are left as set by the run.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/warn-once.ts; 28_Module_Index_Session_Scorers_Resources_Utils.md (warn-once.ts row) | Partly answered: the `shown` set (warn-once.ts:8) holds each message shown in the run, and a repeat of warnOnce prints nothing; errorOnce "follows the same pattern" but the KB does not say it writes nothing or that it shares the same set, so the errorOnce result is not settled. | not checked | pending |
| 2 | 1 (component responsibility) | 36_Module_Detail_Workflow_Runtime.md, section runtimes/layers.ts; 05_Runtimes_Design.md | Partly answered: names are tried as `foo` then `teamai-foo`, layers as personal, team, then teamai default; a teamai hit or a refusal returns at once. The KB does not say whether a personal hit returns before the other layers, so the returned definition for this mix is not settled. | not checked | pending |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, section git-exclude.ts; 22_Module_Index_Root_B.md | The block opens with `# [teamai:example/one:start]` and closes with `# [teamai:example/one:end]`; the markers are built by `markersOf` (src/git-exclude.ts:73, marker format at :49). | not checked | pending |
| 4 | 2 (call relationships) | 13_CLI_Core_Design.md, Flow A and startup files; 10_Hooks_Design.md, Flow A | bin.ts calls runLoginDeferredHook (:6), runHookFastPath (:13) and enableCompileCache (:30) before importing cli.js (:33); on `done` it calls process.exit(0) at :20, so the CLI bundle is never loaded. | not checked | pending |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md, section 5 (gitTracks, Not verified); 33_Module_Detail_Root_B.md, section git-exclude.ts | Partly answered: tracking is decided by gitTracks (src/git-exclude.ts:363-377; `git ls-files --error-unmatch`, exit 0 tracked, 1 untracked, other unknown). The KB does not say what sync does with a tracked path, so whether sync adds its line is not settled. | not checked | pending |
| 6 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md, section 6 (teamai remove); 22_Module_Index_Root_C.md (read-only.ts row) | Refused: the read-only HTTP check throws at src/remove.ts:46, in the entry function (lines 16-82), before removeCore (lines 93-399), so nothing is removed. That the refusal comes before removeCore is inferred from line numbers, not stated in the KB. | not checked | pending |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md, section git-exclude.ts | Declined: the KB gives only ensure's line (src/git-exclude.ts:1089) and no body, so it does not say whether the trailing-space path is added or what result kind ensure returns. | not checked | pending |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, section bridged-team-hooks.ts (cache or state paths); 33_Module_Detail_Root_B.md, section kiro-hooks.ts; 01_Shared_Utilities_Design.md, Flow 3 (home resolution) | Answered by inference: the Kiro bridge reads `<teamai home>/team-hooks/kiro.json`; with HOME=/home/dev and no install home, the teamai home is `~/.teamai`, so the path is `/home/dev/.teamai/team-hooks/kiro.json`. The KB does not print this joined path itself. | not checked | pending |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md, section git-exclude.ts (writes through updateFileLocked) | The lock is `<file>.teamai-lock` (src/git-exclude.ts:557), so for a plain repo it is `.git/info/exclude.teamai-lock`; how the exclude file path is resolved (gitExcludeFile, :242) is not traced in the KB. | not checked | pending |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md, section git-exclude.ts (readExisting); section git-exclude-delivered.ts | Partly answered: readExisting throws NotReadableError on a read failure (src/git-exclude.ts:528-529), and an unreadable file is never taken as empty (:507-509). The delivered module names a failed write `notReadable` (git-exclude-delivered.ts:378-380). The KB does not say what sync itself returns, or confirm that no write happens. | not checked | pending |
| 11 | 5 (error or failure) | 32_Module_Detail_Root_A.md, section bridged-team-hooks.ts; 33_Module_Detail_Root_B.md, section kiro-hooks.ts | Declined: the KB says an invalid team-hook file is reported as `invalid` with the schema issues (src/bridged-team-hooks.ts:117-128) and that exit code 2 blocks only when a team hook runs and blocks (:232). It does not record the exit code, stdout, stderr or block result for this invalid-file call. | not checked | pending |
| 12 | 6 (knowledge boundary) | 11_Dev_and_Verification_Design.md; README.md, cognitive boundary (Explicitly not covered) | Declined: the KB records no CI run timings. Latency figures are outside it, and the agent wait budget counts processes and files, not milliseconds. | not checked | pending |

## KB gaps

- **Warn-once (Q1):** the errorOnce body is not documented, and the KB does not say whether warnOnce and errorOnce share the `shown` set.
- **Runtime layer lookup (Q2):** the KB does not say whether a personal hit returns before the team and teamai layers, or whether `teamai-foo` is tried after a personal `foo` hit. The KB has no per-kind personal file path beyond PERSONAL_DIRS.
- **git-exclude sync and ensure (Q5, Q7, Q10):** the KB gives only signatures and line numbers for sync (src/git-exclude.ts:858) and ensure (:1089). It does not describe sync's handling of tracked paths, ensure's handling of names with a trailing space, ensure's result kinds, or sync's result for an unreadable exclude file.
- **Exclude-file lock path (Q9):** the lock format is documented, but the resolved exclude-file path from gitExcludeFile (:242) is not traced.
- **Kiro team-hook bridge (Q8, Q11):** the KB has no return values for an invalid bridged team-hook file, and no exit code, stdout or stderr for runBridgedTeamHooks in that case. The `hookAdapterDir` base path is not given in the sections read.
- **Hooks component document (Q8, Q11):** `10_Hooks_Design.md` routes Hooks questions but has no section on the Kiro or bridged team-hook path. The answers came from module detail 32 and 33.
- **Routing gap:** the README index lists `67_Deep_Branches_Round23.md` ("team-hook bridge reply formats"), but no routing row points to it. It was not read, because the routing table does not point to it.
- **CI timings (Q12):** by design, the KB holds no CI run data and no latency figures. The wait budget is documented as a count of processes and files only.

## Code verification (run 121, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `errorOnce` shares the `shown` set and returns without output on a repeat (`src/utils/warn-once.ts`). The answer did not settle this. |
| 2 | PARTIAL | The name order and the layer order were named. The personal-hit return was not settled. |
| 3 | PARTIAL | `markersOf` (`src/git-exclude.ts:72`) builds the block markers. The exact string was not verified. |
| 4 | CORRECT | `src/bin.ts` calls `runLoginDeferredHook` (`:6`), `runHookFastPath` (`:13`) and `enableCompileCache` (`:30`), then exits 0 on `done` (`:20`) before importing `cli.js` (`:33`). |
| 5 | PARTIAL | `gitTracks` is named. The handling of a tracked path by `sync` was not settled. |
| 6 | CORRECT | `assertNotReadOnly` throws in the entry before the removal (`src/remove.ts:46`). |
| 7 | NOT_IN_KB | Declined. |
| 8 | CORRECT | The Kiro bridge reads `~/.teamai/team-hooks/<tool>.json` (`src/bridged-team-hooks.ts:6`, `:97`), so `/home/dev/.teamai/team-hooks/kiro.json`. |
| 9 | CORRECT | The exclude lock is `${file}.teamai-lock` (`src/git-exclude.ts:557`), so `.git/info/exclude.teamai-lock`. |
| 10 | PARTIAL | `readExisting` throws `NotReadableError` on a read failure. The return of `sync` was not settled. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q4, Q6, Q8, Q9), PARTIAL 5/12 (Q1, Q2, Q3, Q5, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q7, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
