# K4 end-to-end validation, run 366 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1). Sensitivity: 75.0% if Q1 and Q3 both count as correct.**

## Set

- Sample: `random.Random(366)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `claude-hook-host.ts`, `omp-hooks.ts`, `skill-use.ts`, `tools.ts`, `codebuddy-team-hooks.ts`, `contribute.ts`, `plugin-lifecycle.ts`, `install-prefix.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is run 365's with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), with `--allowedTools Read Grep Glob`. The copy was taken after the run 365 fixes.
- Pipeline: started 13:39:06, done 13:41:56 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the reference.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `reconcilePlugins` (`plugin-lifecycle.ts:126`) | PARTIAL | Exported. Installs and runs a plugin that is not ready, unless its last attempt is inside the 10-minute cooldown (`:138-143`); updates one whose version or command fingerprint changed (`:153-170`); uninstalls plugins no longer desired and deletes their state (`:207-222`). A failed uninstall warns and the pass goes on. Omitted: a failed install, update or run stores `lastAttemptAt` and `lastError`, and a ready plugin stays ready through it (`:182-203`); a ready plugin with no stored fingerprint gets one backfilled without a re-run (`:171-179`). The KB line had no failure record. Fixed. |
| 2 | `generateFilename` (`contribute.ts:136`) | CORRECT | Exported. Slug: lowercase, runs of characters outside a-z, 0-9 and CJK become hyphens, hyphens trimmed, at most 50 characters; default `session-notes`; name `<slug>-<YYYY-MM-DD>-<random>.md` (`:136-147`). |
| 3 | `prefixFromEntryPath` (`install-prefix.ts:17`) | PARTIAL | Exported. Null when there is no `node_modules` segment or it is at the very start (`:18-21`). The POSIX `lib` global check and the flat check are right. Omitted: the return value of a match, `{ prefix, global }`, with `prefix` the slice above `lib` and `global: true`, or the root with `global: !posix`. The answer also said the flat layout is checked "otherwise" for a POSIX `lib` parent; the code returns null there without trying the flat check. Both paths test the same directory, so the outcome is unchanged. The KB line had the same "Otherwise" wording. Fixed. |
| 4 | `buildOmpExtensionSource` (`omp-hooks.ts:87`) | NOT_IN_KB | Exported. The KB has no per-function description, only the index row. The module notes the answer cited are right: the file is `teamai-hooks.ts` (`:50`), events go to `teamai hook-dispatch <event> --tool omp` (`:187`), and the team-hook pass adds `--team-hooks` (`:231`). What the function returns (the text of that file) is not stated. Fixed. |
| 5 | callers of `runCodebuddyTeamHook` (`codebuddy-team-hooks.ts:152`) | CORRECT | The only other caller is `src/index.ts:1517-1518` (dynamic import and call). |
| 6 | callers of `injectOmpHooks` (`omp-hooks.ts:314`) | CORRECT | Called from `src/hooks.ts:3976`, guarded by `isBridgedToolInstalled('omp', …)`. The same file imports it at `:3968`. |
| 7 | `parseCodebuddyTeamGate` (`codebuddy-team-hooks.ts:50`) | CORRECT | Refuses a command that does not match the rendered shape (anchored regex, `:38`), an undecodable gate (`decodeCodebuddyProjectGate`, `:27-35`), and a timeout that is not a finite positive number (`:57-59`). An allowed input returns `event`, `id`, `gate`, `encodedGate` and `encodedCommand`, plus `timeout` only when one is given (`:61-70`). |
| 8 | `TOOL_IDS` (`tools.ts:17`) | CORRECT | An `as const` tuple of 25 built-in ids, from `claude` (`:18`) to `agy` (`:42`); `ToolId` is derived from it (`:46`). The answer's `codex-internal` (`:20`) and `tcodex` (`:23`) lines are right. |
| 9 | `contribute` with a whitespace-only `--file` | INCORRECT | The code calls `content.trim()` (`contribute.ts:354`). An empty result logs `Contribution file is empty — nothing to push.` through `log.error` and returns (`:355-357`). Nothing is pushed, and this branch sets no `exitCode`, so the exit stays 0. The answer repeated the KB's "exits 0 silently" (`20_`), but the message is printed as an error. It also said the KB does not settle whether whitespace takes the branch; the `trim()` check settles it. Fixed: the three early-exit rows of the `20_` exit table said `0 (silent)`. |
| 10 | `substituteVars` (`plugin-lifecycle.ts:327`) | CORRECT | Each `${key}` whose key is in `vars` is replaced by `vars[key]`; an absent key leaves the match unchanged (`:328-330`). `unresolvedPlaceholders` lists what is left (`:334`). |
| 11 | `creditToolCall` claims-lock wait (`skill-use.ts:608`) | NOT_IN_KB | The code settles a wait bound: `CLAIMS_LOCK_WAIT` is 20 attempts 50 ms apart (`:540`, `:551`), about 1 s of sleeps. If the lock stays held, the skills are recorded without the once-per-turn check (`:583-586`), and the usage is still recorded (`:613`). A live holder's start is read through `ps` outside Linux, capped at 5 s (`packages/shared/src/process-group.ts:19`, `:63`). The answer said the KB gives no lock and no figure. The KB had no lock text. As in run 343, a wait the code settles is NOT_IN_KB when the answer gives no bound. Fixed. |
| 12 | `claudeHookOtherHostSkip` Copilot guard, 200 files | BOUNDARY_OK | Type 6. The guard runs only when `COPILOT_PROJECT_DIR` is set. Its `node -e` reads the `.json` files in `.github/hooks` and stops at the first match (`claude-hook-host.ts:86-96`, `:171-172`). The shell string has no timeout and the code states no time, so the code does not settle a duration. The answer gave none. Its "reads every `.json` file" is true only when nothing matches. |

Totals: CORRECT 6 (Q2, Q5, Q6, Q7, Q8, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 2 (Q1, Q3); NOT_IN_KB 2 (Q4, Q11); INCORRECT 1 (Q9). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q1 is PARTIAL: the failure record (`lastAttemptAt`, `lastError`, and the ready flag kept through a failure) and the fingerprint backfill are branches the answer did not describe. The cooldown is named, but not what sets it. 66.7% if Q1 alone counted as correct.
- Q3 is PARTIAL: the return value of a match is missing. The "otherwise" wording about the flat check is loose, but changes no outcome.
- Q4 is NOT_IN_KB: the answer's verdict is right, and the module notes it cited were checked against the code.
- Q9 is INCORRECT, not NOT_IN_KB: the answer repeated a KB claim that the empty file exits "silently", and the code logs an error. The pass count is the same either way.
- Q11 is NOT_IN_KB, as in run 343: the code settles a wait bound, and the answer gave none.
- Q12 is BOUNDARY_OK: no time is settled, and the answer gave none.

## KB fixes (this round)

- `33_Module_Detail_Root_B.md`: the `prefixFromEntryPath` return value, and the `lib` parent that returns `null` without the flat check (Q3); the failure record and fingerprint backfill of `reconcilePlugins` (Q1); a `buildOmpExtensionSource` bullet (Q4).
- `34_Module_Detail_Root_C.md`: a claims-lock bullet under `creditToolCall`, with the 20 × 50 ms wait, the held-lock behaviour, and the 5 s `ps` cap (Q11).
- `20_CLI_Behaviour_Knowledge_and_Dashboard.md`: the exit-code rows for a missing `--file`, an unreadable file, and an empty or whitespace-only file: exit 0 with the error message printed, not "silent" (Q9).
- `22_Module_Index_Root_B.md`: the `omp-hooks.ts` names `hasOmpHooks` and `removeOmpHooks`, the two unnamed exports of the eight files.

These fixes were applied before run 367 started, so run 367 measures them.

## Name check

- Eight sample files: 57 exports, 2 unnamed before this round (`omp-hooks.ts`: `hasOmpHooks`, `removeOmpHooks`). 0 after.
- Global unnamed count: 242 before, 240 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py`: all links valid (909 files; the validator walks the whole KB, `_review/` included); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 366 (58.3%) is below 80%, so runs 365 and 366 are not a pair. The next pair candidates are runs 367 and 368; both must reach 80%.
