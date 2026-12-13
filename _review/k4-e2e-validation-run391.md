# K4 end-to-end validation, run 391 (2026-12-13)

**Result: 33.3% strict (4 of 12: CORRECT 3, BOUNDARY_OK 1; PARTIAL 3, NOT_IN_KB 4, INCORRECT 1). 41.7% if Q1 counts as correct; 58.3% if Q1, Q4 and Q11 all count. Run 391 is below 80%, so runs 390 and 391 are not a pair (run 390 was 75.0%, run 389 was 83.3%). The next pair candidates are runs 392 and 393.**

## Set

- Sample: `random.Random(391)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `openclaw-hooks.ts`, `dashboard.ts`, `skill-health.ts`, `scope-selection.ts`, `enrich-with-ai.ts`, `session-analytics.ts`, `contribute.ts`, `dashboard-html.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 01:36:33, split ok, done 01:39:01 (+07). One pipeline in the run directory.
- Prompt: `build_prompt.py 391` differs from the run 390 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with the cited lines read and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `calculateSkillHealth` (`src/skill-health.ts:21`) | PARTIAL | The formula is right: usage up to 60 points (`:28-29`), freshness up to 40 (`:31-33`). The answer omits the zero-count guard. When `totalCount` or `maxCount` is 0 the score is 0, even for a fresh skill (`:26`). |
| 2 | `generateFilename` (`src/contribute.ts:136`) | CORRECT | The slug rules, the 50-character cap, the `session-notes` default, and the date and random suffix all match `:136-147`. |
| 3 | `attributeByRepo` (`src/session-analytics.ts:32`) | NOT_IN_KB | The answer says the KB does not describe the attribution. The code documents it (`:26-31`): each session is attributed to a repo through `repoKeys`, worktrees count as the repo, totals are grouped by `repoLabel`, and the result is sorted by total tokens, then sessions (`:67-69`). |
| 4 | `writeEnrichResult` (`src/enrich-with-ai.ts:305`) | PARTIAL | The answer says the KB does not settle whether the function is exported. `export async function` at `:305` settles it, as it did for `pruneMonthlyLogs` in run 389 Q1. Its manifest and `_domains.json` description (`:305-318`) are correct. |
| 5 | `calculateTeamHealth` callers | NOT_IN_KB | The only production caller is `generateDigest` (`src/digest.ts:523`). `src/__tests__/usage-tracking.test.ts` also calls it, but a test is not a production caller. The KB does not name the caller. |
| 6 | `saveScopeSelection` callers | CORRECT | `src/roles-cmd.ts:333` (inside `rolesSet`, `:267`), `src/projects-cmd.ts:156` (inside `projectsSet`, `:116`), and `src/dashboard/distribution.ts:235` (in `saveRoles`) and `:241` (in `saveProjects`). |
| 7 | `buildFallbackManifest` (`src/enrich-with-ai.ts:154`) | NOT_IN_KB | The null return is settled by the code: `slugs.length === 0` returns null at `:167`, where no module or component name passes `isSafeSlug` (`:159-165`). The answer described the allowed inputs only vaguely, and the KB did not give the null return. |
| 8 | `EVENT_MAP` | INCORRECT | The writer sampled `src/openclaw-hooks.ts`, which defines its own `EVENT_MAP` at `:86` (five OpenClaw event keys mapped to teamai events). The answer described the constant at `src/hook-dispatch-cli.ts:403` and claimed the name appears only there, which is false. |
| 9 | `contribute --scope project` with no workspace config | CORRECT | The command exits 0 and logs the error at `src/contribute.ts:381` (the `project` branch, `:377-384`); `InstallScopeSchema` accepts `project` (`src/types.ts:94-96`). Nit: the answer said the KB does not settle whether `project` is accepted, but `17_:108` and `34_:777` say so. |
| 10 | `removeOpenClawHookEntry` | NOT_IN_KB | On an invalid config it logs a warning and keeps the entry (`src/openclaw-hooks.ts:886-889`). The answer's pointer, `src/local-agent.ts:7488-7489`, is the A2A control removal (`removeOpenClawA2aControlHooks`), not this function. |
| 11 | `buildTeamHookPluginSource` timing | PARTIAL | The bounds are accurate: `OPENCLAW_MAX_HANDLER_MS` is 600000 (`:415-416`), applied as `timeoutMs` at `:505` and `:510`, and the team-hooks run ends 10 s earlier (`TEAM_HOOKS_TIMEOUT_MS`, `:438`). The answer says the files do not show what happens past the limit, but the code comment at `:415` says a `before_tool_call` handler fails closed past it (and `:425-426` says OpenClaw blocks a call whose handler fails). The answer omitted a settled behaviour. |
| 12 | SSE latency under heavy load | BOUNDARY_OK | No measurement exists in the code, so no latency can be stated. The answer's reference points are accurate: the 1 s stat poll (`src/dashboard.ts:142-144`) and the KB's "within 1 s" lines (`12_:192`, `12_:207`). It omits the 200 ms debounce (`src/dashboard.ts:124-131`) and the comment that FSEvents once went unreported for over 20 s (`:137-140`). |

Totals: CORRECT 3 (Q2, Q6, Q9); BOUNDARY_OK 1 (Q12); PARTIAL 3 (Q1, Q4, Q11); NOT_IN_KB 4 (Q3, Q5, Q7, Q10); INCORRECT 1 (Q8). Strict pass is 4 of 12, 33.3%.

## Judgement calls

- Q11 is PARTIAL, not NOT_IN_KB. The timing bounds are right and are the core of the question; the missing part is the fail-closed behaviour that the code comment states. Read as NOT_IN_KB, the score is unchanged (33.3%).
- Q1 and Q4 are PARTIAL. Each omits a settled fact, and neither makes a false claim about the code. Read as CORRECT, each adds one pass (41.7%).
- Q4's false claim is about the KB, not the code, so it is PARTIAL, not INCORRECT (the same reading as run 390 Q4). Read as INCORRECT, the score stays at 33.3%.
- Q8 is INCORRECT because the answer made a false claim about the code: it said the constant appears only at `hook-dispatch-cli.ts:403`.
- Q3 and Q10 are NOT_IN_KB: the code documents the attribution and the invalid-config path, and the KB stated neither.

## KB fixes (applied after run 391 grading, before run 392 started)

- `12_Dashboard_Design.md`, steps 2 and 3 (Q12): the 200 ms debounce (`src/dashboard.ts:124-131`), and the observed lag of over 20 s (comment at `:137-140`).
- `32_Module_Detail_Root_A.md`, the "Fallback manifest" bullet (Q7): returns null when no module or component name passes `isSafeSlug` (`:159-167`); components come from the module names, or from the component names when there are no modules (`:165`).
- `32_Module_Detail_Root_A.md`, the "Result write" bullet (Q4): `writeEnrichResult` is exported (`src/enrich-with-ai.ts:305`).
- `33_Module_Detail_Root_B.md`, the openclaw-hooks names line (Q8): the `EVENT_MAP` at `src/openclaw-hooks.ts:86-92`, a different constant from the one at `src/hook-dispatch-cli.ts:403`.
- `33_Module_Detail_Root_B.md`, the openclaw-hooks names line (Q10): an invalid config makes `removeOpenClawHookEntry` warn and keep the entry (`:886-889`); A2A control hooks are removed by `removeOpenClawA2aControlHooks` (`src/local-agent.ts:7488`).
- `33_Module_Detail_Root_B.md`, the team-hooks plugin timing bullet (Q11): replaces the sentence that said the files do not show the behaviour past the limit with the code comments' statement (`src/openclaw-hooks.ts:415`, `:425-426`).
- `34_Module_Detail_Root_C.md`, the "Skill score" bullet (Q1): a zero `totalCount` or `maxCount` returns 0 (`src/skill-health.ts:26`).
- `34_Module_Detail_Root_C.md`, a new "Repo attribution" bullet after `renderHourSparkline` (Q3): `attributeByRepo`'s rules (`src/session-analytics.ts:26-31`, `:46-48`, `:67-69`).
- `34_Module_Detail_Root_C.md`, the "Team score" bullet (Q5): the only production caller, `generateDigest` (`src/digest.ts:523`).

## Name check

- Run 391 sample (`random.Random(391)`): 53 exports, 0 unnamed. Checked before run 391 started.
- Run 392 sample (`random.Random(392)`): 59 exports, 5 unnamed, all in `member-settings-report.ts` (`MemberSettingLevel`, `MemberSettingSource`, `MemberSettingsReport`, `MemberSettingRow`, `memberSettingLines`). They were named in the `member-settings-report.ts` section of `33_Module_Detail_Root_B.md` before run 392 started. Re-checked: 0 unnamed.

## Validation

- `validate_kb.py` after the last KB edit (the run 392 names): all links valid (933 files checked), AI Quick Reference 81/81, bidirectional 81/81, README index 98/931 (warning), overall 60/100 (not a gate). The count rose from 932 because the run 390 record was added after the run 390 validation.
- Prompt for run 392 (`build_prompt.py 392`) differs from run 391 on line 4 only (checked with `diff`).

## Stop rule

- Runs 389 (83.3%), 390 (75.0%) and 391 (33.3%) contain no pair.
- Run 392 started in the background (seed 392). The pair candidates are runs 392 and 393. Both must reach 80% or more.
