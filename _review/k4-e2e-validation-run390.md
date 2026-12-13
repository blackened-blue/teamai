# K4 end-to-end validation, run 390 (2026-12-13)

**Result: 75.0% strict (9 of 12: CORRECT 7, BOUNDARY_OK 2; PARTIAL 2, NOT_IN_KB 1, INCORRECT 0). 83.3% if Q10 counts as correct; 66.7% if Q11 or Q12 is read as PARTIAL. Run 390 is below 80%, so runs 389 and 390 are not a pair (run 389 was 83.3%). The next pair candidates are runs 391 and 392.**

## Set

- Sample: `random.Random(390)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `rebuild-wiki-index.ts`, `recall-quality.ts`, `coauthor-reconcile.ts`, `package-info.ts`, `projects-cmd.ts`, `roles-cmd.ts`, `packaged-skill-digests.ts`, `member-env.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (checked: the copy has no `_review/`), with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 01:29:22, split ok, done 01:31:30 (+07). One pipeline in the run directory.
- Grading: against the code, with the cited lines read and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `rebuildWikiIndex` (`src/rebuild-wiki-index.ts:34`) | CORRECT | Rewrites `router.md` and `index.md` on every call, from `evidence/code/<dir>/` and `.indices/graph-index.json` (`:153`; the graph gives only the node and edge counts, `:159-160`). Returns at once when `evidence/code` is absent (`:37`). Creates `hot.md` only when it is missing (`:252-254`). The manifest, domains and graph reads skip on failure (`:94-104`, `:109-126`, `:155-162`). |
| 2 | `packageRoot` (`src/package-info.ts:38`) | CORRECT | Resolves the module path with `realpathSync`, falling back to the module path (`:39-46`), and returns `<module dir>/..` (`:48`). The symlink claim is right. |
| 3 | `effectiveRoles` (`src/roles-cmd.ts:180`) | CORRECT | Takes a `LocalConfig` with no scope (`:180`). `roles` is the primary role plus the additional roles, without duplicates (`:189`). `additionalRoles` and `roles` are empty with no primary role (`:182`, `:189`). `source` is `roleAssignment.source`, else `local` with a primary role, else `none` (`:184-186`). Only `roles-cmd.ts` calls it (`:212`, `:278`). |
| 4 | `projectsMembers` (`src/projects-cmd.ts:169`) | PARTIAL | The answer says the KB has no `projectsMembers` symbol. That is false: `33_:1027` names it and describes it. The answer names no module. Its CLI-level description is accurate: the unknown-project warning (`:206`), "No members registered" (`:241`), and the count and names (`:243-247`), sourced to `17_:619-624`. The `22_` module index row did not list `projectsMembers` among its exports, and that row is fixed. |
| 5 | `recordRecallQuality` callers | CORRECT | The only caller is `src/recall.ts:1535`. The call is skipped when `TEAMAI_RECALL_DISABLED` is `1` or `--dry-run` is set (`:1533`). `src/contribute-check.ts:438` calls only the read side. |
| 6 | `reconcileCoAuthorForConfig` callers | CORRECT | Only `src/pull.ts` calls it (`:5184` import, `:5186` call). The definition is `src/coauthor-reconcile.ts:535`. |
| 7 | `spliceCodexAttribution`, `enabled=false`, no top-level key | NOT_IN_KB | The KB gives only the call (`32_:438`). The code settles the output: with `enabled` false and no top-level key, it inserts `commit_attribution = ""` at the end of the region before the first table (`src/coauthor-reconcile.ts:433-447`), and edits only that head. The answer's "KB does not say" is honest. Its claim that `config.toml` and `commit_attribution` are not mentioned anywhere is broad, since `config.toml` appears as a file in other sections, but the splice details are absent. `32_:438` is fixed. |
| 8 | `PACKAGED_SKILL_DIGESTS` (`src/packaged-skill-digests.ts:12`) | CORRECT | The header says it is generated from git history and must not be edited by hand (`:7-10`). It maps each skill to a map from relative path to the sha256 digests of every shipped version. |
| 9 | `readRecallQuality`, missing or stale cache | CORRECT | `readCache` returns null when the file is missing (`:63`) and when `updatedAt` is older than the 24 h `CACHE_TTL_MS` (`:34`, `:71-73`). It never deletes the file. `readRecallQuality` returns null for a null cache (`:151-154`). |
| 10 | `coAuthorLocalSettingsFiles`, managed-strip file that does not parse as a JSON object | PARTIAL | The answer gives `{ kind: 'unreadable', file }` for invalid JSON, which is correct (`src/coauthor-reconcile.ts:514-518`). It declines the case of valid JSON that is not an object, such as an array. The question covers that case ("does not parse as a JSON object"). `readJsonObject` reports a non-object as invalid (`src/utils/fs.ts:339-341`), so the code gives `unreadable` there too. `32_:444` is fixed. |
| 11 | `memberEnvironment` timing, 10,000 keys and 50 files | BOUNDARY_OK | The code has no timer and no size bound, so no duration can be stated. The answer declines and gives accurate reference points: each `env.sh` is read and its exports recorded (`src/member-env.ts:79-84`). The answer omits two things: the lookup also returns undefined for values teamai's `env.sh` exported, which is the main rule (`:93-103`), and the read covers the home, the data home and every project partition's `env.sh` (`:31-42`). `33_:776` is fixed. |
| 12 | `applyCursor` and the Cursor CLI's trailer | BOUNDARY_OK | Whether the Cursor CLI stops adding its trailer cannot be settled from the code. The answer declines. Its reference points are accurate: `CURSOR_TOOLS` is `{'cursor'}` (`:64`), and `reconcileCoAuthorForConfig` applies the intent to each file (`:535`, `:604`). It omits the code comment that the setting is best-effort, because the local executor may ignore it (`:58-62`). `32_:433` is fixed. |

Totals: CORRECT 7 (Q1, Q2, Q3, Q5, Q6, Q8, Q9); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 2 (Q4, Q10); NOT_IN_KB 1 (Q7); INCORRECT 0. Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q10 decides the pair. The question covers a file that does not parse as a JSON object, and the code reports every such file as `unreadable`. The answer declines the non-object case. Read as CORRECT, the score is 83.3%. The strict grade is PARTIAL.
- Q4 is PARTIAL, not INCORRECT. Its false claim is about the KB, not the code, and the behaviour it describes is accurate. Read as INCORRECT, the score stays 75.0%.
- Q11 and Q12 are BOUNDARY_OK. Each omits a note the code settles, but gives accurate reference points and no false claim. Read as PARTIAL, either one gives 66.7%.
- Q7 is NOT_IN_KB. The code settles the splice output, and the KB had only the call.

## KB fixes (applied after run 390 grading, before run 391 started)

- `22_Module_Index_Root_B.md`, the `projects-cmd.ts` row (Q4): `projectsMembers` added to the exports.
- `32_Module_Detail_Root_A.md`, a new Codex splice bullet after the Codex write bullet (Q7): what `spliceCodexAttribution` edits and returns for each `enabled` value (`src/coauthor-reconcile.ts:414-448`).
- `32_Module_Detail_Root_A.md`, a new Cursor write bullet after the Tool scope bullet (Q12): what `applyCursor` writes, when it throws, and the best-effort caveat (`src/coauthor-reconcile.ts:58-62`, `:465-491`).
- `32_Module_Detail_Root_A.md`, the Project settings files bullet (Q10): the non-object case (`src/utils/fs.ts:339-341`, `src/coauthor-reconcile.ts:516-518`).
- `33_Module_Detail_Root_B.md`, the `memberEnvironment` bullet (Q11): it passes the data home to `memberEnvironmentAt`, which reads every `env.sh` listed above (`src/member-env.ts:58`, `:79-84`).

Not applied: the Q1 note that the graph gives only the node and edge counts. The answer's description is substantially right.

## Name check

- Run 390 sample (`random.Random(390)`): 30 exports, 0 unnamed. Checked before run 390 started.
- Run 391 sample (`random.Random(391)`): 53 exports, 0 unnamed. Checked after the run 390 fixes, before run 391 started.

## Validation

- `validate_kb.py` after the run 390 fixes and names: all links valid (932 files checked), AI Quick Reference 81/81, bidirectional 81/81, README index 98/930 (warning), overall 60/100 (not a gate).
- Prompt for run 391 (`build_prompt.py 391`) differs from run 390 on line 4 only (checked with `diff`).

## Stop rule

- Run 389 (83.3%) and run 390 (75.0%) are not a pair.
- Run 391 started in the background (seed 391). The pair candidates are runs 391 and 392. Both must reach 80% or more.
