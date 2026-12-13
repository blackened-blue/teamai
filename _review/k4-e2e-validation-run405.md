# K4 end-to-end validation, run 405 (2026-12-13)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1; PARTIAL 1, NOT_IN_KB 4, INCORRECT 0). 66.7% if Q4 or Q12 counts as a pass; 75.0% if both do; 50.0% if Q2, Q6 or Q8 counts as a false claim. Run 405 is below 80%, so runs 404 and 405 are not a pair (run 404 is 91.7%, `_review/k4-e2e-validation-run404.md`). The pair candidates are now runs 406 and 407. Run 406 started after the run 405 fixes.**

## Set

- Sample: `random.Random(405)`, k=8, over the top-level `src/*.ts` candidates. The eight files: `builtin-hooks.ts`, `default-folders.ts`, `skill-health.ts`, `skill-recommend.ts`, `member-settings-report.ts`, `workflow-offers.ts`, `codebase-extract.ts` and `workspace-children.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes. `split.log` is 15 bytes (split ok 12 12).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, in the background (task `bw1jma9f7`). `pipeline.status` reads `done` at 12:06:47 (+07). No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 405` differs from the run 404 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for each cited line. `answer-key.md` and `writer-out.txt` were not opened (size check only).

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `calculateSkillHealth` (`src/skill-health.ts:21`) | CORRECT | Usage is up to 60 points, linear to the max count (`:28-29`). Freshness is up to 40 points and reaches 0 at 30 days (`:31-33`). It returns 0 when `totalCount` or `maxCount` is zero (`:26`). `34_:522` and `23_:67` agree. |
| 2 | `getRecommendations` (`src/skill-recommend.ts:50`) | CORRECT | Returns `[]` for empty `teamStats` (`:54`). Keeps a skill only if pull delivers it to this scope (`:62`), the user has not used it (`:65`), and at least 30% of the team uses it (`:68`). Capped at five (`:77`), most-used first (`34_:542`). Note: the answer named the second parameter `desiredSkillNames`; the code names it `deliveredSkills` (`:52`). The behaviour does not depend on the name. `34_:541-543` and `23_:69` agree. |
| 3 | `readWorkspaceChildren` (`src/workspace-children.ts:83`) | CORRECT | Returns the workspace unchanged unless it is a project scope with a `projectRoot` (`:86`). Otherwise it walks down at most `MAX_CHILD_DEPTH` = 3 levels (`:37`, `:91`), sorts the children by path (`:92`), and attaches them to the config. `34_:971`, `:974` and `23_:100` agree. |
| 4 | `extractCodebase` (`src/codebase-extract.ts:807`) | PARTIAL | The signature, the `maxFiles` default of 200 (`:811`), and the full or incremental choice are right (`:844-853`). The answer left out the second `false` return: a source with no extractable files returns `false` after a message (`:940-943`), as the doc comment says (`:804-805`). The unchanged-input return it did describe applies only to an incremental run with a matching baseline (`:853-870`). `06_:119` is accurate, and `32_:493` does not give either return. The gap is fixed (see KB fixes). |
| 5 | Callers of `getRecommendations` outside its file | CORRECT | `src/pull.ts:3332` calls it, only when `teamStats.length > 0` (`:3331`). The module is imported at `:3311`, in Step 6 (`:3307`). `34_:545` agrees. |
| 6 | Callers of `calculateTeamHealth` outside its file | CORRECT | The production caller is `generateDigest` at `src/digest.ts:523` (the function starts at `:495`). The import is at `:7`. Note: the test file `src/__tests__/usage-tracking.test.ts` also calls it (`:1256`, `:1264`). The answer's "only module" is about production callers, as `34_:524` says ("only production caller"). `34_:524-525` agrees. |
| 7 | `applyBuiltinOverride` (`src/builtin-hooks.ts:788`) | NOT_IN_KB | The allowed-input half is right. No override returns the list unchanged (`:789`). With an override, the keys in `disabled` are dropped, and a per-key `timeout` replaces the def's timeout (`:790-797`). Other override fields are not read. The refusal half is not in the KB, and the answer said so. The code settles it: the function has no error path, so it refuses no input. The KB now says so (see KB fixes). The `known: false` result comes from `readBuiltinOverride` (`src/resources/hooks.ts:249-254`), as the answer said (`71_:35`). |
| 8 | `BUILTIN_HOOK_SPECS` (`src/builtin-hooks.ts:466`) | CORRECT | The table starts at `:466`. Its four entries are at `:467-470`: SessionStart (`session-start`, 15 s), Stop (`stop`, 15 s), PostToolUse wildcard (`post-tool-use`, 10 s) and UserPromptSubmit (`prompt-submit`, 10 s), all with matcher `*`. The closing bracket is at `:471`. The answer gave `466-470` and flagged that one note gives `466-471`; the code confirms `466-471`. `54_:115` gave `466-470` and is now corrected. `71_:32` agrees. |
| 9 | `checkoutName` on a missing directory | NOT_IN_KB | The code settles it. `checkoutRootAnchors` returns null when `dir` is not a directory (`src/codebase-extract.ts:643-644`), so `checkoutName` returns `path.basename(dir)` (`:639`). The KB's rule (`32_:487`) says a checkout root gets the repo's name and anything else its own name, which covers this case, but the answer said the KB does not cover it. The KB now says so (see KB fixes). |
| 10 | `builtinHookForm` for a `user` destination off Windows | NOT_IN_KB | The KB had no body for this function (`32_:307` gave the signature, the two flags and `WAITED_LOGIN_FORM`), and the answer declined on that basis. The code settles it. `unwaitedSince` is set, so `unwaited` is `version !== null && semver.gte(version, unwaitedSince)`. An unreadable version is `''` (`src/agent-version.ts:63-78`), which `semver.valid` turns into null, so `unwaited` is false. `loginDeferred` is `loginDeferrable === true` (`src/builtin-hooks.ts:562-571`, `:573-581`). The KB now has the case (see KB fixes). The answer's other KB claims are accurate (`32_:307`, `66_:54`, `42_:132`). |
| 11 | Timing of `ensureTeamaiWrapper` with a current wrapper | BOUNDARY_OK | The code gives no duration, and the answer gave none. It described the skip correctly: when `isWrapperCurrent` holds, the write is skipped (`src/builtin-hooks.ts:177-180`). `32_:300` agrees. |
| 12 | Whether a WorkBuddy hook subprocess lacks the user's PATH, so the prefix is needed | NOT_IN_KB | The runtime half (whether a WorkBuddy hook subprocess lacks the user's PATH) is host behaviour that this repo does not show. The answer declined it, which is right. The premise is settled by the code. `BUNDLED_SHELLS` has a `workbuddy` key (`src/bundled-runtime.ts:307`), so WorkBuddy's `hooks.shell` is `bundled` (`src/builtin-hooks.ts:50-52`). `buildCommand` then gives WorkBuddy the wrapper form, with the `$HOME/.teamai/bin` prefix (`:610-616`, `:405-414`). The answer said the KB does not show WorkBuddy is one. The KB now says so (see KB fixes). |

Totals: CORRECT 6 (Q1, Q2, Q3, Q5, Q6, Q8); BOUNDARY_OK 1 (Q11); PARTIAL 1 (Q4); NOT_IN_KB 4 (Q7, Q9, Q10, Q12); INCORRECT 0. Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q12 is NOT_IN_KB, not BOUNDARY_OK. The runtime half is BOUNDARY-type, and the answer declined it honestly. The premise (that WorkBuddy gets the prefix) is settled by the code, and the answer said the KB does not show it. Read as BOUNDARY_OK, the score is 66.7%.
- Q4 is PARTIAL. The unchanged-input return is accurate for the incremental path. The omitted second return (no extractable files) is a branch the code settles. Read as CORRECT, the score is 66.7%.
- Q2, Q6 and Q8 are CORRECT with notes. Q2's parameter name is the call-site name, and it does not change what the function does. Q6's "only module" refers to production callers. Q8's `466-470` is a sub-range of the definition, and the answer flagged the other note. Counted as false claims, any one of them would make the score 50.0%.

Sensitivity: 58.3% strict; 66.7% if Q4 or Q12 counts as a pass; 75.0% if both do; 50.0% if Q2, Q6 or Q8 counts as a false claim.

## KB fixes (applied after grading, before run 406 started)

- `32_Module_Detail_Root_A.md`, `extractCodebase` entry (Q4): the two `false` returns, the incremental no-change return (`src/codebase-extract.ts:863-870`) and the no-extractable-files return (`:940-943`).
- `32_Module_Detail_Root_A.md`, `checkoutName` bullet (Q9): a directory that does not exist has no anchors, so it gets its own name (`src/codebase-extract.ts:643-644`).
- `32_Module_Detail_Root_A.md`, new bullet after the builtin-hooks exports (Q10): the `builtinHookForm` results for a `user` destination off Windows.
- `32_Module_Detail_Root_A.md`, new bullet after the PATH change bullet (Q12): WorkBuddy's `hooks.shell` (`src/bundled-runtime.ts:306-309`) and its wrapper command with the PATH prefix (`src/builtin-hooks.ts:610-616`, `:405-414`). The runtime question is marked as host behaviour the repo does not show.
- `71_Deep_Branches_Round27.md`, `applyBuiltinOverride` bullet (Q7): the function has no error path, so it refuses no input.
- `54_Deep_Branches_Round10.md`, `BUILTIN_HOOK_SPECS` range (Q8): `466-471` (the closing bracket is at `:471`).

## Name check

- Run 405 sample (`random.Random(405)`, the eight files above): 78 exports, 0 unnamed, checked after the run 404 fixes and before run 405 started.
- Run 406 sample (`random.Random(406)`: `local-agent.ts`, `lint-resource-graph.ts`, `types.ts`, `iwiki-dual.ts`, `recall-log.ts`, `hermes-config.ts`, `scope-selection.ts`, `codebase-wiki-lint.ts`): 357 exports, 30 unnamed, all in `local-agent.ts`. They were named in the `local-agent.ts` section of `33_` after the run 405 fixes and before run 406 started. The re-check reports 0 unnamed.

## Validation

- Prompt for run 406 (`build_prompt.py 406`) differs from run 405 on line 4 only (checked with `diff`).
- `validate_kb.py` after the run 405 fixes and the run 406 name fixes: all links valid (947 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 404 (91.7%) and run 405 (58.3%) are not a pair: run 405 is below 80%. Run 403 (75.0%) is not a pair with run 404 either.
- The pair candidates are now runs 406 and 407. Run 406 started in the background (seed 406) under `caffeinate -i`, after the run 405 fixes and the naming of the 30 `local-agent.ts` exports. A pair needs both runs 406 and 407 at 80% or higher.
