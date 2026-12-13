# K4 end-to-end validation, run 351 (2026-12-11)

**Result: 33.3% strict (4 of 12).** Sensitivity: 50.0% if Q1 and Q4 count as correct; 58.3% if Q1, Q4 and Q6 do.

## Set

- Sample: `random.Random(351)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `review-cmd.ts`, `recall-log.ts`, `import-from-repo.ts`, `hook-fast-path.ts`, `source.ts`, `exclude.ts`, `hook-dispatch.ts`, `skill-use.ts`.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 349 template with only the file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, limited to Read, Grep and Glob.
- Pipeline: started 21:21:24, done 21:24:00 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `reviewCmd` (`review-cmd.ts:192`) | PARTIAL | Module, `process.cwd()` and the section patcher are right. Omits `--all-apply` (`review-cmd.ts:196-245`). The module entry (`23_:41`) and the section (`34_:194`) lacked it; `20_:478-486` had it. |
| 2 | `appendRecallLines` (`recall-log.ts:184`) | CORRECT | Exported at :184; one batch write under one lock (doc at :183); `appendJsonlBatch` at :185. |
| 3 | `runHookFastPath` (`hook-fast-path.ts:231`) | INCORRECT | "Other cases return full" is false for a skipped hook: `argvVerdict` returns skip when a launcher other than `workflow` is set, and `runHookFastPath` returns `done` (`:237`). Repeated `22_:41` ("handing any other case to the full dispatch"), which was wrong. |
| 4 | `createDispatcher` (`hook-dispatch.ts:206`) | PARTIAL | "For one mode (foreground or background)" omits the default `'all'` (`:215`; type at `33_:308`). The disjoint foreground/background claim is right. Repeated `22_:40` ("for one mode"). |
| 5 | callers of `mergeHookOutputs` | INCORRECT | Said no module other than `hook-dispatch.ts` calls it. `codex-team-hooks.ts:331-332` calls it (dynamic import). The KB is silent on this caller; the answer read silence as "none". |
| 6 | callers of `creditPromptMentions` | PARTIAL | `trackSlashCommand` (`usage-tracker.ts:475`, call at :484-485) is right. Omits `hook-handlers.ts:649-650`. Defining file `skill-use.ts:623` not stated (KB `34_:798` did not give it). |
| 7 | `argvVerdict` (`hook-fast-path.ts:91`) | CORRECT | Refused shapes (extra arguments such as `--bg-only`, `--stdin-file`; `:98-100`). Allowed `post-tool-use` on darwin returns a payload verdict (`:112`). The Windows rule (`:93`) does not apply. |
| 8 | `FULL_DISPATCH_TOOLS` | CORRECT | `hook-fast-path.ts:66`: `copilot`, `agy`, `git`. |
| 9 | `applyOne` (`review-cmd.ts:138`) | CORRECT | Missing-file reason at :155-156. The answer did not mention that the section check (:149-150) runs first; that case was not asked. A refused item stays in the file: `decidePendingReview` writes only when `ok` (`review-store.ts:287`). |
| 10 | `readSourceManifest` (`source.ts:275`) | NOT_IN_KB | Honest answer. Code: ENOENT returns `null` (:281); other read errors throw (:282); invalid JSON (:290) and schema failure (:295) throw. KB `34_:541` said only that unreadable or unparsable records throw. |
| 11 | duration of the detached child | NOT_IN_KB | The code bounds part of it. The `--bg-only` child is exempt from the 7 s hard exit (`index.ts:1540-1541`, `:1549`). Each background handler is capped at 60 s by default (`hook-dispatch.ts:125`, `:233`), and dispatch uses `allSettled`. The child exits at `index.ts:1566`. The answer said the code does not settle it and omitted the cap. The 0.3 s figure is the WMI launch, disclaimed; not counted. |
| 12 | host kill past 60 s, and what it prints | INCORRECT | Repeated `10_:239-240`: "rejects... the process exits 0"; message to debug.log. In the foreground, a 7 s hard exit ends the process with status 0 before the 60 s budget can fire (`index.ts:1544-1550`). The host aborts a hook at about 10 s with `Hook timed out after 10000ms` (error 3003, per the comment at `index.ts:1532-1534`). The 60 s rejection applies only to the detached child (`index.ts:1549`). The logging claim is right: `log.debug` always writes the file, and the console only with `--verbose` (`packages/shared/src/log.ts`). |

Totals: CORRECT 4 (Q2, Q7, Q8, Q9); PARTIAL 3 (Q1, Q4, Q6); INCORRECT 3 (Q3, Q5, Q12); NOT_IN_KB 2 (Q10, Q11); BOUNDARY_OK 0.

## Judgement calls

- Q1 and Q4 are PARTIAL because the omitted mode is material to "what does it do". Read as correct, the score is 50.0%.
- Q11 is NOT_IN_KB because the code bounds the child's handler work. If "not settled" is accepted as boundary ok, the score is 41.7%.
- Q9 is CORRECT because the section check is in a case the question did not ask about.
- Writer key errors: the type 6 keys for Q11 and Q12 said the code does not settle the question. The code settles part of each (the 60 s cap, the 7 s exit and the host's 10 s abort).

## KB fixes (this round)

- `10_Hooks_Design.md:240`: foreground 7 s exit, host ~10 s abort, child exemption.
- `18_CLI_Behaviour_Machine_and_Hooks.md:645`: hard-exit line reference corrected to `index.ts:1549`.
- `22_Module_Index_Root_B.md:40`: `createDispatcher` modes (`all` default). `:41`: a skipped hook returns `done`.
- `23_Module_Index_Root_C.md:41`: `review` lists `all-apply`.
- `33_Module_Detail_Root_B.md:303`: the foreground is force-exited before the 60 s rejection. `:329`: skipped hook returns `done`; child exemption; names `FastHook`, `ArgvVerdict`, `FastPathOutcome`, `recordLoginEnrolment`. The `import-from-repo.ts` section (`:416`) names `ImportMode`, `ImportItem`, `StagedItem`, `ImportedItem`, `ImportEnd`.
- `34_Module_Detail_Root_C.md:194-196`: `--all-apply` bullet; `target.section` check first. `:520`: `skill-use.ts` names `SkillCandidate`, `DeliveredSkillInfo`. `:541`: ENOENT returns `null`; names the other `source.ts` exports. `:798`: `creditPromptMentions` defined at `skill-use.ts:623`, also called from `hook-handlers.ts:649-650`.
- `62_Deep_Branches_Round18.md:76`: `mergeHookOutputs` is also called from `codex-team-hooks.ts:331-332`.

## Name check

- Eight files, 81 exported names. Before the fixes: 18 unnamed (`import-from-repo.ts` 5, `hook-fast-path.ts` 4, `source.ts` 7, `skill-use.ts` 2). After the fixes: 0.

## Validation

- `validate_kb.py`: All links valid (893 files checked). Bidirectional link check: 81/81.

## Stop rule

- Runs 350 (50.0%) and 351 (33.3%) are not a pair. The next pair candidates are runs 352 and 353.
