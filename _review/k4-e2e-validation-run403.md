# K4 end-to-end validation, run 403 (2026-12-13)

**Result: 75.0% strict (9 of 12: CORRECT 8, BOUNDARY_OK 1; PARTIAL 1, NOT_IN_KB 1, INCORRECT 1). 83.3% if Q5 or Q11 counts as a pass; 91.7% if both do. Run 403 is below 80%, so runs 402 and 403 are not a pair (run 402 is 91.7%, `_review/k4-e2e-validation-run402.md`). The pair candidates are now runs 404 and 405. Run 404 has started.**

## Set

- Sample: `random.Random(403)`, k=8, over the top-level `src/*.ts` candidates: `env-commands.ts`, `roles-cmd.ts`, `import-from-mr.ts`, `bridged-team-hooks.ts`, `types.ts`, `dashboard-html.ts`, `env-sh-exports.ts` and `version.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. The first attempt exited 1 on all three claude tries, the split failed, and no questions were graded. The same run directory was re-run with the same prompt and KB snapshot; exit 0, stderr 0 bytes. This record grades the re-run.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, in the background. Re-run started 11:38:23, `split ok 12 12`, done 11:41:10 (+07), per `pipeline.status`. No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 403` differs from the run 402 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for each claim the answers rely on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `effectiveRoles` (`src/roles-cmd.ts:180`) | CORRECT | Exported by `src/roles-cmd.ts`. It takes the member's `LocalConfig` and returns `roles`, `primaryRole`, `additionalRoles` and `source`. `source` is `roleAssignment.source` when set, else `local` with a primary role, else `none` (`:180-186`). `roles` is the primary role plus the additional roles without duplicates, and is empty without a primary role (`:189`). `23_:44` and `34_:238`, `:243-244` agree. |
| 2 | `bridgedTeamHookEvents` (`src/bridged-team-hooks.ts:140`) | CORRECT | Exported by `src/bridged-team-hooks.ts`. It maps each event to the longest hook timeout, 60 s when none is set (`:151`). A missing file gives an empty map silently (`readTeamHooks` returns `{}` for `missing`, `:120`). An invalid file gives an empty map and a `log.warn` saying "so no team hook runs" (`:144-148`, message at `:131-133`). `21_:36` and `32_:268` agree. |
| 3 | `exportDigest` (`src/env-sh-exports.ts:30`) | CORRECT | Defined and exported at `src/env-sh-exports.ts:30-32`. It is the SHA-256 of `envName(key)=value`, and `envName` uppercases on Windows (`src/resources/env-key.ts:31-33`), so `token` and `TOKEN` hash alike. The record keeps digests only. The answer's hedge is accurate: `21_:95` did not list `exportDigest`. Naming the module is enough. The index is fixed (see KB fixes). |
| 4 | `compareVersions` (`src/version.ts:7`) | CORRECT | Exported by `src/version.ts:7`. Returns -1, 0 or 1, and 0 when the versions are equal. Missing parts count as 0 (`:11-22`). A prerelease sorts below its release (`:25-27`). `23_:90` and `34_:847` agree. |
| 5 | Callers of `markedAsExported` outside its file | PARTIAL | The two calls are right: `src/member-env.ts:83` and `:86`, which `32_:1192` names. The answer then said the KB's other entry (`33_:781`) and this one "do not agree on the call-site line numbers". That is false. `33_:781` gives `markedAsExported`'s definition at `src/env-sh-exports.ts:76` (correct; the function runs `:76-84`) and names no call lines. A false claim about the KB only, so PARTIAL. The wording is clarified in `33_:781`. |
| 6 | Callers of `recordEnvShExports` outside its file | CORRECT | The only production caller outside `env-sh-exports.ts` is `src/resources/env.ts:563`. `32_:1191` gives the range `:562-563`, which includes it. |
| 7 | `parseInstallScope("workspace")` and `"bogus"` | CORRECT | `"workspace"` returns `project`, because `InstallScopeSchema` maps `workspace` to `project` (`src/types.ts:94-96`, `:99-105`). `"bogus"` throws `Invalid scope "bogus". Use "workspace" or "user".` (`src/types.ts:102`). `34_:785` agrees. |
| 8 | `BRIDGES` (`src/bridged-team-hooks.ts:42`) | CORRECT | Non-exported (`:42`). It maps each hook adapter ID to a `Bridge`, or to `null` where the host runs its own Claude file, such as `dsh-hooks` (`:78`; the comment at `:41` says so). A `Bridge` has a `reply` format, `bridge`, `kiro` or `hermes` (`:27-33`), and a `tools` map from the host's tool names to Claude's, such as `bash` to `Bash` (`:35-39`, `:46`). `32_:264` and `67_:33-48` agree. |
| 9 | `runBridgedTeamHooks` on an invalid team-hook file; Hermes exit code | NOT_IN_KB | The code settles it. An invalid file returns `render(bridge.reply, {kind:'none'}, invalidFileMessage + '\n')` (`src/bridged-team-hooks.ts:382`), so stdout is empty and stderr holds the message. For Hermes, `render` sets `code` to 1 because stderr is not empty (`:300`); other hosts get 0. The answer said honestly that the KB does not say this, and it does not. The gap is fixed in `32_` (see KB fixes). |
| 10 | `readRecord` on a missing or invalid `env.sh.exports.json` | CORRECT | A missing record gives an empty map (`src/env-sh-exports.ts:95`). Invalid JSON (parsed inside a `try`) or a schema failure gives a debug log saying the file is ignored until the next pull rewrites it, and an empty map (`:98-110`). Nothing throws. `32_:1187` agrees. The answer's "the KB describes no throw" is accurate; the no-throw follows from the two return values. |
| 11 | Seconds for `ImportFromMr.fetch` on one MR URL | INCORRECT | The decline is right: nothing in the code fixes a time. But the answer said "GitHub API requests time out after 30 s". That is false for the path `fetchGitHubPR` takes first. It runs `gh pr view` and `gh pr diff` (`src/providers/github/mr-fetch.ts:303`, `:319`) and `gh api` pages (`ghApiGet`, `:111`), and none of these passes a timeout. `gh` has no deadline of its own (`src/providers/github/gh-org.ts:51`). The 30 s timeout (`:101`) covers only the REST fallback, which runs when a `gh` call fails. The GitLab statement is right: 30 s per request (`src/providers/gitlab/mr-fetch.ts:9`). The answer also left out the page caps (100 commit pages and 20 discussion pages, `src/providers/gitlab/mr-fetch.ts:11`, `:150`; 10 GitHub list pages, `src/providers/github/mr-fetch.ts:146`), which `38_:360`, `:479` and `:490` give. The gap is fixed in `33_` (see KB fixes). |
| 12 | Byte length of `getDashboardHtml` and browser render time | BOUNDARY_OK | The KB gives neither, and the code does not settle either: the length depends on the inlined assets (`src/dashboard-html.ts:8-14`), and render time depends on the browser. The answer's description matches the code: styles, shell, messages (as JSON, `:13`) and client script are inlined, and `_port` is unused (`:7`; the name appears nowhere else in the file). `32_:750` agrees. |

Totals: CORRECT 8 (Q1 to Q4, Q6 to Q8, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 1 (Q5); NOT_IN_KB 1 (Q9); INCORRECT 1 (Q11). Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q11 is INCORRECT. The GitHub timeout sentence is a false claim about the code, on the path the question asks about. Read as a peripheral remark on an honest decline, Q11 would be BOUNDARY_OK and the score 83.3%.
- Q5 is PARTIAL. The callers are right, but the closing claim that the KB entries disagree is false. Read as CORRECT, the score is 83.3%.
- Q3 is CORRECT with a note. Its hedge is accurate, and the index gap is fixed.

Sensitivity: 75.0% strict; 83.3% if Q5 or Q11 counts as a pass (each adds 8.3 points); 91.7% if both do.

## KB fixes (applied after grading, before run 404 started)

- `21_Module_Index_Root_A.md`, env-sh-exports row (Q3): `exportDigest` added to the module's exports.
- `32_Module_Detail_Root_A.md`, BridgeReply bullet (Q9): an invalid team-hook file gives empty stdout and the invalid-file message on stderr, with `code` 0, or 1 for Hermes (`src/bridged-team-hooks.ts:382`, `:300`).
- `33_Module_Detail_Root_B.md`, member-env lookup (Q5): `markedAsExported` is marked as a definition reference (`src/env-sh-exports.ts:76`), not a call.
- `33_Module_Detail_Root_B.md`, import-from-mr section (Q11): a "Time limits" bullet. `fetch` has no overall limit. GitLab requests time out at 30 s each, with page caps of 100 commit pages and 20 discussion pages. The GitHub `gh` calls set no timeout; the 30 s limit applies only to the REST fallback; GitHub list reads stop silently after 10 pages.

## Name check

- Run 403 sample (`random.Random(403)`): 288 exports, 0 unnamed, checked before run 403 started.
- Run 404 sample (`random.Random(404)`: `coauthor-reconcile.ts`, `known-agents.ts`, `agent-observation.ts`, `pi-hooks.ts`, `code-knowledge-recall.ts`, `session-share.ts`, `remove.ts`, `codebase-cmd.ts`): 66 exports, 0 unnamed, checked after the run 403 fixes and before run 404 started.

## Validation

- Prompt for run 404 (`build_prompt.py 404`) differs from run 403 on line 4 only (checked with `diff`).
- `validate_kb.py` after the run 403 fixes: all links valid (945 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 402 (91.7%) and run 403 (75.0%) are not a pair. Run 403 is below 80%, so runs 403 and 404 are not a pair either.
- The pair candidates are now runs 404 and 405. Run 404 started in the background (seed 404) under `caffeinate -i`, after the run 403 fixes.
