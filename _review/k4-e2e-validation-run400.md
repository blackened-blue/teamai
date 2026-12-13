# K4 end-to-end validation, run 400 (2026-12-13)

**Result: 75.0% strict (9 of 12: CORRECT 8, BOUNDARY_OK 1; PARTIAL 1, NOT_IN_KB 1, INCORRECT 1). 83.3% if Q3 counts as a pass or Q12 is read on the premise it assumes. 66.7% if Q10's "nothing is written" counts as a false claim. Run 400 is below 80%, so runs 399 and 400 are not a pair. The pair candidates are runs 401 and 402.**

## Set

- Sample: `random.Random(400)`, k=8, over the top-level `src/*.ts` candidates: `hermes-hooks.ts`, `read-gates.ts`, `env-exec.ts`, `uninstall.ts`, `votes.ts`, `code-knowledge-recall.ts`, `read-only.ts` and `openclaw-home.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, run in the background. Started 02:50:12, split ok, done 02:52:42 (+07), per `pipeline.status`. No pipeline `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 400` differs from the run 399 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for the claims each answer relies on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `lastInstructionsSection` (`src/hermes-hooks.ts:61`) | CORRECT | The module is named (`hermes-hooks.ts`), and the description matches the code: it reads `<home>/logs/agent.log` newest line first (`:62-68`) and returns `rendered`, `crowded-out`, `too-long`, `skipped` or `unseen` (`:71-81`). "Not as an exported symbol" describes the KB, which never lists the function as an export. The code exports it at `:61`. KB gap fixed. |
| 2 | `readGateVerdict` (`src/read-gates.ts:75`) | CORRECT | The verdict kinds are `met`, `unanswered` and `blocked` (`:33-36`). Doctor warns for `unanswered` and fails for `blocked` (`src/doctor-delivery.ts:256-262`). The codex branch calls `codexTrustFix` for the fix text (`:85`). `readGateChecks` calls `readGateVerdict` once per gate (`src/doctor-delivery.ts:256-258`). |
| 3 | `envExec` (`src/env-exec.ts:87`) | PARTIAL | The module, the entry signature and the caller (`src/index.ts:870-874`) are accurate. The answer lists two exit-2 cases, a missing `--` and a missing command, but leaves out a third: a word before `--` that is not a flag (`:92`). The KB's exit-code bullet (`18_:256`) has the same gap, and it is fixed. |
| 4 | `withVotesLock` (`src/votes.ts:45`) | CORRECT | It takes `${votePath}.lock` with 25 attempts 100 ms apart (`:51-58`). A mutation that cannot take the lock is not applied and logs a debug line (`:60-63`). It returns `LockedResult<T>` with `acquired`, and `value` when the callback ran (`:63`, `:69`). No caller exists outside `votes.ts` (checked across `src` and `packages`). |
| 5 | Callers of `commandSignalPolicy` outside its file | CORRECT | `src/workflow/drivers/local/local-driver.ts:1502` and `:1577` call it. The call at `src/env-exec.ts:365` is inside the defining file. `32_:1133` says other modules do not call it, which matches. |
| 6 | Callers of `queryCodeKnowledge` outside its file | CORRECT | `src/recall.ts:1343` calls it, and `:15` imports it. The answer's `{ limit: 3 }` is the KB's abbreviation (`15_:49`). The call also passes `wikiRoot`, `depth` and `withheldCodebases`, which the answer does not list. `recall.ts` is the only caller. |
| 7 | `assertNotReadOnly` inputs and return | CORRECT | It throws for `repo.kind === 'http'`, with the operation in the message, and returns nothing for other kinds (`src/read-only.ts:10-16`). `23_:29` lists the refused operations as push, contribute, remove and role setup. `33_:1038` says `projectsAdd` is not refused by a teamai check. |
| 8 | `MAX_DELIVERED_SYNC_IDS` | NOT_IN_KB | The KB does not contain the name (checked by grep), so the answer's search result is accurate. The code defines it at `src/votes.ts:637` as 10, and `stageVotesMerge` keeps the last 10 ids with it (`:798`). The name is not exported, so the name check cannot see it. KB gap fixed. |
| 9 | `openclawBootstrapBudget` for an unparseable `openclaw.json` | CORRECT | The code returns `{ limit: 0, config, error }` when the read is `invalid` (`src/openclaw-home.ts:112`). The host reader is `readJsonObject` in json5 mode (`src/tool-home.ts:76`), which returns `invalid` on a parse error (`src/utils/fs.ts:342-343`). The answer's return value is right, and its hedge that the KB does not name the unparseable case explicitly is accurate. |
| 10 | `recallFeedback --negative` on an unknown document | CORRECT | It exits 0 and warns `Document not found in votes: <docId>` (`src/votes.ts:949-950`). "Nothing is written" holds for the vote counts. A legacy v1 votes file is still rewritten as v2 under the lock, because `loadUserVotes` writes the migration (`src/votes.ts:213-219`, the `migrated` flag at `:184`). `20_:260` said "nothing written" too, and it is corrected. |
| 11 | Hermes section characters after the other plugins' sections | BOUNDARY_OK | The facts are accurate: `HERMES_SECTION_LIMIT` is 4000 (`src/hermes-hooks.ts:40`), an over-long section is skipped and reported (`:37-39`), the shared budget is 8,000 characters or 32 sections (`:49`), and `crowded-out` is reported when it is exceeded (`:76`). The KB gives no size for teamai's section (`33_:272-279`). The count depends on other plugins' sections, which teamai's code does not see, so the answer declined honestly. |
| 12 | Whether a contended `incrementUpvoted` is skipped | INCORRECT | The answer says the call is skipped. The code waits up to 2.5 s and returns `null` only if the lock is still held (`src/votes.ts:51-58`, `:286-289`). The lock is held only while the mutation callback runs (`:66-72`), and every production path takes it per mutation (`src/recall-adoption.ts:487`, `:592`, `src/votes.ts:888`). So a judge's run time does not hold it, and a contended call usually waits a few milliseconds and succeeds. The answer's "the holder's run time does not change the outcome" mixes run time with hold time. KB gap fixed (the lock-hold sentence). |

Totals: CORRECT 8 (Q1, Q2, Q4, Q5, Q6, Q7, Q9, Q10); BOUNDARY_OK 1 (Q11); PARTIAL 1 (Q3); NOT_IN_KB 1 (Q8); INCORRECT 1 (Q12). Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q12 is INCORRECT. The question's premise (a judge holds the lock for its whole run) is not how the code uses the lock. Read on that premise, the answer is right: a holder that keeps the lock more than 2.5 s makes the call return `null`. On the code's per-mutation pattern it is wrong. Read on the premise, it passes: 83.3%.
- Q3 is PARTIAL, not CORRECT, because it omits one of three exit-2 conditions. Read as a summary, it passes: 83.3%.
- Q10 is CORRECT with a note. "Nothing is written" is accurate for the votes. Under a strict reading, the v1 format rewrite makes it a false claim: 66.7%.
- Q1 is CORRECT with a note: the answer names the right module, and "not as an exported symbol" refers to the KB's documentation.
- Q6 is CORRECT with a note: the options object is abbreviated.

Sensitivity: 75.0% strict; 83.3% if Q3 counts as a pass, or Q12 is read on its premise; 66.7% if Q10's "nothing is written" counts as a false claim.

## KB fixes (applied after grading, before run 401 started)

- `33_Module_Detail_Root_B.md`, hermes-hooks section (Q1): `lastInstructionsSection` is marked as exported (`src/hermes-hooks.ts:61`).
- `18_CLI_Behaviour_Machine_and_Hooks.md`, exit codes (Q3): `envExec` exits 2 for a word before `--` that is not a flag (`src/env-exec.ts:92-96`), and for a missing command (`:100-104`).
- `34_Module_Detail_Root_C.md`, votes.ts section (Q8): a `MAX_DELIVERED_SYNC_IDS` bullet (`src/votes.ts:637`, used at `:798`).
- `34_Module_Detail_Root_C.md`, votes.ts section (Q12): the lock is held only while the callback runs (`src/votes.ts:66-72`), so the holder's run time does not matter.
- `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, recall feedback table (Q10): "nothing written" is replaced by "no vote count changes", with the v1 rewrite noted (`src/votes.ts:213-219`).

## Name check

- Run 400 sample (`random.Random(400)`): 67 exports, 18 unnamed at first, all in `env-exec.ts` (5) and `votes.ts` (13). They were named in `32_` (env-exec section) and `34_` (votes.ts section) before run 400 started. Re-run: 0 unnamed.
- Run 401 sample (`random.Random(401)`): 103 exports, 0 unnamed, checked after the run 400 fixes and before run 401 started.

## Validation

- `validate_kb.py` after the run 400 fixes: all links valid (942 files checked), AI Quick Reference 81/81, bidirectional 81/81.
- Prompt for run 401 (`build_prompt.py 401`) differs from run 400 on line 4 only (checked with `diff`).

## Stop rule

- Run 399 (75.0%) and run 400 (75.0%) are not a pair.
- Run 400 is below 80%, so the pair candidates are now runs 401 and 402. Run 401 started in the background (seed 401).
