# K4 end-to-end validation, run 396 (2026-12-13)

**Result: 66.7% strict (8 of 12: CORRECT 8; INCORRECT 1, NOT_IN_KB 3, BOUNDARY_OK 0). 75.0% if any one of Q3, Q11 or Q12 counts as a pass; 83.3% if two do; 91.7% if all three do. Run 396 is below 80%, so runs 395 and 396 are not a pair. The pair candidates are runs 397 and 398.**

## Set

- Sample: `random.Random(396)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `builtin-rules.ts`, `git-exclude-delivered.ts`, `secret-store.ts`, `env-reserved.ts`, `push.ts`, `team-scripts.ts`, `contribute-check.ts`, `import-from-repo.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 02:15:57, split ok, done 02:18:43.
- Prompt: `build_prompt.py 396` differs from the run 395 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with the cited lines read and each KB claim checked against the KB copy. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `deployBuiltinRules` (`src/builtin-rules.ts:66`) | CORRECT | Exported. Writes only the recall rule (`:85-87`) to each tool's rules directory, skips tools with no writable rules directory (`:89-102`), writes nothing on a dry run (`:104-111`), logs a failed tool and does not throw (`:156-160`), and returns the count of tools deployed (`:163`). The answer leaves out the legacy-rule cleanup (`:141-153`; KB `32_:315-317`), a secondary path (run 394 precedent). |
| 2 | `createDeliveryRecorder` (`src/git-exclude-delivered.ts:78`) | CORRECT | Exported. The methods match the interface (`:59-76`): `report`, `succeeded`, `failed`, `fullSync`, `judgedAll` and async `merge`. Files and status are kept in memory per writer (`:79-82`), and `failed` wins over `succeeded` in `merge` (`:101`). KB `33_:121-122` says the same. |
| 3 | `resolveRecall` (`src/builtin-rules.ts:300`) | INCORRECT | Exported. It throws a reinstall message when teamai's folder cannot be read (`:317`, and `:254` through `recallFiles`), and returns a `RecallResolution` (`:284-294`), as the answer said. But "any stray folders" is wrong: `strays` lists files, the team's files that replace no file of teamai's (`:292`, `:255`). The answer repeated `32_:316`, which says "stray folders", so this is a repeated wrong KB line (run 344 Q5 precedent). The KB line is fixed. Read as a wording slip, the grade is CORRECT (75.0%). |
| 4 | `reservedTeamEnvWarning` (`src/env-reserved.ts:38`) | CORRECT | Exported. Returns one sentence for shell-routing names and one for folder-path names, each singular or plural (`:44-51`), or null when none is reserved. The KB caller list (`32_:1148`) named only `src/env-commands.ts:41`, and the answer reported that list accurately. The code has five more callers (`env-commands.ts:90`, `env-exec.ts:263`, `mcp-reconcile.ts:226`, `pull.ts:949`, `resources/env.ts:528`). The list is fixed. |
| 5 | `deliveredUnion` callers | CORRECT | Outside `git-exclude-delivered.ts`: `src/pull.ts:4499` (the git-exclude sync's write), `src/pull.ts:4615` (the dry run, which calls `applyDeliveredGitExclude` at `:4616`), and `src/doctor-git-exclude.ts:73`. Matches KB `33_:134`. |
| 6 | `runTeamScript` callers | CORRECT | Outside `team-scripts.ts`: `src/pull.ts:4029` and `:4055` (prePull), `:4440` (postDeploy), `src/init.ts:1251` (`runInitScript`, for preInit and postInit; the function is at `:1242`), and `src/script-commands.ts:49`. postPull goes through `runDeclaredPostPull` (`src/pull.ts:4449`, `src/post-pull.ts:73`), as the answer said. |
| 7 | `explicitBranchRefusal` (`src/push.ts:1230`) | NOT_IN_KB | Exported. The answer honestly said the KB does not record the return for an allowed input. The KB gives the signature without `selfMode` (`33_:1092`, fixed), the refusal conditions, and two null returns (`:1241`, `:1246`; `81_:83-111`). The third allowed return, null when no commit lacks origin (`:1261-1263`), is not in the KB; it is now added to `33_:1092`. |
| 8 | `WRITER_IDS` (`src/git-exclude-delivered.ts:35-40`) | CORRECT | Defined at `:35-38`, with `WriterId` at `:40`. The eleven writers match the code in order, and KB `33_:119` lists the same eleven. |
| 9 | `readSecretStore` (`src/secret-store.ts:155`) | CORRECT | A missing file returns `{ ok: true, values: {} }` (`:163`). Invalid JSON returns `ok: false` with `<path> is not valid JSON.` and the fix line (`:177-179`). The reason does not quote the content. |
| 10 | `updateSecretStore` (`src/secret-store.ts:211`) | CORRECT | Up to 100 attempts, 50 ms apart (`:218-222`). When the lock is not taken it returns `failed` with "Another teamai command is changing <path>. Run the command again once it has finished." (`:224-228`), and writes nothing (`:224-229`); the only write is at `:238`, after `change` returns entries. KB `15_:112` gives the same failure text. |
| 11 | Layer 1 debounce of `contributeCheckForSession` (`src/contribute-check.ts:653`, `:680-692`) | NOT_IN_KB | The answer correctly said the KB has no Layer 1 debounce description; the KB gives only the call site (`32_:660`). The code settles the window: a debounce skip needs the last evaluation to be under `CONTRIBUTE_FASTPATH_TTL_MS`, 5 minutes (`src/types.ts:2644`), and the tool count to be under `min_tools`. The answer did not give the window. How often the Stop hook fires in a live session is environment-dependent, and the answer declined that honestly. A new bullet is at `32_:659`. |
| 12 | `runBudgeted` (`src/team-scripts.ts:288`) | NOT_IN_KB | The name is not in the KB, which is true. The answer pointed to `runPostPull` as "the matching behaviour". `runPostPull` does detach on expiry (`src/post-pull.ts:190-204`; KB `33_:1013`), but the named function is `runBudgeted`, which also calls `detachChild` on expiry (`src/team-scripts.ts:302-307`). KB `18_:713` describes that path without the name. The answer's detach claims match the code (`packages/shared/src/exec.ts:191-210`). It did not say that the child keeps running after teamai exits (`exec.ts:199-203`: teamai neither waits on nor kills it), and the KB did not say so. The KB now says both, at `18_:713`. Read as BOUNDARY_OK for the environment-dependent write behaviour, the grade is 75.0%. |

Totals: CORRECT 8 (Q1, Q2, Q4, Q5, Q6, Q8, Q9, Q10); BOUNDARY_OK 0; PARTIAL 0; INCORRECT 1 (Q3); NOT_IN_KB 3 (Q7, Q11, Q12). Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q3 is INCORRECT, because the answer repeated a wrong KB line (`32_:316`). Strays are a return item, so the wrong noun misdescribes what the function returns. Read as a wording slip, the grade is CORRECT (75.0%).
- Q11 and Q12 are NOT_IN_KB: the code settles a window (Q11) and a detach path (Q12) that the KB did not describe. Read as BOUNDARY_OK for the environment-dependent part, each is 75.0%.
- Q1 is CORRECT with a note: the legacy-rule cleanup is a secondary path that the answer omitted (run 394 precedent).
- Q4 is CORRECT: the answer reported the KB's caller list accurately, and the question did not ask for callers. The list was incomplete, and it is fixed.

Sensitivity: 66.7% strict; 75.0% if any one of Q3, Q11 or Q12 counts as a pass; 83.3% if two do; 91.7% if all three do.

## KB fixes (applied after run 396 grading, before run 397 started)

- `32_Module_Detail_Root_A.md`, the `RecallResolution` entry (Q3): "stray folders" becomes "stray files", the team's files that replace no file of teamai's (`:292`).
- `32_Module_Detail_Root_A.md`, Callers: `deployBuiltinRules` now also lists `src/pull.ts:2407` and `:3103`; `resolveRecall` also lists `src/review-branch.ts:248` and `src/dashboard/layered-resources.ts:545`.
- `32_Module_Detail_Root_A.md`, Callers: `reservedTeamEnvWarning` now also lists `src/env-commands.ts:90`, `src/env-exec.ts:263`, `src/mcp-reconcile.ts:226`, `src/pull.ts:949` and `src/resources/env.ts:528` (Q4).
- `32_Module_Detail_Root_A.md`, the contribute section: a "Debounce (Layer 1)" bullet with the 5-minute window and the `min_tools` rule (`:680-692`, `src/types.ts:2644`) (Q11).
- `33_Module_Detail_Root_B.md`, the push.ts section: the `selfMode` parameter of `explicitBranchRefusal`, and its three null returns for an allowed branch (`:1241`, `:1246`, `:1263`) (Q7).
- `33_Module_Detail_Root_B.md`, the git-exclude-delivered.ts section (found while checking Q2): `createDeliveryRecorder` starts four sets and a `full` flag (`:79-83`), not three sets, and spans `:78-110`, not `:78-92`.
- `18_CLI_Behaviour_Machine_and_Hooks.md`, the "Team script kill" bullet: names `runBudgeted` (`src/team-scripts.ts:288`), says the child runs on after teamai exits (`packages/shared/src/exec.ts:199-203`), and cites the pipe comment (`:185-190`) (Q12).

## Name check

- Run 396 sample (`random.Random(396)`): 83 exports, 0 unnamed, re-run after the run 396 KB fixes.
- Run 397 sample (`random.Random(397)`): 72 exports, 0 unnamed. Checked after the run 396 KB fixes, before run 397 started.

## Validation

- `validate_kb.py` after the run 396 fixes: all links valid (938 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 397 (`build_prompt.py 397`) differs from run 396 on line 4 only (checked with `diff`).

## Stop rule

- Run 395 (58.3%) and run 396 (66.7%) are not a pair.
- Run 396 is below 80%, so the pair candidates are runs 397 and 398. Run 397 started in the background (seed 397).
