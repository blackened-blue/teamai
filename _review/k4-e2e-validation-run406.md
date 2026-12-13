# K4 end-to-end validation, run 406 (2026-12-13)

**Result: 83.3% strict (10 of 12: CORRECT 9, BOUNDARY_OK 1; INCORRECT 1, NOT_IN_KB 1, PARTIAL 0). 91.7% if Q3 or Q11 counts as a pass; 100.0% if both do; 75.0% if Q2 counts as a partial. Run 406 is at or above 80%. Runs 406 and 407 form a pair only if run 407 also reaches 80% (`_review/k4-e2e-validation-run405.md` is below 80%, so it is not part of a pair).**

## Set

- Sample: `random.Random(406)`, k=8, over the top-level `src/*.ts` candidates. The eight files: `local-agent.ts`, `lint-resource-graph.ts`, `types.ts`, `iwiki-dual.ts`, `recall-log.ts`, `hermes-config.ts`, `scope-selection.ts` and `codebase-wiki-lint.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes. `split.log` is 15 bytes (split ok 12 12).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, in the background (task `bsdcib63e`). Started at 12:13:18 (+07); `pipeline.status` reads `done` at 12:15:19. No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 406` differs from the run 405 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited code line read. Each cited KB line was checked in the run 406 KB copy. `answer-key.md` and `writer-out.txt` were not opened (size check only).

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `computeLintResourceGraph` (`src/lint-resource-graph.ts:60`) | CORRECT | Exported at `:60`. It builds its maps in memory and does no file I/O. Each scope carries a `targetExists` callback (`:47`, used at `:67`, `:85`, `:104`). It returns a `LintResourceGraph` (`:36-41`: `resourceCount`, `relationCount`, `withoutRelation`, `unresolved`) at `:158`. `22_:65` and `33_:653` agree. |
| 2 | `writeSections` (`src/iwiki-dual.ts:158`) | CORRECT | An upstream failure returns early with a warning (`:159-163`). A reply that is not the expected JSON skips every section (`:168-173`). With `review`, each non-empty section is queued as a `codebase-section` (`:177-195`). Otherwise `external-knowledge.md` is written only when a section changed (`:215-217`). Note: the answer left out that the non-review path first creates the sections directory (`:199`). That is a secondary step, and `33_:587` gives it. `22_:60` and `33_:586-587` agree. |
| 3 | `saveScopeSelection` (`src/scope-selection.ts:15`) | INCORRECT | Exported at `:15`, and it never runs pull (doc comment, `:9-12`). It saves the config its caller passes as `updatedConfig` (`:15-20`), then sets `state.lastPullRev = null` (`:22-27`). The answer said it writes `primaryRole`, `additionalRoles` and `resourceProfileVersion` "for roles and projects". Only the caller sets those fields: `roles set` does so at `src/roles-cmd.ts:325-329`, and calls at `:333`. `projects set` sets only `projects` (`src/projects-cmd.ts:145`, call at `:156`). The dashboard's `saveRoles` and `saveProjects` (`src/dashboard/distribution.ts:235`, `:241`) follow the same pattern. The answer's claim is wrong for projects. `17_:571` covers roles and `17_:617` covers projects, so the KB is right. |
| 4 | `hermesContextFileBudget` (`src/hermes-config.ts:23`) | CORRECT | Takes `context_file_max_chars` with `explicit: true` when it is positive (`:31`). Otherwise it returns 20_000 with `explicit: false` (`:34`). On a failure it sets `error` (`:36`). `22_:36` and `33_:258` agree. |
| 5 | Callers of `appendRecallLine` outside its file | CORRECT | The only production caller is `recordRun` in `src/recall.ts`: the dynamic import is at `:886` and the call at `:890`. `recordRun` itself is called at `:1539`, and its closing brace is at `:924`. The KB range `878-935` ran 11 lines past it, and `15_:54` is corrected (see KB fixes). `appendRecallLines` (`src/recall-log.ts:184`) is the batch form, and `34_:87` describes it without naming callers, as the answer said. |
| 6 | Callers of `lintResourceGraph` outside its file | CORRECT | The only production caller is `lintResourceGraphForMember` in `src/codebase-cmd.ts` (`:349-353`, call at `:352`). The lint paths at `:303` and `:323` reach it. `32_:477` and `33_:651` agree. |
| 7 | `parseInstallScope` (`src/types.ts:99`) | CORRECT | Parses through `InstallScopeSchema` (`:94-96`), so `workspace` returns `project`. Any value other than `user`, `workspace` or `project` is refused with `Invalid scope "<value>". Use "workspace" or "user".` (`:102`). `34_:785` and `17_:172` agree. |
| 8 | `DEFAULT_TOOL_PATHS` (`src/types.ts:478`) | CORRECT | The built-in path table, keyed by tool id. The `claude` entry (`:479`) has skills, rules, settings, claudemd, agents and mcp, with `.claude/skills` and `.claude/rules`. Codex has no rules key, and its user-scope `claudemd` is `.codex/AGENTS.md` (`:486-493`). `34_:784` agrees. |
| 9 | `readSoulRules` with no start marker | CORRECT | Returns `null` (`src/hermes-config.ts:172`). It also returns `null` when the end marker is missing or comes before the start. Otherwise it returns the trimmed text between the markers (`:174`), and it only reads the file. `33_:262` agrees. |
| 10 | `lintTeamwiki` with `graph-index.json` missing | CORRECT | Adds a `graph-missing` issue at `high` (`src/codebase-wiki-lint.ts:75-81`). `codebase --lint` exits 1 on any `high` issue (`src/codebase-cmd.ts:314`). The text output is `graph: not checked (graph-index.json missing or corrupt)` (`src/codebase-wiki-lint.ts:254`). The JSON carries `graphHealth: null` (`:194`). `20_:420`, `:433`, `:435` and `:437` agree. |
| 11 | Days a `run` line stays in `recall.jsonl` before `pull` prunes it | NOT_IN_KB | The 30-day constant is right (`src/recall-adoption.ts:665`), and `pull` runs `drainRecallLog` (`src/pull.ts:4216`). But the answer then said the KB does not describe the age test on run lines, so it did not confirm a per-line rule. The code settles it. `retainedLines` judges each unit by its first line's `ts`, and a `run` line is a unit on its own. A unit at least 30 days old is dropped (`src/recall-adoption.ts:834`). Above 5000 lines (`:668`), the oldest remaining units go first, unless they are needed to vote on pending evidence (`:839-845`). So the cap can prune a run line sooner, and the answer did not give it. The KB now says so (see KB fixes). The `15_:97` citation is about `recordRecallQuality`, not retention. |
| 12 | Milliseconds for `lintResourceGraph` on 5,000 resources | BOUNDARY_OK | A timing the code cannot predict. The answer gave no number, said the KB has no timing for it, and cited nothing. |

Totals: CORRECT 9 (Q1, Q2, Q4, Q5, Q6, Q7, Q8, Q9, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 0; NOT_IN_KB 1 (Q11); INCORRECT 1 (Q3). Strict pass is 10 of 12, 83.3%.

## Judgement calls

- Q3 is INCORRECT, not CORRECT. The sentence gives the role fields as what the function writes, "for roles and projects". The function saves whatever config the caller builds, and the projects path sets only `projects`. Read as CORRECT, the score is 91.7%.
- Q11 is NOT_IN_KB, not CORRECT. The 30-day value is right, but the answer declined the per-line rule that the code settles (`:834`), and it left out the 5000-line cap (`:839-845`). Read as CORRECT, the score is 91.7%.
- Q2 is CORRECT with a note. The omitted directory creation (`:199`) is a secondary step, and the KB gives it at `33_:587`. Read as PARTIAL, the score is 75.0%.
- Q5 is CORRECT. The KB range `878-935` ran past `recordRun`'s closing brace (`:924`), but the call site (`:1539`) and the caller claims are right. The range is corrected.

Sensitivity: 83.3% strict; 91.7% if Q3 or Q11 counts as a pass; 100.0% if both; 75.0% if Q2 counts as a partial.

## KB fixes (applied after grading, before run 407 started)

- `23_Module_Index_Root_C.md`, `scope-selection.ts` row (Q3): the caller builds the config and sets the role or project fields. The function saves that config, makes the next pull a full sync, and does not run pull (`src/scope-selection.ts:15`).
- `34_Module_Detail_Root_C.md`, config and constants bullet (Q11): `retainedLines` judges each unit by its first line's `ts` (`src/recall-adoption.ts:789`). A unit at least 30 days old is dropped (`:834`). Above `RECALL_LOG_MAX_LINES`, the oldest remaining units go first, unless they are needed to vote on pending evidence (`:839-845`).
- `15_Additional_Modules_Design.md`, `recordRun` range (Q5): `src/recall.ts:878-924` (the closing brace is at `:924`), not `878-935`.
- `34_Module_Detail_Root_C.md`, `section-patcher.ts` section (name check for seed 407): the types `SectionedMarkdown` (`:22`) and `AnchorMerge` (`:28`), and `mergeWithAnchors` (`:374`) with its merge rules (`:434-462`). No production code calls `mergeWithAnchors`; `src/__tests__/section-merge.test.ts` does.

## Name check

- Run 406 sample (`random.Random(406)`, the eight files above): 357 exports, 30 unnamed, all in `local-agent.ts`. They were named in the `local-agent.ts` section of `33_` before run 406 started, and the re-check reported 0 unnamed.
- Run 407 sample (`random.Random(407)`: `section-patcher.ts`, `webhook.ts`, `codebase-freshness.ts`, `workflow-drive.ts`, `webhook-formatters.ts`, `git-exclude.ts`, `projects.ts`, `known-agents.ts`): 98 exports, 3 unnamed (`SectionedMarkdown`, `AnchorMerge` and `mergeWithAnchors`, all in `section-patcher.ts`). They were named in `34_` before run 407 started, and the re-check reported 0 unnamed.

## Validation

- Prompt for run 406 (`build_prompt.py 406`) differs from run 405 on line 4 only (checked with `diff`).
- Prompt for run 407 (`build_prompt.py 407`) differs from run 406 on line 4 only (checked with `diff` before the run started).
- `validate_kb.py` after the run 406 fixes: all links valid (948 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 406 (83.3%) is at or above 80%. Run 405 (58.3%) is below 80%, so runs 405 and 406 are not a pair, and runs 404 and 405 are not a pair either.
- The pair candidates are runs 406 and 407. A pair needs both at 80% or higher. Run 407 started in the background (seed 407) under `caffeinate -i`, after the run 406 fixes and the naming of the three `section-patcher.ts` exports.
