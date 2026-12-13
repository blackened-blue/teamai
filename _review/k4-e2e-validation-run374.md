# K4 end-to-end validation, run 374 (2026-12-12)

**Result: 66.7% strict (8 of 12: CORRECT 7, BOUNDARY_OK 1). Sensitivity: 58.3% if Q2 is read as a wrong call-line citation, and 58.3% if Q11 is read as NOT_IN_KB. Q7 fails under either reading of its label, so it does not move the score.**

## Set

- Sample: `random.Random(374)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `hooks-cmd.ts`, `cursor-user-rules.ts`, `skill-owned-files.ts`, `outcomes.ts`, `tools.ts`, `workflow-drive.ts`, `codex-trust.ts`, `contribute-check.ts`. Seed 373 reproduces the run 373 list, and seed 374 reproduces this list.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from run 373 and from the run 351 template on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 18:02:00, split ok 12 12, done 18:04:23 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and the raw writer output were not opened.
- Process note: the first grep for the pending names in this round was rejected by zsh because `--include=*.md` was unquoted, so it returned nothing. The quoted re-run is the one used for Q8, Q10 and Q12.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `hooksList` (`src/hooks-cmd.ts:189`) | CORRECT | Statuses: `HookListStatus = HookStatus \| 'not configured'` (`:25`). Excluded tools are skipped (`:224`), and kiro and agy are skipped when absent (`:227`, `:233`). Pi uses a fixed path (`:239-248`). Adapter artifacts give installed or missing (`:264-275`), and no hook path gives `not configured` (`:277-285`). "Keyed by command" is loose, not false: the Map key (`:311`, `:323`) is the joined event, matcher and command lines with the tool id folded out. |
| 2 | `cursorUserRulesContext` (`src/cursor-user-rules.ts:63`) | CORRECT | Every null condition matches: user config missing or Cursor excluded (`:67`), team config missing (`:70`), rules directory undefined or the walk reaches it (`:73`), and text over the limit (`:76-80`, `CURSOR_HOOK_CONTEXT_LIMIT = 10_000` at `src/hook-dispatch.ts:74`). An empty result is null because `cursorUserRulesText` filters empty parts and returns null when none remain (`:50-54`). The caller is `src/hook-handlers.ts:1167-1168` (the import and the call). The KB gives the same range (`32_:685`), and the answer quoted its first line. That is not a wrong citation. |
| 3 | `ownedSkillFiles` (`src/skill-owned-files.ts:35-53`) | CORRECT | Builds the map of files whose sha256 matches a digest in `PACKAGED_SKILL_DIGESTS` (`:12`), narrowed by the optional paths. A built-in skill's `SKILL.md` also accepts the digest of the shipped stub (`:42-49`). |
| 4 | `driveRun` (`src/workflow-drive.ts:19-31`) | CORRECT | An opened driver is used as is (`:20`). A named driver is opened (`:22`), returns `{ error }` when it cannot be opened (`:24`), and is disposed in `finally` (`:29`). |
| 5 | callers of `removeOwnedFiles` (`src/skill-owned-files.ts`) | CORRECT | The callers are `builtin-skills.ts:146, :192, :362`, `uninstall.ts:3188` and `resources/skills.ts:1654`. `doctor-delivery.ts:38` imports `skillsGuardBase` and makes no call, as the answer says. |
| 6 | callers of `readCodexHookTrust` (`src/codex-trust.ts:714`) | CORRECT | The only non-test caller is `readCodexHookTrustForScope` (`src/hooks.ts:5079-5089`, call at `:5089`). The body (`:714-731`) is read-only and returns the requested hooks whose status is not `trusted`. |
| 7 | `isDerivedArtifact` (`src/skill-owned-files.ts:80-87`) | INCORRECT | The refusals and the `__pycache__/*.pyc` rule are right (`:83`, `:86`). But the answer omits the return for an allowed input, which is `true` (`:86`), so the second half of the question is unanswered. It also repeats the KB's range `80-88` (`15_:234`). The function closes at `:87`, and `:88` is blank. Under the run 373 Q6 rule a repeated wrong range is a failure. Fixed: the KB line now gives `80-87` and the return value. |
| 8 | `probedVersions` (`src/codex-trust.ts:165`) | NOT_IN_KB | The KB does not mention it (quoted grep, `_review/` excluded), so the answer's "the KB does not define it" is true. The code settles it: a process-wide map from build identity to its `--version` promise, filled by `codexVersionOf` (`:168-177`). Fixed in `32_:589`. |
| 9 | `readContributeState` (`src/contribute-check.ts:146-176`) | CORRECT | A missing state file with no swept record returns `defaultState()`, which is `{ contributed: false }` (`:136-140`, `:154-155`). The outer `catch` (`:174-175`) also returns `defaultState()`, so the function does not throw. |
| 10 | `readOfferFacts` (`src/contribute-check.ts:228-239`) | NOT_IN_KB | The KB does not mention it (quoted grep). The code settles it: it returns `undefined` when the file is missing or unreadable or fails the schema (`:229-231`). Otherwise it returns `hinted` and `contributed` as booleans, and `offered` when the file has one (`:234-237`). Fixed in `32_:638`. |
| 11 | `hasGitCommitInSession` (`src/contribute-check.ts:405-421`) | BOUNDARY_OK | The `execFileSync('git', ['log', ...])` call has `timeout: 3000`, the only time bound on it, and any error, including the timeout, returns false. The answer gives the 3-second bound and says git's time on 500,000 commits is not in the code. The duration is not settled by the code, so BOUNDARY_OK. |
| 12 | `pickCodexBuild` (`src/codex-trust.ts:216-231`) | NOT_IN_KB | The KB does not mention it (quoted grep). The code settles the choice: a lone candidate is used without a probe, and otherwise the newest by semver wins, with unreadable versions ranked last and ties keeping candidate order (`:217-231`, via `resolveCodexBuild` at `:207-214`). The answer's `oldestCodexBuildVersion` is a floor, not a pick. Fixed in `32_:589`. |

Totals: CORRECT 7 (Q1, Q2, Q3, Q4, Q5, Q6, Q9); BOUNDARY_OK 1 (Q11); INCORRECT 1 (Q7); NOT_IN_KB 3 (Q8, Q10, Q12). Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q2 is CORRECT. The KB's own line gives the caller as `:1167 to :1168` (`32_:685`), and the answer quotes its first line, the caller's import. The call itself is at `:1168`, which the answer does not claim as `:1167`. My earlier note that the KB gave only `:1167` was wrong. The KB needs no fix there. If Q2 were read as a wrong call-line citation, the score would be 58.3%.
- Q7 is INCORRECT, not PARTIAL. The answer copies the KB's `80-88` range, and the function closes at `:87`. Under the run 373 Q6 rule, a repeated wrong range is a failure, and the missing return value is a second gap. Read as PARTIAL, the score stays at 66.7%.
- Q11 is BOUNDARY_OK: the code bounds the call at 3 seconds, and the timeout returns false. The duration on 500,000 commits is outside the code. Read as NOT_IN_KB, the score is 58.3%.
- Q1's "keyed by command" is loose, not false. The Map key is the joined event, matcher and command lines (`:318-323`), so a grader who reads it strictly may dock it. The score here does not depend on that phrase.
- Q8, Q10 and Q12 are NOT_IN_KB, not INCORRECT: the answers say the KB is silent, and the quoted grep confirms it. Each is settled by the code, so each is a depth gap that the name check cannot catch (none of the three is exported).

## KB fixes (this round)

These were applied before run 375 started, so run 375 measures them.

- `15_Additional_Modules_Design.md:234` (Q7): range `80-87`; returns `true` only for a `__pycache__/<stem>.pyc` whose `<stem>.py` is proven owned in the folder that holds `__pycache__`, and `false` for every other path.
- `32_Module_Detail_Root_A.md:589` (Q8, Q12): new bullets for `probedVersions` (`src/codex-trust.ts:165`, `codexVersionOf` at `:168-177`) and `pickCodexBuild` (`:216-231`, with `resolveCodexBuild` at `:207-214`).
- `32_Module_Detail_Root_A.md:638` (Q10): new bullet for `readOfferFacts` (`src/contribute-check.ts:228-239`), including its `readContributeState` use at `:152`.
- No change for Q2: the KB's `:1167 to :1168` range is correct.

## Name check

- Eight sample files: 67 exports, 0 unnamed before, 0 after.
- The name check cannot see Q8, Q10 or Q12, because `probedVersions`, `readOfferFacts` and `pickCodexBuild` are not exported, so the export regex never tests them.
- Global unnamed count: 211 before, 211 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py` after the fixes and this record: 917 `.md` files (the record itself is one); all links valid; AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 374 (66.7%) is below 80%, so runs 373 and 374 are not a pair. The next pair candidates are runs 375 and 376; both must reach 80%.
- Run 375 started in the background with seed 375: `dry-run-guard.ts`, `import-repo-list.ts`, `env-commands.ts`, `skill-command.ts`, `manifest-schema.ts`, `default-driver.ts`, `tool-registry.ts`, `env-resolution.ts`. Its prompt differs from run 374 on line 4 only.
