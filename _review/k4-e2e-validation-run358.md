# K4 end-to-end validation, run 358 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 5, BOUNDARY_OK 2).** Sensitivity: 75.0% if both PARTIAL answers (Q1, Q3) count as correct. Q7, Q8 and Q9 are NOT_IN_KB, not judgement calls.

## Set

- Sample: `random.Random(358)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `tool-home-record.ts`, `enrich-with-ai.ts`, `doctor-delivery.ts`, `instruction-targets.ts`, `team-push.ts`, `hook-command.ts`, `default-scorers.ts`, `agy-hooks.ts`. `enrich-with-ai.ts` also appeared in run 357, as the seed selected it.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 357 prompt with only the rule-1 file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (copied after the run 357 fixes), limited to Read, Grep and Glob.
- Pipeline: started 11:42:11, done 11:44:01 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`, no stderr.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `nextToolHomes` (`tool-home-record.ts:46`) | PARTIAL | The init path is right: a blank variable clears the record (`:55-62`), and the three refusals are right (`:66-75`). Omits the pull path. `PULL_RECORDS` (`:26`) never replaces a record and always needs the home to exist, while `INIT_RECORDS` (`:20-24`) differs by kind. The answer's "the kind's rule" applies only to init. KB `34_:666` said "the kind's rule" too and lacked the pull rule; fixed. |
| 2 | `groupFactsByModule` (`enrich-with-ai.ts:123`) | CORRECT | Skips relation facts and groups the rest by the first path segment (`:127-131`). Edge, noted not graded: a root-level file is keyed by its own name, and `_root` applies only to an empty first segment. The answer's "top-level directory" does not cover that edge, which is not material to the question. |
| 3 | `instructionHookText` (`instruction-targets.ts:155`) | PARTIAL | The parameters and the join are right. Omits that `recall` picks `blocks.recall` (true) or `blocks.directRecall` (false), and that null or empty blocks are dropped (`:155-160`). KB `33_:540` also left out the choice; fixed. |
| 4 | `describeToolHomeChange` (`tool-home-record.ts:146`) | CORRECT | Returns one of two sentences: a cleared home, or a recorded one. |
| 5 | callers of `recordToolHomes` | CORRECT | `init.ts:1120`, `:1841`, `:2940` and `pull.ts:1987`, the four calls in the code, as the answer says. |
| 6 | callers of `buildDeliveryChecks` | CORRECT | `doctor.ts:989` is the only caller, as the answer says. |
| 7 | `targetOf` | NOT_IN_KB | Two `targetOf` functions exist, `enrich-with-ai.ts:326` and `deep-enrich.ts:1111`, neither exported on its own; each is a member of an exported object (`:466`, `:1337`). The answer named both and said the KB gives no refuse, allow or return rule. The code settles the enrich-with-ai one: it refuses a codebase whose path escapes `<wikiRoot>/evidence/code` (`assertWithinRoot`, `:331-333`) and otherwise returns `{ ok: true, target }` (`:336`). Fixed in `32_:1050`. |
| 8 | `HEADERS` | NOT_IN_KB | The answer's first sentence is true: the KB does not define `HEADERS`, and grep finds no match in it. Its second sentence, "the name does not appear in any file", holds only for the KB copy it searched. The code defines it at `instruction-targets.ts:48` with four frontmatter headers. Fixed in `33_:540` (new `HEADERS` bullet). |
| 9 | `repliesOf` (`enrich-with-ai.ts:396`) | NOT_IN_KB | The KB lists it only as a member of the `CodebaseEnrich` export. The code returns `{ ok: false, message: '--results is not JSON...' }` for non-JSON input (`:402`). Fixed in `32_:1050`. |
| 10 | `reconcileAgyHooks`, invalid JSON | CORRECT | Throws at `agy-hooks.ts:66`, before the `removeAll` branch, so nothing is removed, with a message asking the member to fix the file. It also reports a real conflict: the doc comment (`:61`) says a file that is not a JSON object is left alone, but `readJsonObject` returns invalid for any non-object (`utils/fs.ts:331-343`), so those throw too. |
| 11 | `runHookCommand`, Windows timeout | BOUNDARY_OK | No number given, and the code sets none. After the timeout it spawns `taskkill.exe` and resolves on its `close` or `error`, with no timer of its own (`hook-command.ts:65-75`). The 5,000 ms `STOP_GRACE_MS` (`packages/shared/src/process-group.ts:749`) belongs to `stopProcess`, a different function, and the answer excluded it correctly. |
| 12 | `instructionHookTextFor`, 500 KB rules | BOUNDARY_OK | No time or size figure, and the code settles neither. The answer said the KB gives none, which is accurate. |

Totals: CORRECT 5 (Q2, Q4, Q5, Q6, Q10); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 2 (Q1, Q3); NOT_IN_KB 3 (Q7, Q8, Q9); INCORRECT 0. Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q1 and Q3 are PARTIAL, not INCORRECT. Each omits a rule that the KB also lacked, and neither states a false fact. Q1's "the kind's rule" describes init only, and the KB line it repeats made the same omission.
- Q7 is NOT_IN_KB, not BOUNDARY_OK. The code settles the enrich-with-ai `targetOf`: its refuse and allow rules and its return are all in the code.
- Q8's second sentence is read as about the KB copy the answerer searched, which is what it had. Read as a claim about every file on disk it would be false.

## KB fixes (this round)

- `34_Module_Detail_Root_C.md:666`: the `nextToolHomes` decision now covers the pull rule (`PULL_RECORDS`), the per-kind init rules (`INIT_RECORDS`), and the blank-clear condition.
- `33_Module_Detail_Root_B.md:540`: `instructionHookText` picks `recall` or `directRecall` by its flag; a new `HEADERS` bullet names the four frontmatter headers and their uses.
- `32_Module_Detail_Root_A.md:1050`: new `Target` bullet (`CodebaseEnrich.targetOf` refuse, allow and return, and the separate `DeepEnrich.targetOf`) and new `Replies` bullet (`repliesOf` non-JSON, schema and success returns).

These fixes were applied before run 359 starts, so run 359 measures them.

## Name check

- Eight sample files: 106 exports, 0 unnamed. No index row changed.
- Global unnamed count is unchanged by this round: the new names in the fixes (`HEADERS`, `KNOWN_HEADERS`) are not exports, and `targetOf` and `repliesOf` were already named.

## Validation

- `validate_kb.py`: all links valid (900 files checked, including this round's run 357 record). Bidirectional link check 81/81. AI Quick Reference 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 357 (41.7%) and 358 (58.3%) are below 80%, so they are not a pair. The next pair candidates are runs 359 and 360.
