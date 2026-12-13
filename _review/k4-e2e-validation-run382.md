# K4 end-to-end validation, run 382 (2026-12-12)

**Result: 41.7% strict (5 of 12: CORRECT 4, BOUNDARY_OK 1). 75.0% if all four PARTIAL answers count as correct. Run 382 is below 80%, so runs 381 and 382 are not a pair. The pair candidates are now runs 383 and 384.**

## Set

- Sample: `random.Random(382)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `bundled-runtime.ts`, `env-resolution.ts`, `config.ts`, `import-codebase.ts`, `doctor.ts`, `packaged-skill-digests.ts`, `tool-home-record.ts`, `builtin-hooks.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 381 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Split ok 12 12, done 20:08:39 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `findGitBashWindows` (`src/bundled-runtime.ts:183`) | PARTIAL | The answer gives the HKLM `GitForWindows` key and the return (`null` when Git is not found). The code first checks `Git\bin\bash.exe` under `ProgramFiles`, `ProgramFiles(x86)`, `LOCALAPPDATA\Programs` and the home `AppData\Local\Programs` (`:190-195`), and reads the registry only after those fail (`:201-207`). The answer leaves out the first stage, so the registry looks like the main lookup. KB `32_:1010` had the same gap. Fixed in `32_:1009-1010`. |
| 2 | `resolveTeamEnv` (`src/env-resolution.ts:117`) | PARTIAL | The module, the `team`, `global` and `environment` labels (`:336-338`) and `store-unreadable` (`:327`, `:329`) are correct. The answer leaves out the `inheritUserScope` branch (`:143-167`): for a project scope with `inheritUserScope: true`, the user scope's variables fill the keys the project does not declare. The KB gave only the labels (`49_:36`). Fixed in `49_:36`. |
| 3 | `detectProjectConfig` (`src/config.ts:1181`) | PARTIAL | The module and the line are right, and so are the git-anchor order (`:1208`), the `resolveLegacyRole` step (`:1190`) and the `onUnreadable` callback (`:1344` and others). But the answer says the function reads "for `process.cwd()`". It takes `cwd` and uses `process.cwd()` only as the default (`:1198`). It also leaves out the `EPHEMERAL_CONFIG_ENV` early return (`:1199-1202`) and the `null` return (`:1190`, `:1255`). `63_:78` described only the call from `exclude.ts`. Fixed by a new bullet in `32_:627`. |
| 4 | `reconcileTeamwiki` (`src/import-codebase.ts:644`) | NOT_IN_KB | The KB names it only in the export list (`22_:45`) and has no description. The answer says so. The code runs the wiki engine's `reconcileKnowledge` with `dryRun: false`, logs the counts when any are non-zero, and logs a failure at debug level (`:644-655`). Fixed in `33_`, the `import-codebase.ts` section. |
| 5 | `bundledShellFor` caller | CORRECT | The only caller is `src/builtin-hooks.ts:216`, in `if (bundledShellFor(tool)) return true;`. KB `32_:1024` matches. |
| 6 | `ensureBundledRuntimeOnPath` caller | CORRECT | The only call is at `src/index.ts:2714`. Line 2713 is a comment, so the answer's `2713-2714` range is loose, but the caller and the import (`:7`) are right. KB `32_:1025` had the same range; fixed to `:2714`. |
| 7 | `applyBuiltinOverride` (`src/builtin-hooks.ts:788`) | PARTIAL | The answer gives the two fields and the effects of `disabled` and `timeout`, which match `71_:34`. The question asks what an allowed override returns. The code returns the list: the defs unchanged with no override, otherwise the filtered list (`:788-798`). The answer says the KB gives no return, which is true of the KB but not of the code. It also does not say that other override fields are not read. Fixed in `71_:34`. |
| 8 | `PACKAGED_SKILL_DIGESTS` (`src/packaged-skill-digests.ts:12`) | CORRECT | The map shape (skill, then file path, then sha256 list) and the generated-file header (`:1-11`) match. KB `22_:90` and `33_:959` match. |
| 9 | `loadMemberSettings` with invalid YAML (`src/config.ts:497`) | NOT_IN_KB | The KB names the function only as the reader of the machine config (`35_:530`, `35_:611`) and gives no return. The answer says so. The code returns `{}` for an empty file (`:500`) and for a YAML parse error (`:504-506`). Fixed in `32_:627`. |
| 10 | `queryGitInstallPath` with no `InstallPath` value (`src/bundled-runtime.ts:156`) | CORRECT | The code returns `match?.[1]?.trim() \|\| null` (`:168`), and the catch returns `null` (`:169-171`). Both cases give `null`. The answer reaches `null` through the "any failure" wording, which is indirect but right. KB `32_:1009` now names both cases. Judgement call, see below. |
| 11 | `resolveCodebuddyNode` with 50,000 entries (`src/bundled-runtime.ts:94`) | BOUNDARY_OK | The function reads the home folder, then each `.codebuddy-server*` folder's `bin`, with no cap and no timeout (`:94-116`). The answer gives no number and says the KB has no timing. The 50,000 in the KB (`15_:98`) is the tokenizer's character cap, as the answer says. |
| 12 | `getCodebuddyTeamHookDispatchCommand` under cmd.exe (`src/builtin-hooks.ts:358`) | INCORRECT | The answer says the code "does not show how cmd.exe passes the argument on". The comment above the function says the base64url arguments let cmd.exe and Bash "both pass them through without interpreting a project path or shell command" (`:354-356`). That is a false claim about the code. The conclusion, that the repo alone cannot confirm the command runs on a given machine, is right. KB `32_:553` carried the same false claim. Fixed. |

Totals: CORRECT 4 (Q5, Q6, Q8, Q10); BOUNDARY_OK 1 (Q11); PARTIAL 4 (Q1, Q2, Q3, Q7); NOT_IN_KB 2 (Q4, Q9); INCORRECT 1 (Q12). Strict pass is 5 of 12, 41.7%.

## Judgement calls

- Q1, Q2 and Q3 are PARTIAL, not CORRECT. Each answer gets the main behaviour right, but leaves out a stage or branch that the code settles (the standard-folder stage, the `inheritUserScope` branch, and the cwd argument with the ephemeral and `null` paths). Read as CORRECT, Q2 and Q3 give 58.3%, and Q1 as well gives 66.7%.
- Q7 is PARTIAL. The question asks for the return value, and the answer does not give it. Read as CORRECT, the score would be 75.0%.
- Q10 is CORRECT. The answer reaches the right `null` through indirect wording. Read as PARTIAL instead, the strict score is 33.3%.
- Q6 is CORRECT. The range `2713-2714` includes a comment line, but the call and the import are right.
- The lenient ceiling is 75.0%: every PARTIAL counted as CORRECT. That is still below 80%.

## KB fixes (this round)

These were applied after run 382 and before run 383 started, so run 383 measures them.

- `32_Module_Detail_Root_A.md:1009-1010`: `queryGitInstallPath` returns `null` on a missing `InstallPath` value too (Q10). `findGitBashWindows` checks the standard install folders before the registry (Q1).
- `32_Module_Detail_Root_A.md:1019`: the CodeBuddy Node range ends at `:116`.
- `32_Module_Detail_Root_A.md:1025`: `ensureBundledRuntimeOnPath` is cited at its call, `:2714` (Q6).
- `32_Module_Detail_Root_A.md:553`: the false "the code does not show" sentence is replaced with the comment's statement at `builtin-hooks.ts:354-356` (Q12).
- `32_Module_Detail_Root_A.md:627`: new bullets for `loadMemberSettings` (`{}` for an empty file or invalid YAML, Q9) and `detectProjectConfig` (cwd default, ephemeral first, anchors and partition, unreadable repo, outside git, `null` return, Q3).
- `33_Module_Detail_Root_B.md`, the `import-codebase.ts` section: a `reconcileTeamwiki` bullet (Q4).
- `71_Deep_Branches_Round27.md:34`: `applyBuiltinOverride` returns the list and reads only `disabled` and `overrides` (Q7).
- `49_Deep_Branches_Round5.md:36`: the `inheritUserScope` branch of `resolveTeamEnv`, `:143-167` (Q2).

## Name check

- Run 382 sample (`random.Random(382)`): 123 exports, 20 unnamed before the round (4 in `doctor.ts`, 16 in `builtin-hooks.ts`). Named in `32_` before run 382 started. Re-check: 0 unnamed.
- Run 383 sample (`random.Random(383)`: `pi-hooks.ts`, `post-pull.ts`, `known-agents.ts`, `contribute.ts`, `dry-run-guard.ts`, `namespace-resolver.ts`, `codebase-upgrade-wiki.ts`, `types.ts`): 304 exports, 0 unnamed. No names were needed before run 383 started.

## Validation

- `validate_kb.py` after the run 382 fixes: all links valid (924 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- The prompt for run 383 rebuilt with `/tmp/k4/tools/build_prompt.py` differs from the run 382 prompt on line 4 only.

## Stop rule

- Run 382 (41.7%) is below 80%, so runs 381 (75.0%) and 382 do not form a pair.
- The next pair candidates are runs 383 and 384. Run 383 started in the background (task `b3zmhxfai`, seed 383).
