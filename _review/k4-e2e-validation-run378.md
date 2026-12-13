# K4 end-to-end validation, run 378 (2026-12-12)

**Result: 91.7% strict (11 of 12: CORRECT 10, BOUNDARY_OK 1). Sensitivity: 100% if Q2 is read as a summary, 83.3% if Q11 is read as PARTIAL (see judgement calls). Run 378 is at or above 80%, but it is not a pair until run 379 is.**

## Set

- Sample: `random.Random(378)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `api-key.ts`, `git-hook.ts`, `skill-directory.ts`, `known-agents.ts`, `skill-command.ts`, `member-env.ts`, `contribute.ts`, `skill-recommend.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from run 377 on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 19:01:52, split ok 12 12, done 19:04:26 (+07).
- Grading: against the code, with the cited lines checked, and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

This sample does not cover the run 377 fixes (their files were `enrich-with-ai.ts`, `codebase-cmd.ts`, `env-advisories.ts` and `workflow-offers.ts`). It measures earlier fixes, such as the `isNewCheckout` return rule in `33_:218` (run 376).

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `resolveApiKey` (`src/api-key.ts:30`) | CORRECT | `||` picks `TEAMAI_API_TOKEN` when it is non-empty, even blank (`:31`). A blank value fails the `trim()` check (`:33`), so the key file is read next (`:36`), and `TEAMAI_API_KEY` is not tried. Returns `null` when no key is found (`:43`). KB `32_:200-203` gives the same rule. |
| 2 | `gitHookStatus` (`src/git-hook.ts:139`) | PARTIAL | The module and the main reasons are right: `not-a-repository` (`:143`), `disabled` with `disabledBy` (`:161-169`), `not-configured` (`:150`, `:153`), the throw (`:158`), and `hooks-path` on Git older than 2.54 (`:148`, `:260`). It omits two returns: `other-hook` on older Git, which `scriptsToWrite` gives for a symlink, a non-executable hook or a non-shell-script hook (`:269`, `:272-273`, `:278`); and the `{ installed: true }` return (`:150`, `:173`). Omitted returns are PARTIAL (run 376 Q7). KB `33_:211` lacked the `other-hook` return. Fixed in `33_` (gitHookStatus bullet). |
| 3 | `findSkillDirectoryBlock` (`src/skill-directory.ts:21`) | CORRECT | All six block kinds, in code order: `outside-base` (`:28`), `not-directory` (`:39`), `members-link` (`:44`, unless `keepSkillLink`), `broken-link` (`:47`), `link-outside-base` (`:51`), `link-to-other-repository` (`:55`). `null` otherwise (`:58`). `allowsSkillDirectory` is true only when it returns `null` (`:62-63`). KB `34_:495-498` matches line for line. |
| 4 | `normalizeAgentList` (`src/known-agents.ts:38`) | CORRECT | Accepts a string or a string array (`:38`). Splits on commas, trims, drops blank and repeated ids, and keeps first-seen order (`:44-52`). `undefined` gives `[]` (`:39`), and so does an empty value. KB `33_:600` matches (`:38-56`). |
| 5 | `getRecommendations` (`src/skill-recommend.ts:50`) | CORRECT | The only production caller is `src/pull.ts`: the import at `:3311` and the call at `:3332`, as the answer says. A grep of `src/` finds no other caller. KB `34_:531` matches. |
| 6 | `memberEnvironment` (`src/member-env.ts:53`) | CORRECT | The only production caller is `src/env-resolution.ts`: the import at `:12` and the call at `:131`. KB `33_:775` matches. `49_:54` says only that its note does not read the rest of `memberEnvironment`. The answer's "does not call it" is a loose paraphrase of that line, and the caller list is right. |
| 7 | `isNewCheckout` (`src/git-hook.ts:409`) | CORRECT | `return !!oldRef && ZERO_OID.test(oldRef) && branchFlag === '1'` (`:412`). It refuses any first argument that is not all zeros (`ZERO_OID`, `:45`) and any third argument other than `1`. The allowed input returns `true`. The caller at `hook-handlers.ts:294` returns null unless the scope is `project`, which is a correct necessary condition. KB `33_:218` matches. |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | Defined at `:87`, as an array of `KnownAgent` entries with `id`, `displayName`, `category` (`AgentCategory`, `:69`: coding, lobster, central) and `skillsPath`. The first entry is `claude` with `.claude/skills` (`:89`), and the last is `agents` with `.agents/skills` (`:138`). Minor: "known AI coding agents" also covers the lobster and central entries, as in run 376 Q8. KB `33_:601` matches. |
| 9 | `readGitHookFailure` (`src/git-hook.ts:480`) | CORRECT | Returns `null` when no record exists (`:481`, `:483`). The record is `getDataHome(config)/git-hook-failure.json` (`:465-467`). It also returns `null` for an unknown event (`isGitHookEvent`, `:483`). KB `33_:214` and `:216` match. |
| 10 | `executeSkillCommand` (`src/skill-command.ts:248`) | CORRECT | For `uninstall_skill` with a missing directory and no slug-map entry, nothing is removed, nothing throws, and the call logs at debug level (`:266-287`). `removeSlugMapEntry` writes nothing when there is no entry (`:284`; KB `34_:476`). A mapped directory that exists is removed (`:275-280`). KB `34_:477` says there are no production callers, and a grep of `src/` agrees. "No" is right. |
| 11 | `installSkillZip` extraction time, 50 MB (`src/skill-command.ts:172`) | BOUNDARY_OK | The code sets no time bound: `installSkillZip` has no timeout (`:172-238`), and `downloadZip` uses a plain `fetch` (`:73`). The only size bound is `MAX_ZIP_BYTES` = 50 MiB (`:38`), checked after the download (`:93-95`). The answer gives no number, says why, and states the size cap. KB `34_:473-475` matches. |
| 12 | `gitHookCommand` finds `teamai` without a login PATH (`src/git-hook.ts:52`) | CORRECT | The command prepends `$HOME/.teamai/bin` to PATH (`:53`; `TEAMAI_BIN_DIR` at `builtin-hooks.ts:39`). `teamaiWrapperPath` puts the `teamai` wrapper there (`builtin-hooks.ts:112-114`, `WRAPPER_NAME` at `:40`), and the comment at `git-hook.ts:242-243` names this purpose. Output and exit status are discarded (`>/dev/null 2>&1 || :`, `:53`), so a missing wrapper fails silently, as the answer says. The answer's "yes, given the wrapper" is right. KB `33_:200` matches. |

Totals: CORRECT 10 (Q1, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q12); BOUNDARY_OK 1 (Q11); PARTIAL 1 (Q2); NOT_IN_KB 0; INCORRECT 0. Strict pass is 11 of 12, 91.7%.

## Judgement calls

- Q2 is PARTIAL. The answer is right as far as it goes, but it omits two returns: `other-hook` on Git older than 2.54, and `{ installed: true }`. Omitted returns are PARTIAL (run 376 Q7). Read as a summary, the score is 100%.
- Q11 is BOUNDARY_OK. The code sets no time bound on `installSkillZip`, and the answer gives no number and states the size cap. Read as PARTIAL, the score is 83.3%.
- Q10 is CORRECT. The answer ties its "no" to the KB ("according to the knowledge base"), but the code agrees, and the KB's uninstall bullet (`34_:476`) describes the same behaviour.
- Q6's note on `49_:54` is a loose paraphrase, not a wrong citation. It is not counted against the answer, because the caller list is right.

## KB fixes (this round)

These were applied after run 378 and before run 379 started, so run 379 measures them.

- `33_Module_Detail_Root_B.md`, gitHookStatus bullet (Q2): the returns of `gitHookStatus` on Git older than 2.54 (`hooks-path` and `other-hook` from `scriptsToWrite`, then `{ installed: true }` or `not-configured`), and on 2.54 or later (`{ installed: true }` at `:173`).

## Name check

- Eight sample files: 54 exports, 0 unnamed before the round. No names were added.
- Global unnamed count: 192 before and after (`/tmp/k4_exports.txt`, 2354 names).
- Run 379 sample (`random.Random(379)`: `bin.ts`, `digest-failures.ts`, `projects-cmd.ts`, `package-info.ts`, `tool-instances.ts`, `hooks-cmd.ts`, `session-share.ts`, `recall-toggle.ts`): 46 exports, 0 unnamed, checked after the fix and before run 379 started.
- The name check cannot see the Q2 gap: the names were in the KB, and the gap was a missing return reason.

## Validation

- `validate_kb.py` after the fix: 920 `.md` files (this record not yet counted), all links valid (920 checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 378 (91.7%) is at or above 80%. Runs 378 and 379 form a pair only if run 379 also reaches 80%. Run 377 (50.0%) is not part of that pair.
- Run 379 started in the background with seed 379. Its prompt differs from run 378 on line 4 only.
