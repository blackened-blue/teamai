# K4 end-to-end validation, run 367 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 8, BOUNDARY_OK 1). Sensitivity: 83.3% if any one of Q3, Q4 or Q7 counts as correct; 100% if all three do.**

## Set

- Sample: `random.Random(367)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `bootstrap.ts`, `post-pull.ts`, `shared-instruction-source.ts`, `omp-hooks.ts`, `api-key.ts`, `workflow-published-runs.ts`, `import-from-repo.ts`, `dry-run-guard.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is run 366's with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), with `--allowedTools Read Grep Glob`.
- Pipeline: started 13:47:28, split ok, done 13:49:26 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key (`answer-key.md`) was not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `bootstrapSelfMode` (`bootstrap.ts:253`) | CORRECT | Exported from `bootstrap.ts`. A non-dry run needs `provider.isAuthenticated()`; without it the plan is null and the result is `skip` (`:134-145`, `:281`). A held lock gives `skip` (`:266-273`); a config written by a concurrent run gives `already` (`:277`). It writes the local config (`:290`), resets `lastPullRev` (`:292-299`), seeds tool dirs and injects hooks inside try blocks (`:303-`), and registers the member (`:352-354`). |
| 2 | `runDeclaredPostPull` (`post-pull.ts:73`) | CORRECT | Exported. It is step 7, the last step of `pull` (`pull.ts:4448-4453`). No team config, no declared script, or a missing file returns (`:83`, `:86`, `:90-94`). Errors are logged as `postPull: skipped` and the pull goes on (`:109-111`). A script past the budget is detached and logged as orphaned and still running (`:199-202`). Omitted: the `interactive` stdio choice (`:174`) and the team env (`:104-106`). Neither changes what the function does to the pull. Nit: a script that exits non-zero is logged as `postPull: exited <code>` (`:209-216`), not as `skipped`. The KB line is fixed; the pull goes on in both cases, so this is not counted. |
| 3 | `existingSharedInstructionDirs` (`shared-instruction-source.ts:38`) | PARTIAL | Exported. The ENOENT-only absence and the thrown errors are right (`:45-47`). Omitted: the return value. It returns the names of the directories that exist, `SharedInstructionSourceDir[]`, `agentsmd` first when present (`:52-55`, `:62-64`). The answer said the KB does not state the return shape; the KB gave only the order (34_:444). Fixed. Same pattern as run 366 Q3. |
| 4 | `resolveApiKey` (`api-key.ts:30`) | INCORRECT | The answer's order (token, then key, each trimmed and non-empty, then the file, then null) is right for the normal cases. The code is `TEAMAI_API_TOKEN || TEAMAI_API_KEY` (`:31`). A token that is non-empty but blank is selected by `||`, fails the trim check (`:33`), and the key file is read. `TEAMAI_API_KEY` is never tried. The answer's chain would try it, so its result is wrong when the token is blank and the key is set. The answer repeated 32_:200, which had the same gap. Fixed. Judgement call: the blank-token case is not in the question. Counted as correct, this item is CORRECT. |
| 5 | callers of `previewSelfBootstrap` (`bootstrap.ts:229`) | CORRECT | The only caller outside `bootstrap.ts` is `config.ts:1382-1383`. |
| 6 | callers of `shadowedSharedInstructionFiles` (`shared-instruction-source.ts:77`) | CORRECT | The only caller is `doctor-delivery.ts:2935`. |
| 7 | `dryRunRefusal` (`dry-run-guard.ts:197`) | PARTIAL | Correct: it refuses any path not in `DRY_RUN_PREVIEW` (`:219`), refuses `ci extract-mr --output` (`:203`), and returns `undefined` for an allowed path. Omitted: the exemption flags. `--from-iwiki` is exempt with `--from-org`, `--from-repo` or `--from-repo-list` (`:205-209`). `--from-tools` and `--from-claude` are exempt with `--from-mr` or `--dir` (`:213`, `:215`). The answer said "unless the required flags are given" and named none. The KB line 32_:1017 said "refuses only the paths it names", which is wrong (`:219`). The answer followed the fuller account at 32_:1024, which is right. Fixed. Judgement call: counted as correct, this item is CORRECT. |
| 8 | `SHARED_INSTRUCTION_SOURCE_DIRS` (`shared-instruction-source.ts:17`) | CORRECT | `['claudemd', 'agentsmd'] as const`; `agentsmd` is preferred and wins a name conflict (`:21-26`). |
| 9 | `readSelfModeMarker` (`bootstrap.ts:48`) | CORRECT | Missing file: `readFileSafe` returns null (`utils/fs.ts:198-204`), so the result is null (`:52`). Empty content: null (`:52`). Malformed YAML: the parse throws inside the try and the result is null (`:54-62`). A caller cannot tell the cases apart. |
| 10 | `readSnapshot` (`workflow-published-runs.ts:148`) | CORRECT | Missing file: the read's `.catch` gives undefined (`:149`, `:151`). `parseSnapshot` rejects: a debug line and undefined (`:152-157`). Not exported (no `export` at `:148`). `list` skips an undefined snapshot (`:118-124`). |
| 11 | `runPostPull` wait (`post-pull.ts:167`; `POST_PULL_BUDGET_SEC` at `:48`) | CORRECT | The code settles no duration. The answer gives the 90 s wait bound (`POST_PULL_BUDGET_SEC`, `:193`), says a longer script is detached and logged as still running, and says the pull continues (`:199-202`). This is not a no-figure answer, so the run 343 rule does not apply. |
| 12 | `PublishedRuns.list` (`workflow-published-runs.ts:113`) | BOUNDARY_OK | Type 6. `list` has no cap or timeout (`:113-146`); it reads every snapshot entry under the snapshots directory in one `Promise.all` (`:116-122`). The answer gives no number and says the KB has no timing, which is right. Its other claims hold: empty with no branch worktree (`:114`) or no directory (`:116`); `listHandoffs` calls it (`dashboard/workflow-runs.ts:410`). The answer did not name the second caller, `workflow resume --next` (`workflow-commands.ts:1785`); it did not claim to list all callers. |

Totals: CORRECT 8 (Q1, Q2, Q5, Q6, Q8, Q9, Q10, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 2 (Q3, Q7); NOT_IN_KB 0; INCORRECT 1 (Q4). Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q4 is INCORRECT, not PARTIAL: the answer states a chain (token, then key) that the code does not run when the token is blank. The question's normal cases are right. 83.3% if counted correct.
- Q3 is PARTIAL: the return value is missing, as in run 366 Q3.
- Q7 is PARTIAL: the exemption flags are not named. The KB's fuller account had them. 83.3% if counted correct.
- Q2 is CORRECT: the launch details (stdio, team env) do not change what the function does, and the non-zero exit wording changes only the log line.
- Q11 is CORRECT: the answer gives the 90 s bound and not a duration.
- Q12 is BOUNDARY_OK: no duration is settled and the answer gives none.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: the `resolveApiKey` env rule, with the `||` short-circuit and the blank-token case (Q4); the `dryRunRefusal` summary, which said it refuses "only the paths it names" (Q7).
- `34_Module_Detail_Root_C.md`: the `existingSharedInstructionDirs` return value, `SharedInstructionSourceDir[]`, preferred first (Q3).
- `33_Module_Detail_Root_B.md`: the non-zero script exit log line for `runDeclaredPostPull` (Q2 nit).
- `23_Module_Index_Root_C.md`: the names `SharedInstructionSourceDir` (`shared-instruction-source.ts`) and `Lack` (`workflow-published-runs.ts`), the two unnamed exports of the eight files.

These fixes were applied before run 368 started, so run 368 measures them.

## Name check

- Eight sample files: 40 exports, 2 unnamed before this round (`SharedInstructionSourceDir`, `Lack`). 0 after.
- Global unnamed count: 240 before, 238 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py`: all links valid (910 files; the validator walks the whole KB, `_review/` included); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 367 (75.0%) is below 80%, so runs 366 and 367 are not a pair. The next pair candidates are runs 368 and 369; both must reach 80%.
