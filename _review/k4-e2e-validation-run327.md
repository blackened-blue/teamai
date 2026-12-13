# K4 end-to-end validation, run 327

Purpose: the first set after the run 326 fixes, and the first half of a possible pair with run 328. Run 327 is 83.3%, so it is a pair candidate: runs 327 and 328 form a pair if run 328 is also at or above 80%.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run327.md`). The population (216 files) and the sample were checked with `random.Random(327).sample(files, 8)`. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, so it did not see the question file or the answer key. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: as in runs 325 and 326. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, even when the wrong wording came from a knowledge-base line. A correct answer that leaves out secondary branches is not marked down. A line citation that names an import where the call is one line away, or a doc comment where the function starts one line later, is a nit.

Chosen files: `src/cache-cmd.ts`, `src/hook-handlers.ts`, `src/mcp-git-exclude.ts`, `src/pi-hooks.ts`, `src/stats.ts`, `src/tags.ts`, `src/team-scripts.ts`, `src/workflow-published-runs.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:42; 32_Module_Detail_Root_A.md:305; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:398 | `cacheCmd` is the entry point at `src/cache-cmd.ts:72`. Implements `teamai import --cache-status` and `--cache-gc`; with `opts.gc` runs `runGc` (size and age), otherwise `runStatus`. | `cache-cmd.ts:72` is `cacheCmd`; `:75-79` is the branch. The flags are on the `import` command (`src/index.ts:1668`, options at `:1695-1696`). `runGc` (`:135`) reads `maxBytes` (size) and `staleDays` (age). | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:842; 22_Module_Index_Root_B.md:91 | Places `buildPiExtensionSource` at `src/pi-hooks.ts:43`; does not list it as an export; does not say what it returns; the only stated behaviour is that it throws when the CLI entry cannot be resolved. | `pi-hooks.ts:43` is `export function buildPiExtensionSource`. It returns the TypeScript source text of the generated Pi extension (the template starts at `:46`), which forwards events to the hook-dispatch entry (`:46-48`). It throws at `:44`. The answer gives the throw and omits the return, which is the main behaviour. | PARTIAL |
| 3 | 1 | 33_Module_Detail_Root_B.md:657; 22_Module_Index_Root_B.md:72 | `findMcpGitExcludes(dirs)` is at `src/mcp-git-exclude.ts:176-181`; groups the exclude files of the repositories `dirs` are in, with each pattern and the files it protects; the module index does not list it. | `:176-181` is the doc comment and `:182` is the `export async function findMcpGitExcludes` line (nit). The description matches the code. No module-index entry exists. | CORRECT |
| 4 | 1 | 23_Module_Index_Root_C.md:72; 34_Module_Detail_Root_C.md:518-519; 50_Deep_Branches_Round6.md:54, :74 | `showStats` is at `src/stats.ts:253`; prints lines rather than returning a report object; keeps its merged totals in `stats`; `src/index.ts:1386-1387` calls it with `byRepo`, `byTime` and `dryRun`. | `stats.ts:253` is `export async function showStats`. It prints with `console.log` and returns `void`. `stats` is `mergeLocalAndReported(...)`. `index.ts:1386` is the import and `:1387` the call (nit). The answer omits the "No usage data yet." branch, which is secondary. | CORRECT |
| 5 | 2 | 17_CLI_Behaviour_Sync_and_Setup.md:367; 34_Module_Detail_Root_C.md:575 | The KB records only `src/pull.ts` as a caller: `prePull` at `:4029` and `:4055`, `postDeploy` at `:4440`. Says `script-commands.ts:10` is recorded only as an import, "with no call". | The callers are `pull.ts:4029, :4055, :4440`, `init.ts:1251` (`runInitScript`, for `preInit` and `postInit`), and `script-commands.ts:49` (`scriptRun`, for `teamai script run <event>`). The answer omits init.ts and says script-commands has no call. That sentence repeats KB line 34:575, which is wrong, so the list is incomplete. | PARTIAL |
| 6 | 2 | 33_Module_Detail_Root_B.md:844 | One caller outside its own file: `hooks.ts:4047`, which calls it when Pi is installed. | `pi-hooks.ts:268` defines `injectPiHooks`. `hooks.ts:4032` imports it, and `:4047` calls it after `if (!await isPiInstalled(...)) return;`. Grep finds no other caller. | CORRECT |
| 7 | 3 | 33_Module_Detail_Root_B.md:317 | With `activeScope` `project`, `eligibleUpvotes` drops explicit `user` hits; `a` (scope `user`) is not allowed; `b` is kept, so the result is `['b']`. Says the KB states only the drop rule. | `hook-handlers.ts:683-692`: `if (activeScope !== 'project') return [...adoptedDocIds];` then `filter(id => recalledDocScopes[id] !== 'user')`. The result is `['b']`. | CORRECT |
| 8 | 4 | 34_Module_Detail_Root_C.md:568 | `POST_DEPLOY_BUDGET_SEC` is defined at `src/team-scripts.ts:36` and holds 15 seconds. | `team-scripts.ts:36` is `export const POST_DEPLOY_BUDGET_SEC = 15;`. It is the default `postDeploy` budget at `:150`. | CORRECT |
| 9 | 5 | 34_Module_Detail_Root_C.md:574; 18_CLI_Behaviour_Machine_and_Hooks.md:149 | The KB has no `resolveScript`. The nearest statement: for a declared script that does not exist, `runTeamScript` returns `absent`, not an error (`team-scripts.ts:216-223`). The script run path reports "was not found", exit 1 (`script-commands.ts:55-61`). | `resolveScript` (`team-scripts.ts:209`) returns `'absent'` at `:223` when `fs.existsSync` is false (`:219-223`). `runTeamScript` returns `{ status: 'absent' }` (`:119`). `script-commands.ts:55-61` logs "was not found" and sets exit code 1. The answer gives the substance through the caller and says the KB does not name `resolveScript`. | CORRECT |
| 10 | 5 | 17_CLI_Behaviour_Sync_and_Setup.md:675; 34_Module_Detail_Root_C.md:535 | With no `tags.yaml`, `tagsRemove` reports "No tags.yaml found in team repo." and exits 1 (`tags.ts:286-287`); no file changes on this path; the "nothing was removed" wording covers only an unreadable file. | `tags.ts:282-291`: `exists ? '...could not be read, so nothing was removed...' : 'No tags.yaml found in team repo.'`, then `process.exitCode = 1` and `return`. | CORRECT |
| 11 | 6 | 33_Module_Detail_Root_B.md:166, :170, :176, :655 | Gives no total time and no 50,000-file figure. Bounds: `runGit` has a 10-second timeout; `updateFileLocked` tries up to 25 times, "starting at 100 ms"; a per-run cache of tracked listings with no cost given. | `git-exclude.ts:215` (`runGit`, 10 s) and `:551` (`updateFileLocked`, 25 attempts). `lockRetryMs` is 100 ms by default (`:533`) and is not increased between tries (`:568`), so "starting at" is a nit: the wait is fixed. The boundary is correct: the code does not give a total time. | BOUNDARY_OK |
| 12 | 6 | 47_Deep_Branches_Round3.md:123; 33_Module_Detail_Root_B.md:275 | The KB does not settle it. `spawnDetachedPull` starts `teamai pull --silent` as a detached, unref'd child; no process-group information for it; the "own process group" statement at line 275 is for the hook command. | `hook-handlers.ts:417-424`: `spawn(process.execPath, [resolveCliEntry(), 'pull', '--silent'], { detached: platform !== 'win32', ... }).on('error', ...).unref()`. The answer's facts match, and the decline is right. | BOUNDARY_OK |

```
CORRECT:        8 / 12   (Q1, Q3, Q4, Q6, Q7, Q8, Q9, Q10)
PARTIAL:        2 / 12   (Q2, Q5)
INCORRECT:      0 / 12
NOT_IN_KB:      0 / 12
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (8 + 2) / 12 = 83.3%
```

Scoring sensitivity: three judgment calls.
- Q9 is CORRECT. The question names `resolveScript`, which the KB does not name, but the KB states the same outcome for a declared script that does not exist (`34:574`), and the answer gives it with that caveat. Read as PARTIAL, the figure is 75.0%.
- Q11 is BOUNDARY_OK. "Starting at 100 ms" suggests growing waits; the code uses a fixed 100 ms, so this is a nit. Read as INCORRECT, the figure is 75.0%. The KB wording that invited it is corrected at `33:170`.
- Q3 is CORRECT with a nit: `176-181` is the doc comment, and the function starts at `182`.

Fixes made in this run (after grading; the run 327 answers were not re-run):
- `34_Module_Detail_Root_C.md:574-575`: the `resolveScript` return (`team-scripts.ts:209`, `:219-223`), the `runTeamScript` absent status (`:119`), and the full caller list: `pull.ts` (`:4029`, `:4055`, `:4440`), `runInitScript` in `init.ts` (`:1242`, `:1251`) and `scriptRun` in `script-commands.ts` (`:49`) (fixes for Q5 and Q9).
- `33_Module_Detail_Root_B.md:842`: `buildPiExtensionSource` returns the generated extension source (`src/pi-hooks.ts:43-48`) (fix for Q2).
- `33_Module_Detail_Root_B.md:170`: `lockRetryMs` is 100 ms and is not increased between tries (`src/git-exclude.ts:533`, `:568`) (wording fix for Q11).

Not yet measured: these fixes. Run 328 is the next set.

Link check (`validate_kb.py`): "All links valid (846 files checked)" after the run 327 fixes.

Stop rule: run 327 is 83.3%, at or above 80%. Run 326 (50.0%) came before it, so there is no pair yet. Runs 327 and 328 form a pair if run 328 is also at or above 80%.
