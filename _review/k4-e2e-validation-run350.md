# K4 end-to-end validation, run 350

Questions: the run 350 writer output (questions and key), seeded `random.Random(350)` over the 216 top-level `src/*.ts` files (excluding tests and `.d.ts`). The writer was a fresh `claude -p` process with Read, Grep and Glob, limited to eight files, and had not read the knowledge base. The answers came from a fresh `claude -p` process limited to Read, Grep and Glob, in a copy of the knowledge base without `_review/`, taken after the run 349 fixes. The eight files: import-org.ts, version.ts, default-drivers.ts, kiro-hooks.ts, session-collector.ts, hook-dispatch-cli.ts, script-commands.ts, import-local.ts.

Grading read the code in `src/`, the knowledge-base lines each answer cited, and the callers of each named function (grep, non-test files).

Grading rule used here: a repeated wrong knowledge-base line is INCORRECT when it bears on what the question asks (Q2, Q4, Q6). A wrong side detail that does not bear on the asked answer is recorded as a knowledge-base error and does not change the grade (Q12).

## Grades

| Q | Type | Cited KB lines | Grade | Why |
|---|---|---|---|---|
| 1 | 1 | 22_:51; 33_:455-457 | CORRECT | The throw without `listOrgRepos` (`src/import-org.ts:166-169`), the draft written unless it is a dry run (`:214-226`) and concurrency 3 (`:234`) all match. |
| 2 | 1 | 21_:73; 32_:777-778 | INCORRECT | The return shape is right, but the package directory is misstated. `teamaiPackageDir` (`src/default-drivers.ts:11-22`) returns the parent of the module's directory, the folder above `src/`. The answer says "the parent folder of the module's real path", which repeats 32_:777, one level off. The KB line is fixed. |
| 3 | 1 | 22_:39; 33_:314 | PARTIAL | The dispatch flow the answer describes (stdin, foreground handlers, detached background) is `runHookDispatch`'s. Missing: `hookDispatchCli`'s own `finally`, which removes `options.stdinFile` on every exit (`src/hook-dispatch-cli.ts:467-474`). The KB lacked it, and is fixed. |
| 4 | 1 | 23_:90; 34_:806-807 | INCORRECT | The description is right (`src/version.ts:7-30`). But it says `src/update.ts` imports `compareVersions` and "does not export it". `src/update.ts:42` re-exports it (`export { compareVersions } from './version.js'`), and update.ts calls it at :1042, :1066 and :1140. The KB caller list omitted the re-export, and is fixed. |
| 5 | 2 | 34_:304 | CORRECT | `src/index.ts:794-795` is the only non-test caller of `scriptRun` (grep). |
| 6 | 2 | 32_:779; 32_:781 | INCORRECT | Says `teamaiBin` is called outside its own file "only at `uninstall.ts:3901`". It is also called at `uninstall.ts:3932` (in `removeSandboxWarm`) and at `src/workflow/runtimes/locate.ts:232`. The KB listed one caller, and is fixed. |
| 7 | 3 | 33_:438 | PARTIAL | The exact-match rule and the refusal are right (`src/import-local.ts:127-130`). Missing: the return for an allowed input, `raw === 'true'`. The answer says the KB does not state it. The KB line is fixed. |
| 8 | 4 | 33_:316 | CORRECT | `STALE_PAYLOAD_AGE_MS` is `10 * 60 * 1000` at `src/hook-dispatch-cli.ts:163`, and `sweepStalePayloads` removes `teamai-hook-*.json` files older than it (`:343-357`). The answer's "10 minutes" is the same value. |
| 9 | 5 | 34_:359 | CORRECT | `collectSession` returns `null` when `own` is empty (`src/session-collector.ts:83-86`). The answer cites the doc comment at `:80-81`, which says the same. |
| 10 | 5 | 33_:584; 53_:150 | CORRECT | The file is `teamai-team.json` (`src/kiro-hooks.ts:35`). The throw (`:68-69`) comes before the removal and write (`:72-75`). Ownership is the prefix test (`:53-62`). |
| 11 | 6 | 33_:315; 62_:87 | NOT_IN_KB | The answer says the KB gives no time figure, which is true, but the code states one. The doc comment of `trySpawnDetachedViaWmi` says "Costs ~0.3s" (`src/hook-dispatch-cli.ts:173`), and the fast attempt is "~0.3s" (`:229`). These are the author's estimates, not a measurement on a host, but they are a figure the KB should have carried. The writer key ("the code does not settle it") is wrong. The KB is fixed. |
| 12 | 6 | 34_:255; 34_:361 | BOUNDARY_OK | The code gives no duration, and the answer gives no number. The caller's error handling is right (`src/save-session.ts:100`, `.catch(() => [])`). The side claim "skips unreadable entries" repeats 34_:361, which is wrong: a directory that cannot be read returns `[]` (`src/session-collector.ts:276-278`), and an expired file whose unlink fails is skipped (`:295-297`). The side claim does not bear on the asked duration, so the grade stands. The KB line is fixed. |

Scoreboard:

```
CORRECT:        5 / 12   (Q1, Q5, Q8, Q9, Q10)
PARTIAL:        2 / 12   (Q3, Q7)
INCORRECT:      3 / 12   (Q2, Q4, Q6)
NOT_IN_KB:      1 / 12   (Q11)
BOUNDARY_OK:    1 / 12   (Q12)
E2E accuracy = 6 / 12 = 50.0%
```

Sensitivity: 66.7% (8 / 12) if Q3 and Q7 count as correct, since each states only true facts and misses one part of the answer. The strict grade is the record's figure.

Writer key notes (checked during grading):
- Q1: right. A dry run returns early after logging (`src/import-org.ts:199-208`).
- Q2: right.
- Q3: right. The `finally` removes `options.stdinFile` (`src/hook-dispatch-cli.ts:467-474`).
- Q4: right in substance. It does not mention that `update.ts` re-exports the function.
- Q5: right.
- Q6: right. The callers are `uninstall.ts:3901` and `:3932`, and `locate.ts:232`.
- Q7, Q8, Q9, Q10: right.
- Q11: wrong. The code states the expected cost (`~0.3s` at `src/hook-dispatch-cli.ts:173` and `:229`). It does not measure the time on a real host, which is the part the code cannot settle.
- Q12: right. The code reads the directory once and unlinks each expired file in sequence, with no timing.

Finding: four answers were wrong on a fact the KB had (Q2, Q4, Q6 wrongly attributed or misstated exports and callers; Q2 repeated a KB line one level off). Two were partial because the KB lacked a return value or a function's own cleanup (Q3, Q7). One was NOT_IN_KB because the code states a cost the KB did not carry (Q11), and the writer key missed it. One boundary answer passed (Q12), with a side claim the KB got wrong.

Name coverage: 31 exports in this round's eight files. Three were unnamed before this round (`RenderOptions`, `SessionSummary`, `monthKey`, all in `session-collector.ts`). All 31 are named now.

Fixed in this run (after grading):
- `32_Module_Detail_Root_A.md`:
  - `teamaiPackageDir`: the package directory is the parent of the module's directory (Q2).
  - `teamaiBin`: callers at `uninstall.ts:3932` and `locate.ts:232` added (Q6).
- `33_Module_Detail_Root_B.md`:
  - `parseBoolean`: exact match, and the return for allowed inputs (Q7).
  - `hookDispatchCli`: its `finally` removes `stdinFile` (Q3).
  - `trySpawnDetachedViaWmi`: the code's 0.3 s estimate, and that it is not measured (Q11).
- `34_Module_Detail_Root_C.md`:
  - `compareVersions`: `update.ts:42` re-export and its calls (Q4).
  - `pruneMonthlyLogs`: a directory that cannot be read returns `[]`; unlink failures are skipped (Q12 side claim).
  - `session-collector.ts`: `SessionSummary`, `RenderOptions` and `monthKey` named (names).
- `validate_kb.py`: "All links valid (892 files checked)".

Stop rule: a pair is two consecutive fresh sets at or above 80%. Run 350 is 50.0% (strict), and run 349 is 33.3%, so runs 349 and 350 are not a pair. The next pair candidates are runs 351 and 352.
