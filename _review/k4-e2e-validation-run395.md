# K4 end-to-end validation, run 395 (2026-12-13)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1; PARTIAL 1, INCORRECT 1, NOT_IN_KB 3). 66.7% if Q5 or Q12 counts as a pass; 75.0% if both do. Run 395 is below 80%, so runs 394 and 395 are not a pair. The pair candidates are runs 396 and 397.**

## Set

- Sample: `random.Random(395)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `import-repo.ts`, `import-codebase.ts`, `api-key.ts`, `codex-team-hooks.ts`, `session-analytics.ts`, `resource-relations.ts`, `roles-cmd.ts`, `codebuddy-team-hooks.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 02:07:33, split ok, done 02:09:32 (+07). One pipeline in the run directory.
- Prompt: `build_prompt.py 395` differs from the run 394 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with the cited lines read and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `previewRepoImport` (`src/import-repo.ts:266`) | CORRECT | Exported. It is the dry run of a repo import: it reads the last-sync record, whether `.git` exists and the remote head, logs one `[dry-run] Would import ...` line, and writes no evidence. |
| 2 | `publishStaging` (`src/import-codebase.ts:460`) | INCORRECT | Exported. Correct: a different published source throws `differentSourceError` (`:525-527`), and the enrichment carry-over applies to the same source (`:543-556`). Wrong: "moves an old legacy slug's evidence when one is named". The move needs a legacy copy of the same source (`:475-482`) and an absent new evidence directory (`:476`); otherwise it warns or leaves the copy in place (`:485-498`). The answer repeated `06_:122`, which had the same over-general rule, so it is a repeated wrong KB line (run 344 Q5, run 351 Q3). Read as PARTIAL (omitted conditions), the score is the same. |
| 3 | `saveApiKey` (`src/api-key.ts:49-57`) | CORRECT | Trims the key, throws `API key must not be empty` for a blank one, creates the directory, writes the key with a trailing newline at mode 0600, then calls `chmodSync` to 0600. The answer omitted the trailing newline, a secondary detail (run 394 Q1 and Q4 precedent). |
| 4 | `reconcileCodexDispatchers` (`src/codex-team-hooks.ts:199`) | CORRECT | Exported. One dispatcher group per event, with the largest timeout: 600 by default and 1 for SessionEnd (`defaultTimeout`, `:79-81`). It skips project roots that no longer exist, and writes nothing when no group is needed and the file is missing. |
| 5 | `resolveApiKey` callers | PARTIAL | Production callers: `src/init.ts:1022` and `:1035`, `src/local-agent.ts:1093`, `src/pull.ts:180`. The answer named `src/init.ts:1035` and said it was the only other caller the KB names, and that the backfill note does not name its module. Naming one of several callers is accepted (run 342, 393 and 394 Q6 precedent), but the claim about the KB is false: `59_Deep_Branches_Round15.md:83-85` names `resolveApiKey()` at `src/local-agent.ts:1093`. A false claim about the KB alone is PARTIAL (run 390 Q4). `32_:206` now lists all four call sites. |
| 6 | `runCodexDispatcher` caller | CORRECT | Its only caller is `src/index.ts:1499-1500`, which the answer named. |
| 7 | `normalizeTargetPath` (`src/resource-relations.ts:112`) | NOT_IN_KB | The refusals are right (empty, absolute, drive-letter, `..` escapes, no resource kind; `:113-119`). For the allowed input the answer declined the return. The code returns `skills/hai/deploy`: a skill path loses its `/SKILL.md` ending (`:125-127`). The KB line `34_:179` did not state it; now added. |
| 8 | `DECLARABLE` (`src/resource-relations.ts:64`) | NOT_IN_KB | Not exported, so the name check cannot see it, and the KB had no text for it. It holds, for each source kind (`rule`, `doc`, `learning`) and relation, the resource kinds that relation may point at. The answer said so honestly. |
| 9 | `runCodebuddyTeamHook` (`src/codebuddy-team-hooks.ts:152`) | CORRECT | An invalid gate writes `teamai: invalid CodeBuddy project hook gate` to stderr and returns 1 (`:159-163`). The decoder returns null for input that is not base64url JSON or fails the schema (`:27-35`). The KB's invalid-gate bullet (`32_:562`) does not name the function, so the answer's account of the KB is accurate. |
| 10 | `dispatchedCodexHooks` (`src/codex-team-hooks.ts:123`) | CORRECT | With no record for the project it returns undefined, and `runsFromCodexDispatcher` (`:118-120`) is then false. |
| 11 | `timeAnalytics` (`src/session-analytics.ts:92`) | BOUNDARY_OK | Neither the KB nor the code gives a duration: it is one pass over the events with no timing bound. The answer declined the millisecond figure without a false claim. It gave no code reference points. |
| 12 | `publishRootManifest` (`src/import-codebase.ts:36-46`, not exported) | NOT_IN_KB | The answer said the KB does not cover `publishRootManifest` or network shares, which is true, and cited `src/codebase-extract.ts:816` for the manifest path, which is correct. The code settles the mechanism: a `.tmp-<pid>-<seq>` copy renamed over the target (`:42-46`), the temporary file removed on failure (`:47-50`), and publishes queued (`:53-55`). The KB did not describe it, so the grade is NOT_IN_KB. The network-share part depends on the filesystem, which the code does not check (see the sensitivity line). |

Totals: CORRECT 6 (Q1, Q3, Q4, Q6, Q9, Q10); BOUNDARY_OK 1 (Q11); PARTIAL 1 (Q5); INCORRECT 1 (Q2); NOT_IN_KB 3 (Q7, Q8, Q12). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q2 is INCORRECT, not PARTIAL. "Moves when named" is a false claim about the code, and the answer repeated the same over-general `06_` line. Read as PARTIAL, the score is still 58.3%.
- Q5 is PARTIAL. Naming one of several callers is CORRECT by precedent (runs 342, 393 and 394), but the answer also made a false claim about the KB. Read as CORRECT, the score is 66.7%.
- Q12 is NOT_IN_KB, because the code settles the temp-file-and-rename mechanism, which the KB did not describe. The network-share part is environment-dependent; read as BOUNDARY_OK, the score is 66.7%.
- Q3 is CORRECT with a note: the omitted trailing newline is a secondary detail (run 394 Q1 and Q4 precedent).
- Q7 is NOT_IN_KB: the refusal half is correct and in the KB; the return for the allowed path is not.

Sensitivity: 58.3% strict; 66.7% if Q5 or Q12 counts as a pass; 75.0% if both do.

## KB fixes (applied after run 395 grading, before run 396 started)

- `32_Module_Detail_Root_A.md`, the `resolveApiKey` caller line (Q5): now lists `src/init.ts:1022` and `:1035`, `src/local-agent.ts:1093` and `src/pull.ts:180`.
- `06_Codebase_Knowledge_Design.md`, item 8 (Q2): the legacy move and the enrichment carry-over are stated with their conditions (`:471-482`, `:543-556`), and the warn-or-leave cases are cited (`:485-498`).
- `34_Module_Detail_Root_C.md`, the resource-relations "Paths" bullet (Q7): the return of `normalizeTargetPath` for a rule, doc or teamwiki path (adds `.md`, `:121-123`), a skill path (strips `/SKILL.md`, `:125-127`) and a learning path (strips `.md`, `:129`).
- `34_Module_Detail_Root_C.md`, a new "Declarations" bullet after "Links" (Q8): `DECLARABLE` (`:64`), what it holds, and the rejection of an undeclared target kind (`:222-229`).
- `33_Module_Detail_Root_B.md`, the import-codebase section (Q12): a `publishRootManifest` bullet (`:36-55`), with the rename, the failure cleanup, the queue, and the rename-atomicity assumption.

## Name check

- Run 395 sample (`random.Random(395)`): 68 exports, 6 unnamed (all in `resource-relations.ts`), named in `34_` before run 395 started (see the run 394 record). Re-checked: 0 unnamed.
- Run 396 sample (`random.Random(396)`): 83 exports, 0 unnamed before run 396 started; still 0 after the KB fixes.

## Validation

- `validate_kb.py` after the run 395 fixes: all links valid (937 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 396 (`build_prompt.py 396`) differs from run 395 on line 4 only (checked with `diff`).

## Stop rule

- Run 394 (83.3%) and run 395 (58.3%) are not a pair.
- Run 395 is below 80%, so the next pair is runs 396 and 397. Run 396 started in the background (seed 396) at 02:15:57.
