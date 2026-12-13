# K4 end-to-end validation, run 372 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 9). Sensitivity: 83.3% if Q11 counts as BOUNDARY_OK.**

## Set

- Sample: `random.Random(372)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `codebuddy-team-hooks.ts`, `skill-directory.ts`, `workflow-published-runs.ts`, `team-push.ts`, `import-repo.ts`, `env-advisories.ts`, `code-knowledge-recall.ts`, `post-pull.ts`. The seed-372 list was reproduced before use.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt is the run 351 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 17:45:59, split ok 12 12, done 17:48:35 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and the raw writer output were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `encodeCodebuddyProjectGate` (`src/codebuddy-team-hooks.ts:22-24`) | CORRECT | Exported. It encodes `{ root, children }` as base64url JSON, so the value holds only letters, digits, `-` and `_`. The KB caller `src/hooks.ts:2021-2022` (the Windows and dual-runner branch) is right. A second caller, `codebuddy-team-hooks.ts:91`, is not named, and the question did not ask for callers. |
| 2 | `describeSkippedSkillDirectory` (`src/skill-directory.ts:67-77`) | CORRECT | Exported. The format is `Skipped <skill> (<tool>): <why>. <next>`. `members-link` says to remove the link, `not-directory` says to move the file aside and run `teamai pull` again, and every other kind says to point the skill directory inside the same repository. |
| 3 | `PublishedRuns` (`src/workflow-published-runs.ts:386`) | CORRECT | Exported, with `list`, `candidates`, `resumable` and `standing`. The module header matches the answer. The two KB call claims match the code: `standings` uses `PublishedRuns.standing` (`src/dashboard/workflow-runs.ts:337`), and `listHandoffs` uses `PublishedRuns.list` (`:409`). |
| 4 | `envAdvisories` (`src/env-advisories.ts:41-50`) | CORRECT | Exported. It returns `[]` when the team env does not resolve or the declarations fail to read. With no declarations it returns only the `ignored-export` advisories. |
| 5 | callers of `runDeclaredPostPull` (`src/post-pull.ts:73`) | CORRECT | The only caller outside its file is `src/pull.ts`: the import at `:97` and the call at `:4449`. The answer cites the import line, which is accurate. |
| 6 | callers of `runCodebuddyTeamHook` (`src/codebuddy-team-hooks.ts:152`) | CORRECT | The only caller is `src/index.ts:1517-1518`, as the answer says. |
| 7 | `findSkillDirectoryBlock` (`src/skill-directory.ts:21-59`) | CORRECT | Refuses `outside-base`, `not-directory`, `members-link` (unless `keepSkillLink`), `broken-link`, `link-outside-base` and `link-to-other-repository`. An allowed target returns `null`. An `ENOENT` stops the walk, so a path that does not exist yet is not refused. |
| 8 | `RELATION_WEIGHT` (`src/code-knowledge-recall.ts:53-56`) | CORRECT | Defined at `:53-56`. The weights are DEPENDS_ON 3, REFERENCES 2, MAPS_TO 2 and CONTAINS 1. |
| 9 | `publishedHead` (`src/import-repo.ts:256-260`, not exported) | NOT_IN_KB | The KB does not name `publishedHead`. The code settles the answer: a missing `source-manifest.json` gives `undefined`, through the read's `catch`. The answer was right that the KB is silent, so this is a KB gap, not a false claim. Fixed in `33_`. |
| 10 | `repoSourceOf` (`src/import-repo.ts:234-241`) | CORRECT | Throws `Unsupported repo URL: <url>` (`:237`) when no provider matches. It returns no value and no flag. The KB line that `repoSlugForUrl` throws the same error (`:213`) is right. |
| 11 | `readHookPayload` (`src/codebuddy-team-hooks.ts:118-145`) | NOT_IN_KB | The answer is right that the KB has no 1,000 ms cutoff and no delivery time. The code settles a cutoff, though: a 1 s timer (`:134`) ends the read, stdin is destroyed, and the bytes received so far are returned (`:142-144`). The answer gave no figure for it. The 1000 ms figure it cites (`EXITED_DRAIN_MS`, `src/workflow/runtimes/stdio.ts:20`) is a different timer, and the answer says so. Fixed in `32_`. |
| 12 | cold pull against `COLD_PULL_WORST_CASE_MS` and `PULL_TIMEOUT_MS` | INCORRECT | The arithmetic is right: 25 s + 90 s = 115 s, under 120 s, which `src/__tests__/post-pull.test.ts:82` also checks. The KB claim that only a test reads `COLD_PULL_WORST_CASE_MS` is right. But the answer says the `src/hook-handlers.ts` comment "gives no durations". It does: `:103-105` says cold pulls measured 10-25 s, and that the shared 15 s budget cut them short. A false claim about the code makes the answer INCORRECT. Fixed in `33_`. |

Totals: CORRECT 9 (Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q10); NOT_IN_KB 2 (Q9, Q11); INCORRECT 1 (Q12). Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q11 is NOT_IN_KB, not BOUNDARY_OK. The question asks how long a real host takes to deliver stdin, which the code cannot settle. But the code does settle a 1 s cutoff that truncates a slow payload, and the answer gave no figure for it. Read as BOUNDARY_OK, 83.3%.
- Q12 is INCORRECT, not NOT_IN_KB, because of the false "gives no durations" claim. The strict score is 75.0% either way.
- Q9 is NOT_IN_KB, not a boundary answer: the return value for a missing manifest is settled by the code.

## KB fixes (this round)

These were applied before run 373 started, so run 373 measures them.

- `33_Module_Detail_Root_B.md`: `publishedHead` and its `undefined` results, after the `recordRepoSync` bullet (Q9); the `PULL_TIMEOUT_MS` comment's measured 10-25 s cold pulls and the earlier shared 15 s budget (Q12).
- `32_Module_Detail_Root_A.md`: the `readHookPayload` 1 s stdin cutoff, after the `runCodebuddyTeamHook` run bullet (Q11).

## Name check

- Eight sample files: 65 exports, 0 unnamed before, 0 after.
- Global unnamed count: 211 before, 211 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py` after the fixes and this record: 915 `.md` files; all links valid; AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 372 (75.0%) is below 80%, so runs 371 and 372 are not a pair. The next pair candidates are runs 373 and 374; both must reach 80%.
