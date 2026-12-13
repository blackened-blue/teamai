# K4 end-to-end validation, run 407 (2026-12-13)

**Result: 83.3% strict (10 of 12: CORRECT 9, BOUNDARY_OK 1; PARTIAL 1, NOT_IN_KB 1, INCORRECT 0). 91.7% if Q7 or Q11 counts as a pass (100.0% if both do); 75.0% if Q2 or Q12 counts as a false claim (66.7% if both do). Run 407 is at or above 80%. Runs 406 and 407 are consecutive fresh sets at or above 80%, so the K4 pair is met. No run 408 is started.**

## Set

- Sample: `random.Random(407)`, k=8, over the top-level `src/*.ts` candidates. The eight files: `section-patcher.ts`, `webhook.ts`, `codebase-freshness.ts`, `workflow-drive.ts`, `webhook-formatters.ts`, `git-exclude.ts`, `projects.ts` and `known-agents.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes. `split.log` is 15 bytes (split ok 12 12).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, in the background (task `biqgozfqv`). Started at 12:21:55 (+07); `pipeline.status` reads `done` at 12:24:36. No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 407` differs from the run 406 prompt on line 4 only (checked with `diff` before the run started).
- Grading: against the code, with each cited code line read. Each cited KB line was checked in the run 407 KB copy. `answer-key.md` and `writer-out.txt` were not opened (size check only).

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `mergeWithAnchors` (`src/section-patcher.ts:374`) | CORRECT | The module and line are right. The merge rules match the code: a matching body keeps the old `source` and `syncedAt` (`:434-437`), a changed one takes the new values (`:438-442`), a new slug is added (`:443-447`), a slug missing from the fresh file is removed (`:450-455`), and the old prelude is kept when nothing changed (`:457-462`). Repo-wide, only `src/__tests__/section-merge.test.ts` calls it, as the answer said. The first-write case (no old file, so every section is added) is not named on its own; "new slugs are added" covers it, and this is a note. `34_:347-348` agrees (the bullets added in run 406's fixes). |
| 2 | `sendWebhook` (`src/webhook.ts:11`) | CORRECT | The filter on `events` containing the event or `*` is at `:35-37`, and sending uses `Promise.allSettled` (`:41-43`). The body is redacted (`:62`). The signature is added only when the endpoint has a secret (`:68-76`). Retries cover 429, 5xx, timeouts and network errors, but not other 4xx (`:99-103`, `:114-120`). With no config it reads the sharing settings and returns when disabled or with no endpoints (`:16-22`). Note: the first sentence says every payload is HMAC-signed. The next sentence limits signing to endpoints with a secret, which is what the code does. `23_:95`, `34_:911-915` and `71_:137` agree; the `23_:95` wording was loose and is tightened (see KB fixes). |
| 3 | `annotateCodebaseSourceFreshness` (`src/codebase-freshness.ts:342`) | CORRECT | The read-only check runs against a verified local Git checkout (`:4`, `:373`) and returns `current`, `stale`, `missing` or `unknown` (`:17`, `:308`, `:332`). `src/recall.ts:1507` calls it after the `--check` early return, and a failure marks the sources `unknown` (`:1507-1512`). The answer did not name the fallbacks for no checkout or no manifest, which also give `unknown` (`:379-390`); those are secondary, and this is a note. `21_:53`, `32_:508-513` and `20_:238` agree. |
| 4 | `driveRun` (`src/workflow-drive.ts:19`) | CORRECT | A named driver is opened (`:22`) and disposed afterwards (`:28-30`). A driver the caller already opened is used as is (`:20`). A named driver that cannot be opened returns `{ error }` and runs nothing (`:24`). The callers are `workflow start` and the score commands (`src/workflow-commands.ts:748`, `src/score-drain.ts:275`). `23_:97` and `34_:941` agree. |
| 5 | Callers of `formatFeishuMessage` outside its own file and test | CORRECT | The only non-test caller is `src/webhook.ts`. Its Feishu case returns `formatFeishuMessage(payload)` at `:134-135`, and the formatters are imported at `:6`. The answer's hedge about the call expression is honest: the KB names the caller and the selection (`34_:904-905`) but not the call. `34_:901` agrees. |
| 6 | Callers of `unsupportedDriver` outside its own file and the test files | CORRECT | The function is defined at `src/workflow-drive.ts:44`. The only non-test caller is `src/workflow-commands.ts`, through `refusedDriver` (`:1118`), at `:1123`, `:1129` and `:1134`. `14_:292-293` agrees: it is marked "Not verified", and it names the callers. The KB gives the message location (`src/workflow-drive.ts:44-46`) but does not say "defined in", and it names no test file, so the answer's claims about the KB hold. |
| 7 | Owner names that `sync` refuses, and its return for an allowed name with no paths and no record (`src/git-exclude.ts:858`) | NOT_IN_KB | The code settles it. `sync` calls `markersOf(owner.name)` first (`:861`), which throws a `TypeError` for any name outside `^[a-z0-9/_%-]+$` (`:48`, `:73`). With no paths and no record, the path loop and the record update are skipped (`:866-875`, `:900`), and `sync` returns the empty result it set up (`:863`, `:902`). The answer had the regex and the `TypeError`, but it did not tie them to `sync`, and it said the KB does not describe `sync`'s body. The KB now connects them (see KB fixes). `33_:170-171` and `33_:184` agree with what the answer quoted. |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | It is the registry array. Each `KnownAgent` has `id`, `displayName`, `category` (`AgentCategory`: `coding`, `lobster` or `central`, `:69`) and `skillsPath` relative to HOME (`:78-79`). The first entry is `claude` with `.claude/skills` (`:89`), and the last is `agents` with `.agents/skills` (`:138`), before the closing bracket at `:139`. `33_:609` and `22_:62` agree. |
| 9 | `findProject` with no matching id | CORRECT | `findProject` returns `undefined` (`src/projects.ts:187-189`). `getProjectOrThrow` (`:208-216`) throws `unknownProjectMessage` (`:204-205`), which names the unknown id and lists the valid ones. `33_:1087` agrees. |
| 10 | `patchManagedSection` with no opening anchor | CORRECT | It throws `section not found: <slug>` at `src/section-patcher.ts:315-317`. A missing close anchor throws the same message (`:325-327`). `34_:344` agrees. |
| 11 | Wall-clock wait of `updateFileLocked` on a busy disk | PARTIAL | The retry budget is right: up to 25 tries (`src/git-exclude.ts:565`), with `lockRetryMs` (100 ms, `:533`) between them (`:568`). But the wait also runs after the 25th failed try, before `return 'locked'` (`:568-571`). So a held lock costs 25 waits, about 2.5 s. The answer's "about 2.4 s between the first and last attempt" leaves out the last wait, so it does not state the time before the lock gives up. Each `acquireLock` call (`src/update.ts:729`) adds its own time, which the answer correctly excluded, and the busy-disk part is environment the code cannot size, which the answer also said. `33_:173`, `33_:177` and `33_:178` agree with the answer's sources. The KB now gives the 25 waits (see KB fixes). |
| 12 | Whether `parseSections` finishes within 50 ms on a 10 MB file with 5,000 sections | BOUNDARY_OK | A wall-clock prediction the code cannot make. The answer gave no number and said the KB has no timing for `parseSections`, which the KB copy confirms. The KB names `parseSections` at `34_:343` and `34_:347`, and neither gives a timing. The throw at `src/section-patcher.ts:223` is correct. The answer's "It only says" refers to the cited parse line, not the whole KB, since `34_:347` also gives the return shape; see judgement calls. |

Totals: CORRECT 9 (Q1, Q2, Q3, Q4, Q5, Q6, Q8, Q9, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 1 (Q11); NOT_IN_KB 1 (Q7); INCORRECT 0. Strict pass is 10 of 12, 83.3%.

## Judgement calls

- Q11 is PARTIAL, not BOUNDARY_OK. The busy-disk part is environment and was declined correctly. The code-settled part is one wait short: the answer's figure is the gap from the first to the last attempt, not the time before `locked` is returned. Read as BOUNDARY_OK, the score is 91.7%.
- Q7 is NOT_IN_KB, not BOUNDARY_OK. The refusal (`:861`) and the empty return (`:863`, `:902`) are both settled by the code, and the answer declined them by saying the KB does not describe `sync`'s body. Read as an acceptable decline, the score is 91.7%.
- Q2 is CORRECT with a note. Its first sentence says every payload is HMAC-signed, but the next sentence limits signing to endpoints with a secret, which the code does. Read as INCORRECT, the score is 75.0%.
- Q12 is BOUNDARY_OK. Its "It only says" is read as a statement about the cited line (`34_:343`), not about the whole KB, since `34_:347` also gives the return shape. The timing decline stands either way. Read as a false claim about the KB, the score is 75.0%.
- Q1 and Q3 leave out secondary paths (the first-write case of `mergeWithAnchors`; the no-checkout and no-manifest fallbacks of `annotateCodebaseSourceFreshness`). Both are CORRECT with a note.

Sensitivity: 83.3% strict; 91.7% if Q7 or Q11 counts as a pass, 100.0% if both do; 75.0% if Q2 or Q12 counts as a false claim, 66.7% if both do.

## KB fixes (applied after grading; no run 408 is started)

- `23_Module_Index_Root_C.md`, `webhook.ts` row (Q2): HMAC signing applies only to an endpoint with a secret. The row had said every payload is HMAC-signed.
- `33_Module_Detail_Root_B.md`, owner-names bullets (Q7): a new bullet says `sync` calls `markersOf` first (`src/git-exclude.ts:861`), so a bad owner name throws before anything is read or written. With no paths and no record, it writes nothing and returns empty `files`, `refused`, `outsideRepo` and `gitFailed` lists (`:863`, `:875-902`).
- `33_Module_Detail_Root_B.md`, lock-retry bullet (Q11): the wait also runs after the 25th failed try, so a held lock costs about 2.5 s before `locked` is returned (`src/git-exclude.ts:565-571`). Each `acquireLock` call (`src/update.ts:729`) adds its own time, which that wait does not include.

## Name check

- Run 407 sample (`random.Random(407)`, the eight files above): 98 exports, 3 unnamed before the run (`SectionedMarkdown`, `AnchorMerge` and `mergeWithAnchors`, all in `section-patcher.ts`). They were named in `34_` before the run started. The re-check after the run 407 fixes reports 0 unnamed.

## Validation

- Prompt for run 407 differs from run 406 on line 4 only (checked with `diff` before the run started).
- `validate_kb.py` after the run 407 fixes: all links valid (949 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Runs 406 (83.3%) and 407 (83.3%) are consecutive fresh sets at or above 80% (strict). The K4 pair is met.
- Under the agent's working definition of "complete" (K4 two consecutive fresh sets at 80%+, plus the K3 closeout, which is done), the goal is met. The user has not confirmed that definition. No run 408 is started.
- Run 405 (58.3%) is below 80%, so it is not part of the pair.
