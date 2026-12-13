# K4 end-to-end validation, run 343

Purpose: a fresh set after the run 342 fixes. Run 343 is 75.0% on the primary grade (9 of 12), below 80%. Runs 342 (83.3%) and 343 do not form a pair, so the next pair candidates are runs 344 and 345. Run 344 started on the knowledge base after the run 343 fixes below.

Re-grade note: an earlier tally of this run gave 83.3% (10 of 12). Re-reading the code for Q4 and Q12 changed two verdicts, so this file replaces that tally. Q12 was a pass there and is a NOT_IN_KB here, for the reason under Sensitivity.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run343.md`). The sample was checked with `random.Random(343).sample(files, 8)` over the 216 files, and it matches the writer's list. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, taken at the start of the answering step. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: as in run 342. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. A correct answer that leaves out a secondary detail is not marked down.

Type 6 rule applied here: a knowledge-boundary question is BOUNDARY_OK only when the code does not settle it. When the code does settle it, the knowledge base's silence is NOT_IN_KB, and the writer key is recorded as wrong.

Chosen files: `src/default-scorers.ts`, `src/opencode-hooks.ts`, `src/todowrite-hint.ts`, `src/dashboard-collector.ts`, `src/member-env.ts`, `src/recall-adoption.ts`, `src/code-knowledge-recall.ts`, `src/pid-monitor.ts`. Seven of the eight produced questions; `dashboard-collector.ts` did not.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:50; 32_Module_Detail_Root_A.md:432, :434, :440 | `queryCodeKnowledge` is in `code-knowledge-recall.ts`, runs BM25 with a graph-neighbour boost, and returns `[]` when no wiki page loads. | `code-knowledge-recall.ts:637` (export); `:645` (`pages.length === 0` returns `[]`). | CORRECT |
| 2 | 1 | 22_Module_Index_Root_B.md:92; 33_Module_Detail_Root_B.md:916, :923 | `resolveMonitorPid` walks up to the first non-shell ancestor. `walkToNonShell` checks at most five levels and returns the last PID reached when none qualifies. | `pid-monitor.ts:226-228` (export); `:191-215` (five-level loop at `:199`; last PID at `:211-215`). | CORRECT |
| 3 | 1 | 21_Module_Index_Root_A.md:75; 32_Module_Detail_Root_A.md:770, :777 | `DefaultScorers` is exported with `NAMES`, `VARIABLES`, `isName`, `shipped`, `problems` and `fillIn`. "It holds the shipped rubrics" is loose: `shipped()` reads `scorers/<name>.md`, and the object does not contain the text. | `default-scorers.ts:156` (object); `:40` (`NAMES`); `:57-65` (`shipped`). | CORRECT (wording nit) |
| 4 | 1 | 23_Module_Index_Root_C.md:31; 34_Module_Detail_Root_C.md:74 | `recallSessions` is exported from `recall-adoption.ts` (citing `:346`) and called from `stats.ts:316`. The KB does not say what it does or returns. | `recall-adoption.ts:634` (export). `:346` is the module index row's anchor line, which is `creditAdoptedDocs`. `stats.ts:316-317` (import and call). The module and caller are right; the behaviour is not in the KB. | PARTIAL |
| 5 | 2 | 33_Module_Detail_Root_B.md:727, :730 | `env-resolution.ts` calls `memberEnvironment`; no other caller is named. | `env-resolution.ts:12` (import), `:131` (call). Other callers in `src/` use `memberEnvironmentWithoutScope`, a different function. | CORRECT |
| 6 | 2 | 34_Module_Detail_Root_C.md:611, :614; 23_Module_Index_Root_C.md:79 | `hook-handlers.ts` imports `shouldSkipTodoWriteHint` in the `todowrite-hint` handler; no call line is given. | `hook-handlers.ts:968` (import), `:970` (call). The in-file call is `todowrite-hint.ts:153`. The module is right. | CORRECT |
| 7 | 3 | 33_Module_Detail_Root_B.md:877, :878 | `assertSafeSlug` refuses an empty slug, one with `/`, `\`, `..`, or an absolute path, with `Invalid agent-hook slug`. An allowed slug returns nothing. It is not exported, and `removeOpencodeAgentHook` calls it first. | `opencode-hooks.ts:548-552` (refusals; `void` return); `:560` (first statement of `removeOpencodeAgentHook`). | CORRECT |
| 8 | 4 | 78_Deep_Branches_Round34.md:44 | `shippedTexts` is a memo in `default-scorers.ts` that `shipped()` fills with each rubric's text. The KB cites `:50-65` and gives no declaration line or type. | `default-scorers.ts:54` (`new Map<DefaultScorerName, string>()`); `:57-65` (`shipped`). | CORRECT (strict: PARTIAL, no declaration line or type) |
| 9 | 5 | 34_Module_Detail_Root_C.md:610 | `readCache` returns `null` when the session's cache file does not exist; the path is `<getSessionStateDir()>/<sessionId>-todowrite-hint.json`. | `todowrite-hint.ts:48-66` (`readCache`); the path helper is `:44-46`. | CORRECT |
| 10 | 5 | 33_Module_Detail_Root_B.md:921, :925 | `getParentPid` returns `undefined` when the parent cannot be read or is not positive; the `ps` run has a 2000 ms timeout. The KB does not separate a missing pid from a failed `ps`. | `pid-monitor.ts:137-142` (`readProcessTable()?.get(pid)?.ppid`, `undefined` unless `> 0`); `:86-98` (a failed `ps` gives `undefined`); `:90` (2000 ms). Both cases return `undefined`. | CORRECT (strict: PARTIAL, each case not stated) |
| 11 | 6 | 34_Module_Detail_Root_C.md:74, :795 | The KB gives no wait time for the votes lock in `creditAdoptedDocs`. It says a mutation that cannot take the lock is not applied. | `votes.ts:45-71` (`withVotesLock`: 25 tries, 100 ms apart, about 2.5 s, then not applied). The writer key says the code does not settle this; it does. | NOT_IN_KB (BOUNDARY_OK if the key's label is accepted) |
| 12 | 6 | 34_Module_Detail_Root_C.md:612; 40_Module_Detail_Scorers_Resources_Utils.md:1146, :1149 | The KB gives no timeout for `todowrite-hint.ts`'s `readStdin`. The KB lists `env-commands.ts` as the caller of the 1000 ms `readStdin` in `utils/hook-stdin.ts`, which is wrong. | `todowrite-hint.ts:98-109` (`for await` with no timer); `:141` (caller adds none). The function waits as long as the host keeps STDIN open. The writer key says the code does not settle this; the function's own behaviour does. | NOT_IN_KB (BOUNDARY_OK if the key's label is accepted) |

Scoreboard:

```
CORRECT:        9 / 12   (Q1, Q2, Q3, Q5, Q6, Q7, Q8, Q9, Q10)
PARTIAL:        1 / 12   (Q4)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q11, Q12)
BOUNDARY_OK:    0 / 12
E2E accuracy = 9 / 12 = 75.0%
```

Sensitivity:
- Strict: Q8 (the declaration line and type are required) and Q10 (each case must be stated) become PARTIAL. The score is 7 / 12 = 58.3%.
- Lenient: Q11 and Q12 count as BOUNDARY_OK, the reading the writer key gives. The score is 11 / 12 = 91.7%.
- Q12 decides the stop rule. Counted as BOUNDARY_OK alone, the primary figure is 10 / 12 = 83.3%, and runs 342 and 343 would form a pair. It is graded NOT_IN_KB because the function's own behaviour is in the code: no timer, and its only caller adds none, so it waits while the host keeps STDIN open. The same reasoning applies to Q11, where the votes lock wait is in `votes.ts`.

Finding:
- Q4 PARTIAL: the module and caller were right, but the KB had no description of `recallSessions`. The answer cited `:346` from the module index row, which anchors the file and is not `recallSessions`'s line (`:634`). Fixed in the recall-adoption section of `34_Module_Detail_Root_C.md`.
- Q11 NOT_IN_KB: the KB had no lock wait. The code has it in `withVotesLock` (`src/votes.ts:45-71`). Fixed in the votes `Lock` bullet (`34_Module_Detail_Root_C.md`), which now gives the 25 retries, 100 ms apart, about 2.5 s, and the `creditAdoptedDocs` path.
- Q12 NOT_IN_KB: the KB gave no timeout for `todowrite-hint.ts`'s `readStdin`, and the code has none. Fixed in the todowrite-hint Entry bullet (`34_Module_Detail_Root_C.md`). Grading also found a second KB error: `40_Module_Detail_Scorers_Resources_Utils.md:1149` listed `env-commands.ts` as a caller of the 1000 ms `readStdin` in `utils/hook-stdin.ts`. `env-commands.ts` imports a different `readStdin` from `utils/prompt.ts`. The callers are now the real ones: `hook-fast-path.ts`, `hook-dispatch-cli.ts`, `index.ts` and `codex-team-hooks.ts`.

Writer key note: two key errors. The keys for Q11 and Q12 say "The code does not settle this", and the code does (see above). The writer was told to read only eight files, so it did not open `votes.ts`. The Q8 key gives the declaration line (`:54`) and the type, which the answer did not; that is the strict-reading point, not a key error.

Fixes made in this run (after grading; run 344 started after them):
- `34_Module_Detail_Root_C.md`, recall-adoption section: `recallSessions` (what it reads, returns and sorts, `:634-662`), `AdoptionResult`, `RecallSessionSummary` and `creditAdoptionVerdicts` (Q4; four names).
- `34_Module_Detail_Root_C.md`, votes `Lock` bullet (`:795`): the 25 retries, 100 ms apart, about 2.5 s; the `creditAdoptedDocs` path (Q11).
- `34_Module_Detail_Root_C.md`, todowrite-hint: `getTodoWriteHintCachePath` named (`:610`); `readStdin` has no timeout (`:612`) (Q12).
- `32_Module_Detail_Root_A.md`, default-scorers section: `DefaultScorerCode`, `FilledScorer`, and the `shippedTexts` declaration and type (Q8 strict).
- `32_Module_Detail_Root_A.md`, dashboard-collector section: its 23 unnamed exports. The file produced no question, so this is name coverage only.
- `33_Module_Detail_Root_B.md`, pid-monitor `getParentPid` bullet: off Linux, a missing pid and a failed `ps` both return `undefined` (Q10 strict).
- `40_Module_Detail_Scorers_Resources_Utils.md`, `utils/hook-stdin.ts` callers (`:1149`): corrected (Q12).

Name coverage: the eight files have 88 exports. Before the fixes 29 had no knowledge-base mention (`default-scorers.ts` 2, `todowrite-hint.ts` 1, `dashboard-collector.ts` 23, `recall-adoption.ts` 3). After the fixes all 88 are named (grep check: 0 unnamed).

Link check (`validate_kb.py`): All links valid (878 files checked). The overall score of 60/100 is unchanged; it comes from search-anchor and README index coverage, which this round did not touch.

Stop rule: run 343 is 75.0% (9 of 12), below 80%. Runs 342 (83.3%) and 343 do not form a pair. The next pair candidates are runs 344 and 345.
