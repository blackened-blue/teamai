# K4 end-to-end validation, run 369 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1). Sensitivity: 66.7% if Q11's side claim is read as outside the question; 75.0% if Q3 counts as correct; 83.3% if Q1, Q2 and Q7 are read leniently.**

## Set

- Sample: `random.Random(369)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `tool-instances.ts`, `import-repo-list.ts`, `tool-registry.ts`, `hook-command.ts`, `skill-owned-files.ts`, `enrich-with-ai.ts`, `review-store.ts`, `bootstrap.ts`. The seed-368 list was reproduced first.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 351 template with only the rule-1 file list changed (`diff`: line 4 only). Built from `writer-template-run351.txt`, because run 368's prompt file was no longer on disk. Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, no stderr.
- Pipeline: the round scripts were rebuilt in `/tmp/k4/tools` from the session transcript (`pipeline.sh` with the `claude-retry.sh` wrapper, as in runs 362 to 368). Started 17:23:07, split ok 12 12, done 17:25:33 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and the raw writer output were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `importFromRepoList` (`import-repo-list.ts:61`) | PARTIAL | Exported. Concurrency defaults to 3 and the throw for a value that is not a safe integer of at least 1 are right (`:63-66`). The caller `src/import.ts:191` is right. Omitted: the dry-run mode, which previews each entry and starts no run (`:83-99`), and its return kinds (`{ kind: 'preview', summary, failed }` at `:98`, `{ kind: 'run', end }` at `:111`). Also omitted: org entries are skipped with a warning (`:72-75`), and entries are sorted by priority (`:81`). "Whitelist YAML" is not the code's term; the list is read by `loadRepoList` (`:68`). Fixed in `22_` and `33_`. |
| 2 | `ownedSkillFiles` (`skill-owned-files.ts:35`) | PARTIAL | Exported. The digest map, the sha256 digests (`:23-25`, `:38-40`), the built-in stub digest (`:42-50`) and `PACKAGED_SKILL_DIGESTS` (`packaged-skill-digests.ts:12`) are right. Omitted: the optional `paths` argument, which narrows the result to those relative paths (`:35`, `:39`, `:42`). Fixed in `15_`. |
| 3 | `groupFactsByModule` (`enrich-with-ai.ts:123`) | NOT_IN_KB | The module and the behaviour are right: non-relation facts grouped by the first path segment (`:126-131`). The answer says the KB does not state that the function is exported; the code has `export function` at `:123`. The KB's grouping line (`32_:1051`) names no export status, so the gap is in the KB. Fixed in `32_`. |
| 4 | `computeReviewId` (`review-store.ts:75`) | CORRECT | SHA-1 of `file\|section\|ts`, first 12 hex characters, empty string for an absent section (`:75-84`). `appendPendingReview` uses it when `partial.id` is absent (`:255`). |
| 5 | callers of `runHookCommand` (`hook-command.ts:21`) | CORRECT | Non-test callers: `bridged-team-hooks.ts:352`, `codex-team-hooks.ts:323`, `codebuddy-team-hooks.ts:181`. A grep of `src/` excluding test files finds no others. |
| 6 | callers of `readSelfModeMarker` (`bootstrap.ts:48`) | CORRECT | The only caller outside `bootstrap.ts` is `init.ts:2070`; `bootstrap.ts:92` is the same file. |
| 7 | `repliesOf` (`enrich-with-ai.ts:396`) | PARTIAL | The refusals are right: non-JSON (`:401-402`) and a schema mismatch (`:405-407`). The allowed return `{ ok: true, replies }` is right (`:409-412`), but the reply shape is incomplete: each reply also carries `name` (`item.name`), and a `text` or `failure` missing from the module's outputs becomes `''`. Fixed in `32_`. |
| 8 | `PENDING_REVIEW_PATH` (`review-store.ts:51`) | CORRECT | Exported constant `'.teamai/pending-review.jsonl'`. `getPendingReviewPath` joins it with `cwd` (`:68-70`). |
| 9 | `decidePendingReview` with no matching id | CORRECT | Returns `undefined` inside `withReviewLock`, before `decide` runs and before any write (`review-store.ts:279-283`, `:287`). `applyReview` turns that into `{ ok: false, reason: 'not found: id=...' }` (`review-cmd.ts:183-184`). `removePendingReview` returns `false` (`review-store.ts:294`). |
| 10 | `loadPendingReview` over 10 MB | CORRECT | Throws an `Error` when the file is larger than `MAX_CONFIG_FILE_BYTES`, 10 MB (`review-store.ts:61`, `:182-183`). The code has no fallback. |
| 11 | `walkFiles` timing, 20,000 files on a network mount | INCORRECT | Side claim. The boundary verdict is right: `walkFiles` (`skill-owned-files.ts:94-108`) has no duration, cap or network handling, and the answer gives no number. But the answer says `walkFiles` is the walker that `ownedSkillFiles` uses. It is not: `ownedSkillFiles` (`:35-53`) does not call it. Its callers are `removeOwnedFiles` (`:203`) and `builtin-skills.ts:359`. The KB range `:94-114` ran past the function's end (`:108`); fixed in `15_`. BOUNDARY_OK if the side claim is excluded. |
| 12 | `bootstrapSelfMode` against a session-start hook timeout on a slow network | BOUNDARY_OK | No figure is given for `bootstrapSelfMode`, and the answer says the KB does not show it inside the session-start hook. The code sets a 4,500 ms cap for foreground session-start handlers (`hook-handlers.ts:74`) and 120,000 ms for the detached pull (`:109`). Those caps wrap only handler execution (`hook-dispatch.ts:233-240`). The dispatcher receives `localConfig` already loaded (`:107`, `:240`), and the config path can reach `bootstrapSelfMode` through `selfHealAndReadPartition` (`config.ts:1223-1230`, `:1292-1304`). No code cap bounds that load. The answer's 60 s figure is the dispatcher's fallback for a registration without `timeoutMs` (`hook-dispatch.ts:125`, `:233`); it is not false. |

Totals: CORRECT 6 (Q4, Q5, Q6, Q8, Q9, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 3 (Q1, Q2, Q7); NOT_IN_KB 1 (Q3); INCORRECT 1 (Q11). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q3 is NOT_IN_KB, not PARTIAL: the module and the behaviour are right, and the gap is the export status, which the KB does not state and the code does.
- Q11 is INCORRECT on a side claim, not on the verdict: the answer attributes `walkFiles` to `ownedSkillFiles`, which does not call it. 66.7% if counted BOUNDARY_OK.
- Q12 is BOUNDARY_OK: no code cap is shown to bound the config load that can run `bootstrapSelfMode`, and the answer gives no figure for it.

## KB fixes (this round)

- `22_Module_Index_Root_B.md` (the `import-repo-list.ts` row): the dry-run preview, org skip, and "repo-list" wording instead of "whitelist" (Q1).
- `33_Module_Detail_Root_B.md` (before the concurrency bullet): the dry-run mode and the return kinds (Q1).
- `15_Additional_Modules_Design.md`: the optional `paths` argument of `ownedSkillFiles` (Q2); the `walkFiles` range `:94-108` (Q11).
- `32_Module_Detail_Root_A.md`: `groupFactsByModule` is exported (Q3); a reply-shape bullet for `repliesOf` (Q7).
- `23_Module_Index_Root_C.md` (the `skill-owned-files.ts` row): the names `OwnedSkillFiles` and `skillsGuardBase` (name check).

These fixes were applied after the answerer finished and before run 370 started, so run 370 measures them.

## Name check

- Eight sample files: 117 exports, 2 unnamed before (`OwnedSkillFiles`, `skillsGuardBase`, both in `skill-owned-files.ts`), 0 after.
- Global unnamed count: 227 before, 225 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py` after the fixes: all links valid (912 `.md` files, `_review/` included); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 369 (58.3%) is below 80%, so runs 368 and 369 are not a pair. The next pair candidates are runs 370 and 371; both must reach 80%.
