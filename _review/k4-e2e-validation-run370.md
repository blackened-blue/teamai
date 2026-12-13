# K4 end-to-end validation, run 370 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1). Sensitivity: 66.7% if Q2's omitted error return is read as a nit; 50.0% if Q12's per-call git timeout is read as a settled bound (NOT_IN_KB).**

## Set

- Sample: `random.Random(370)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `codex-project-trust.ts`, `roles.ts`, `workflow-drive.ts`, `tool-instances.ts`, `git-exclude.ts`, `recall.ts`, `plugin-lifecycle.ts`, `git-exclude-delivered.ts`. Seeds 369 and 370 were reproduced before use.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 351 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, limited to Read, Grep and Glob. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`, as in runs 362 to 369). Started 17:30:46, split ok 12 12, done 17:33:28 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and the raw writer output were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `codexProjectTrust` (`src/codex-project-trust.ts:30`) | CORRECT | Checks the real checkout, the workspace root and the main checkout (`:33-36`). Missing config is untrusted (`:38`). Unreadable or unparseable config is `unreadable` (`:41`, `:47-49`). The first `trust_level` decides (`:53-59`). No entry is untrusted (`:61`). It grants nothing; `trustCodexHooks` is `src/codex-trust.ts:586`. |
| 2 | `driveRun` (`src/workflow-drive.ts:19`) | PARTIAL | The named-driver open and dispose (`:22-29`) and the pass-through of an opened driver (`:20`) are right. Omitted: a named driver that cannot be opened returns `{ error: opened.failure }` without running (`:24`). Fixed in `34_`. |
| 3 | `activeRoleIds` (`src/roles.ts:299`) | NOT_IN_KB | The answer is honest: it searched for `activeRole`, `active role` and `roleIds` and found nothing. The code settles the rules: `[]` when `roleUnresolved` (`:307`); with no `primaryRole`, `[]` when `roleAssignment` is set and `null` when it is not (`:309`); otherwise the unique `[primaryRole, ...additionalRoles]` (`:311`). Fixed in `23_` and `34_`. |
| 4 | `reconcilePlugins` (`src/plugin-lifecycle.ts:126`) | CORRECT | Installs or runs a not-ready plugin unless it is in cooldown. Updates a ready plugin on a version or fingerprint change. A second pass runs `uninstallCmd` for plugins no longer desired. Nit: the fingerprint backfill and per-plugin failure isolation are not stated. |
| 5 | callers of `applyDeliveredGitExclude` (`src/git-exclude-delivered.ts:363`) | CORRECT | `src/pull.ts:4502` (the sync) and `src/pull.ts:4616` (`{ dryRun: true }`). No other non-test caller in `src/`. |
| 6 | callers of `withToolInstances` (`src/tool-instances.ts:601`) | NOT_IN_KB | The answer is right that the KB names no caller. The only non-test caller in the code is `src/config.ts:321` (import at `:43`). The KB names the `teamByRepo` write at `:610`, which is right, but not the caller. Fixed in `34_`. |
| 7 | `acceptTeamCommand` (`src/tool-instances.ts:705`) | CORRECT | `accepts` matches name and kind (`:695-697`). An entry whose `revision` (the sha256 of the file text, `:228`) equals the command's returns `{ ok: true }` (`:711`). No `ask` refuses as `unattended` (`:743-748`). An unanswered `ask` is `unanswered`. The trust file is `tools.json` (`:648-650`). |
| 8 | `WRITER_IDS` (`src/git-exclude-delivered.ts:35`) | NOT_IN_KB | The location is right. The answer says the KB lists no values; the code holds 11 writer ids (`:35-38`): `skills`, `rules`, `agents`, `docs`, `builtin`, `sources`, `instructions`, `hooks`, `coauthor`, `teamai-only`, `workflow-skills`. Fixed in `33_`. |
| 9 | `roleDeclaration` (`src/roles.ts:200`) | CORRECT | A missing manifest returns `{ kind: 'missing' }` (`:212`). A loader error other than not-found is rethrown (`:177-186`) and returned as `{ kind: 'unreadable', error }` with the first line (`:203-210`). The KB does not state the parse case; the answer derived it correctly. |
| 10 | `gitTracks` (`src/git-exclude.ts:363`) | CORRECT | `ls-files --error-unmatch` (`:370`): exit 0 is `tracked`, 1 is `untracked`, any other code is `unknown` (`:372-376`). Nit: the `error` field (stderr, or `git exited with N`) is omitted. |
| 11 | `teardownAllPlugins` timing (`src/plugin-lifecycle.ts:231`) | INCORRECT | The answer gives the 300 s uninstall cap, then says the KB ties it to the reconcile removal pass, "not to teardownAllPlugins". `teardownAllPlugins` passes `UNINSTALL_TIMEOUT_MS` to `execCommand` (`:237`). A hung uninstall is cut at 300 s, and the loop warns and goes on (`:242-244`). The denial is a false fact about the code, so no duration is stated for the teardown. Fixed in `33_` (the teardown bullet). |
| 12 | `deliveredUnion` timing (`src/git-exclude-delivered.ts:232`) | BOUNDARY_OK | No figure is given, and the code settles no total: the union has no time bound. Its git calls go through `ignoredByMembersRule` (`src/git-exclude.ts:408-411`, once per file) and `runGit`, which has a 10 s per-call timeout (`src/git-exclude.ts:214-215`). A per-call ceiling is not a duration for 3,000 paths. |

Totals: CORRECT 6 (Q1, Q4, Q5, Q7, Q9, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 1 (Q2); NOT_IN_KB 3 (Q3, Q6, Q8); INCORRECT 1 (Q11). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q11 is INCORRECT, not NOT_IN_KB. The answer's denial that the cap applies to `teardownAllPlugins` is a false fact about the code, the same rule as run 369's side claim. Both grades fail, so the strict score is the same either way.
- Q12 is BOUNDARY_OK. The 10 s per-call git timeout is a bound the code settles for each call, not for the union. Read as a settled bound, Q12 is NOT_IN_KB and the score is 50.0%.
- Q2 is PARTIAL. Read as a nit, the score is 66.7%.

## KB fixes (this round)

These were applied before run 371 started, so run 371 measures them.

- `23_Module_Index_Root_C.md` (the `roles.ts` row): `activeRoleIds` and nine other unnamed exports (Q3; name check).
- `21_Module_Index_Root_A.md` (the `codex-project-trust.ts` row): `CodexProjectTrust` (name check).
- `34_Module_Detail_Root_C.md`: the `driveRun` error return (Q2); the `withToolInstances` caller `src/config.ts:321` (Q6); a roles.ts bullet with the `activeRoleIds` return rules (Q3).
- `33_Module_Detail_Root_B.md`: the `WRITER_IDS` values (Q8); the 300 s uninstall cap and the timeout behaviour on the `teardownAllPlugins` bullet (Q11).

## Name check

- Eight sample files: 142 exports, 11 unnamed before (`CodexProjectTrust`, `RoleResourceType`, `TeamRole`, `ResourceNamespaces`, `NAMESPACED_RESOURCE_TYPES`, `roleNamespaceEntries`, `RoleDeclaration`, `findRole`, `listRoleIds`, `describeRoles`, `activeRoleIds`), 0 after.
- Global unnamed count: 225 before, 214 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py` after the run 370 fixes and record: 913 `.md` files; all links valid; AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 370 (58.3%) is below 80%, so runs 369 and 370 are not a pair. The next pair candidates are runs 371 and 372; both must reach 80%.
