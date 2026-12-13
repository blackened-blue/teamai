# K4 end-to-end validation, run 379 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1). Sensitivity: 75.0% if Q3 and Q4 are read as correct; 83.3% only if Q11 is also read as BOUNDARY_OK, which the code does not support. Run 379 is below 80%, so runs 378 and 379 are not a pair. The next pair candidates are runs 380 and 381.**

## Set

- Sample: `random.Random(379)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `bin.ts`, `digest-failures.ts`, `projects-cmd.ts`, `package-info.ts`, `tool-instances.ts`, `hooks-cmd.ts`, `session-share.ts`, `recall-toggle.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from run 378 on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 19:37:47, split ok 12 12, done 19:40:53 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `DigestFailures` (`src/digest-failures.ts:75`) | CORRECT | The export `{ WINDOW_DAYS, read, print }` is at `:75`. It backs `teamai digest --json` (`src/index.ts:1431-1432`), with the 30-day window (`:23`). It prints the failing labels with subject and commit, plus cohorts (header `:2-5`), and never reads a judge's reasoning, prompt or transcript (`:4-5`). KB `32_:858`, `14_:176`, `:179`, `:185` and `21_:77` match. |
| 2 | `projectsList` (`src/projects-cmd.ts:45`) | CORRECT | Runs `autoDetectInit` as a dry run (`:46-47`) and loads the manifest (`:50`). It prints the contribution line (`:56`, `:95`), each project's skills, knowledge and learnings (`:75-84`), and the active projects (`:86-92`). With no manifest it logs and returns without an exit code (`:58-64`), so it exits 0. KB `22_:96`, `34_:968`, `33_:1020-1021` and `17_:606-607` match. |
| 3 | `packageRoot` (`src/package-info.ts:38`) | INCORRECT | The export, the real-path resolution with fallback, and `<module dir>/..` (`:38-49`) are right. The answer's sentence "The only caller the KB names is `skill-content.ts`" is false. The KB also names `default-workflows.ts:88` (`32_:845`, `02_:61`), `default-scorers.ts` (`78_:44`) and `default-folders.ts:396` (`71_:50`). Repeated wrong KB claim. Caller list fixed in `33_:954`. |
| 4 | `hooksList` (`src/hooks-cmd.ts:189`) | INCORRECT | The entry point, the fixed paths (kiro, agy and pi branches, `:226-248`; adapter artifacts, `:264-275`), and the status rule are right: `not configured` comes only after the artifacts check, when there is neither a settings path nor an artifact (`:277-285`). But "groups builtin hooks by command" repeats `33_:361`, which says the Map is keyed by the command. The code keys it by each tool's whole line set (`:316-327`), and tools whose lines are identical share one block. Repeated wrong KB description. Fixed in `33_:361`. |
| 5 | `removeRecallAgentAndRule` callers (`src/recall-toggle.ts:30`) | CORRECT | Called at `src/recall-toggle.ts:78` (same file) and `src/pull.ts:1031`, through the dynamic import at `:1030`. The wrapper `removeRecallFilesQuietly` is called at `pull.ts:2409` and `:3130`. KB `49_:100`, `:106-107` match. The KB names no other caller (grep: `49_:100`, `:102`, `34_:123`). |
| 6 | `leftInstanceHookFiles` callers (`src/tool-instances.ts:517`) | NOT_IN_KB | The answer is honest and accurate about the KB: `34_:718` is the only KB line that names the function. The real callers are `src/init.ts:434` (`releasePreviousInstanceHomes`) and `src/uninstall.ts:1831`, and the KB does not name them. KB gap. Fixed in `34_:718`. |
| 7 | `acceptToolCommand` (`src/tool-instances.ts:802`) | CORRECT | `:806` returns `{ ok: true }` for a non-team instance or one with no command. A refusal from `acceptTeamCommand` comes back as `{ ok: false, code: 'tool_not_accepted', message }` (`:809`). KB `34_:707` and `46_:285` match. |
| 8 | `teamByRepo` (`src/tool-instances.ts:357`) | CORRECT | A module-level Map, keyed by the repo's real path (`:606`), with `scope`, `instances` and `isForMember`. `withToolInstances` writes it (`:610`), and `resetToolInstancesForTests` clears it (`:378`). KB `34_:708` matches. |
| 9 | `projectsSet`, no manifest (`src/projects-cmd.ts:116`) | CORRECT | `log.error` prints the message (`:126`), and `process.exitCode = 1` (`:127`). KB `17_:613` and `22_:96` match. |
| 10 | `SessionShare.proposals`, no agent session (`src/session-share.ts:171`) | NOT_IN_KB | The answer is honest: the KB does not say. The code (`:180-182`) gives a `why` only for the matched `session` and `source` inputs (`NO_SESSION_WHY`, `:164`), and `{}` when no input matches (`:178`). `34_:414-416` names the inputs, the export and the caller, but not this branch. KB gap. Fixed in `34_:414-416`. |
| 11 | Trust-lock wait and warning (`src/tool-instances.ts:663`, `:729`, `:735`) | PARTIAL | The code settles both parts. `TRUST_LOCK_WAIT` is `{ attempts: 50, delayMs: 100 }` (`:663`), passed to `withFileLock` (`src/update.ts:845-873`), which sleeps 100 ms after each failed try, so a busy lock gives up after about 5 s. The warning (`:735`) fires once per yes answer whose lock stayed busy; the command still runs (`:737`), but the entry is not recorded. The answer cites the 50 attempts and 100 ms from `34_:729`, then says there is "no configured wait to read" and that the wait is "not confirmed", which its own source contradicts. It gives no wall-clock figure and no warning rule. Type 6 with a bound the code settles, so the answer must state it. Fixed in `34_:729`. |
| 12 | `teamToolInstances` timing (`src/tool-instances.ts:311`) | BOUNDARY_OK | The code sets no count or time bound: `teamToolInstances` reads every resolution with `Promise.all` (`:322-334`), and `survey` (`src/resources/resolver.ts:528-553`) has no cap. The answer gives no number and says why. Same as run 376 Q11. KB `34_:726` matches on the namespace, conflict and link rules. |

Totals: CORRECT 6 (Q1, Q2, Q5, Q7, Q8, Q9); BOUNDARY_OK 1 (Q12); PARTIAL 1 (Q11); INCORRECT 2 (Q3, Q4); NOT_IN_KB 2 (Q6, Q10). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q3 is INCORRECT, not PARTIAL. The asked facts (module, behaviour, lines) are right, but the answer's statement about the KB's callers is false. Read as an aside, the score is 75.0% with Q4.
- Q4 is INCORRECT. The answer copied the KB's wording "keyed by the command", which the code does not support. Read as a summary of the Map's purpose, the score is 75.0% with Q3.
- Q6 and Q10 are NOT_IN_KB. Both answers say the KB does not name the fact, and that is true. Both are KB gaps.
- Q11 is PARTIAL, not BOUNDARY_OK. The code settles the bound (50 tries, 100 ms apart, about 5 s) and the warning rule, so the answer had to state them. Reading Q11 as BOUNDARY_OK would reach 83.3%; the code does not support that reading.
- Q12 is BOUNDARY_OK, per the run 376 Q11 precedent. Read as PARTIAL, the score is 50.0%.

## KB fixes (this round)

These were applied after run 379 and before run 380 starts, so run 380 measures them.

- `34_Module_Detail_Root_C.md`, SessionShare: a "No agent session" bullet with the `proposals` branch and `NO_SESSION_WHY` (Q10).
- `34_`, `leftInstanceHookFiles` bullet: its two callers, `src/init.ts:434` and `src/uninstall.ts:1831-1833` (Q6).
- `34_`, trust bullet: `TRUST_LOCK_WAIT` through `withFileLock`, about 5 s, and the warning rule (Q11).
- `33_Module_Detail_Root_B.md`, hooksList bullet: the built-in grouping by full line set (Q4).
- `33_`, packageRoot callers bullet: the full caller list (Q3).

## Name check

- Run 379 sample: 46 exports, 0 unnamed, checked before run 379 started.
- Run 380 sample (`random.Random(380)`: `codex-trust.ts`, `hooks-cmd.ts`, `types.ts`, `read-only.ts`, `launch-context.ts`, `push-file.ts`, `workflow-drive.ts`, `workspace-children.ts`): 324 exports, 9 unnamed before the round, all in `workspace-children.ts` (`ChildSelection`, `selectedProjects`, `safeDeliveredLearningsNamespaces`, `HeldBackItem`, `unionMemberItems`, `findAncestorWorkspaces`, `OwnedInstructionExcludes`, `ownedInstructionExcludesOf`, `syncWorkspaceInstructionExcludes`). Named in `34_Module_Detail_Root_C.md` before run 380 started; 0 unnamed now.

## Validation

- `validate_kb.py` after the fixes and the run 380 name check: 922 `.md` files, all links valid (922 checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 379 (58.3%) is below 80%, so runs 378 (91.7%) and 379 do not form a pair.
- The next pair candidates are runs 380 and 381. Run 380 started in the background (task `bux7tvujs`, seed 380). Its prompt differs from the run 379 prompt on line 4 only; the run 379 prompt rebuilds exactly.
