# K4 E2E validation, run 171

Method: knowledge base only. Routing started at README.md. Source repository not read. Questions from `_review/k4-questions-run171.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, sections "mcp-git-exclude.ts" (lines 590-591) and "git-exclude.ts" (line 166); 15_Additional_Modules_Design.md §3 "Not verified" (line 188) | `ensureExcludedFromGit` returns a failure as a value (reason and fix); `excludeFromGit` logs a warning and does not throw; both reach the owner operation `ensure` in `src/git-exclude.ts` (the import line itself is not recorded). | not checked | pending |
| 2 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, "Pi" section, `src/sessions.ts` (line 890) and `src/definitions.ts` (line 872) | KB records only the call `new PiAdapter('pi', storeDir, !process.env.PI_CODING_AGENT_SESSION_DIR)`, not what the third argument does inside `PiAdapter`; per the recorded lookup-order comment, the env var ranks above the `sessionDir` setting, but the adapter's returned store is not traced. | not checked | pending |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, "git-exclude.ts" (lines 44-46, 49, 166) and "mcp-git-exclude.ts" (line 593) | Markers are declared in `src/git-exclude.ts` (fixed `mcp-exclude` start and end lines); the block is written by the owner operations there (`sync`, `ensure`, `remove`, `report`), and the MCP path calls `ensure`; `src/mcp-git-exclude.ts` re-exports `MCP_EXCLUDE_START`, `MCP_EXCLUDE_END` and `updateFileLocked`. | not checked | pending |
| 4 | 2 (call relationships) | 33_Module_Detail_Root_B.md, "mcp-git-exclude.ts" (line 592) | KB says only that `findMcpGitExcludes` groups exclude files per repository for the given dirs; it names neither the lookup nor the worktree-list callee, nor any production caller. | not checked | pending |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md, "manifest-edit.ts" (lines 562-565); 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/reports-branch.ts" (lines 1296-1299) | KB says a dry run or a self-mode repo does not pull and works in a knowledge worktree or a default-branch preview, and a real edit pulls first unless `skipPull`; it does not name which reports-branch function runs the edit. So for a non-self-mode dry run, KB says no pull, because the pull sits only on the real-edit path (the guard expression itself is not quoted). | not checked | pending |
| 6 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md, "mcp-git-exclude.ts" (line 589) | Per KB, any header, env value, argument, URL, or command line with arguments counts as a possible credential, and only a bare stdio command does not: (a) false, decided by the absence of args; (b) true, decided by arguments in the command line; (c) not settled, since KB does not say whether an empty `args` array counts as no arguments; (d) true, decided by the URL field. | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, "regular-file.ts" (lines 200-204); 01_Shared_Utilities_Design.md, Flow 2 (lines 173-175) and error table (line 143) | 41 says `readRegularFile` opens without `O_NOFOLLOW`, so it returns the target's contents, and `readRegularFileNoLink` throws `NotRegularFileError` whose `kind` is `a link`; 01 says `readRegularFile` also uses `O_NOFOLLOW` on POSIX, so the two documents conflict on the first case. | not checked | pending |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md, "git-exclude.ts" (lines 152, 167-170) and "mcp-git-exclude.ts" (line 590) | Owner shape is `{ name, record? }`, and `stateHomeRecord` keeps an owner's file list in `<stateHome>/git-exclude.json`; KB does not say that the MCP owner passes a `record`, so whether this file gets an entry is not settled. | not checked | pending |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md, "git-exclude.ts" (line 157 area) and "git-exclude-delivered.ts" (line 120); 15_Additional_Modules_Design.md §3 (line 188) | KB says the exclude file is resolved per repository by `gitExcludeFile` to `.git/info/exclude`, but it records no rule or code comment for submodules, so the parent-or-submodule answer is not settled. | not checked | pending |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md, "mcp-git-exclude.ts" (line 591); 15_Additional_Modules_Design.md §3 (line 188) | KB says `excludeFromGit` does not throw and logs a warning on failure; for a git-tracked file it records only that the caller (`src/mcp-reconcile.ts:3207`) gives no line, not the log text or the fix command for a direct call. | not checked | pending |
| 11 | 5 (error or failure) | 33_Module_Detail_Root_B.md, "manifest-edit.ts" (line 567); 40_Module_Detail_Scorers_Resources_Utils.md (line 1096, `checkoutMaster`) | KB has no entry for how `pushManifestChange` handles a rejection from `createPrWithFallback`, so whether `checkoutMaster` runs and what `process.exitCode` and log function apply cannot be answered from KB. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" table (row "Performance, load and latency figures") | Declined: KB records no performance, load or latency figures and names no timing file for this operation. | not checked | pending |

## KB gaps

- Q2: the effect of `PiAdapter`'s third constructor argument in `packages/tool-pi/src/session-adapter.ts` is not recorded, and the adapter's returned project store is not traced.
- Q4: the internal callees of `findMcpGitExcludes` (the exclude-file lookup and the worktree list) and its production callers are not recorded.
- Q5: the reports-branch function that runs `runManifestEdit`'s edit (self mode, dry run or real) is not named.
- Q7: `src/utils/` and `packages/shared/src/regular-file.ts` documents conflict on whether `readRegularFile` uses `O_NOFOLLOW`; the code would settle it.
- Q6: the check for an empty `args` array in `carriesLocalAgentCredential` is not recorded.
- Q8: whether the MCP owner passes a `record` to `ensure`, and so whether `<stateHome>/git-exclude.json` changes, is not recorded.
- Q9: no rule or code comment for `.git/info/exclude` in a git submodule.
- Q10: the direct `excludeFromGit` behaviour on a git-tracked file (log text and fix command) is not recorded.
- Q11: `pushManifestChange` failure handling (`createPrWithFallback` rejection, `checkoutMaster`, `process.exitCode`, log function) is not recorded.
- Q12: no timing data by design (README cognitive boundary).
- General: the KB pins code to commit 56fabd9e; the mcp-git-exclude and manifest-edit claims are read from line citations only (Rule 7 applies). No claim here was checked against source, as this run required.

## Code verification (run 171, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `ensureExcludedFromGit` (`src/mcp-git-exclude.ts:143`) and `excludeFromGit` (`:164`, warns at `:169` and does not throw) were right. The owner `ensure` call is at `:147`. The import module was declined. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | Markers and owner operations were stated. The exact declaring module and re-export list were not verified. |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | `runManifestEdit` pulls only when `!options.dryRun && kind !== 'self'` (`src/manifest-edit.ts:36-37`), so a non-self dry run does not pull. The reports-branch function names were declined. |
| 6 | PARTIAL | (a) `{ "command": "npx" }` is false, (b) a command with a space is true, and (d) a URL is true (`src/mcp-git-exclude.ts:58-72`). The empty `args` case (c) was left unsettled. |
| 7 | CORRECT | `readRegularFile` opens without `O_NOFOLLOW` (`packages/shared/src/regular-file.ts:16`, `:53`), so it reads the target. `readRegularFileNoLink` uses `O_NOFOLLOW` and throws `NotRegularFileError` for ELOOP (`:19`, `:101`). |
| 8 | PARTIAL | `MCP_OWNER` is `{ name: MCP_EXCLUDE_OWNER }` with no `record` (`src/mcp-git-exclude.ts:29`), so no `<stateHome>/git-exclude.json` entry is written. The answer left this unsettled. |
| 9 | NOT_IN_KB | Declined. |
| 10 | PARTIAL | The no-throw and warning behaviour is right (`src/mcp-git-exclude.ts:164-169`). The tracked-file text and fix command were declined. |
| 11 | NOT_IN_KB | Declined. The code: a rejection from `createPrWithFallback` (`src/manifest-edit.ts:94`) goes to the catch with `log.error` (`:110`). `checkoutMaster` (`:108`) is in the try after it, so it does not run. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q7), PARTIAL 6/12 (Q1, Q3, Q5, Q6, Q8, Q10), INCORRECT 0/12, NOT_IN_KB 4/12 (Q2, Q4, Q9, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
