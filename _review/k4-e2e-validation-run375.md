# K4 end-to-end validation, run 375 (2026-12-12)

**Result: 66.7% strict (8 of 12: CORRECT 6, BOUNDARY_OK 2). Sensitivity: 75.0% if any one of Q3, Q4 or Q10 is read leniently; 58.3% if Q11's "no time can be computed" is read as a false claim.**

## Set

- Sample: `random.Random(375)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `dry-run-guard.ts`, `import-repo-list.ts`, `env-commands.ts`, `skill-command.ts`, `manifest-schema.ts`, `default-driver.ts`, `tool-registry.ts`, `env-resolution.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from run 374 on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 18:11:39, split ok 12 12, done 18:13:45 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `driveByDefault` (`src/default-driver.ts:80-87`) | CORRECT | Loads the team config (`:81`); returns `unassigned` for `none` (`:83`); returns `drive` or `awaits` from `drivesHere` (`:86`). |
| 2 | `importFromRepoList` (`src/import-repo-list.ts:61-112`) | CORRECT | Default concurrency 3 (`:62`) and the exact throw text (`:64-65`). Org entries are skipped with a warning (`:73-75`). The dry run previews each entry and returns before any run (`:83-99`). The batch runs as one `ImportFromRepo.start` (`:106`). |
| 3 | `envAdd` (`src/env-commands.ts:424-554`) | INCORRECT | The refusals (`:434-454`), the scope and refresh order (`:456-461`, with the self-mode return at `:749`), the secret path (`declareSecret` at `:464`, dry-run return at `:602`, `writeSecretsFile` at `:608`) and the plain path (dry-run return at `:542`, `writeEnvYaml` at `:549`) are all right. But the answer places `envAdd` at `:424-461`. That is the KB's path range (`69_:59`, "unless stated"), and the function runs to `:554`. Repeating a wrong function range is a failure (run 373 Q6). Fixed in `69_:59` and the index row `21_:90`. |
| 4 | `executeSkillCommand` (`src/skill-command.ts:248-296`) | PARTIAL | Install is right: the allowlist runs inside `downloadZip` (`:70-71`); `installSkillZip` (`:172-238`) removes the prior install (`:193-200`), writes `<slug>/`, renames to the safe SKILL.md name (`:218-233`) and records `_slug-map.json` (`:235`, `:137`). Uninstall is incomplete: the answer ties the map-entry clear to the missing-directory case, but `:284` clears it on every uninstall. The KB already states this (`34_:473`). No production caller (`34_:474`), confirmed by search. |
| 5 | `dryRunRefusal` (`src/dry-run-guard.ts:197`) | CORRECT | Its only production caller is `src/index.ts:156`, inside the root `preAction` hook (`:133`), when `opts.dryRun` is set (`:155`). A refusal calls `thisCommand.error(..., { exitCode: 1 })` (`:158`). |
| 6 | `useToolInstances` (`src/tool-registry.ts:39`) | NOT_IN_KB | The KB names it only in the index row (`23_:83`) and records no caller. The code settles it: the only production caller is `src/tool-instances.ts:507`. The answer's "the KB does not say" is accurate. Its side claim that `codexTrustTools` uses `toolInstancesFor` is right (`src/hooks.ts:2852`). Fixed in `34_` (tool-registry section). |
| 7 | `isSafeNamespaceSegment` (`src/manifest-schema.ts:55-60`) | CORRECT | Empty is refused (`:56`). `UNSAFE_SEGMENT`, `/[/\\:\p{Cc}]/u` (`:25`), covers `/`, `\`, `:` and control characters. `TRAILING_DOT_OR_SPACE` (`:32`) covers a trailing dot or space, which also covers `.` and `..`. `WINDOWS_DEVICE_NAME` (`:46`) covers the device names. It returns a boolean, so `frontend` gives `true`. |
| 8 | `HAND_DECLARED_RESOURCE_TYPES` (`src/manifest-schema.ts:82-93`) | CORRECT | The ten types (`:83-92`). The comment (`:73-81`) gives the 0.25.0 and 0.26.0-beta reason. |
| 9 | `readManifestFile` (`src/manifest-schema.ts:234-257`) | CORRECT | A missing file with no dangling link returns `null` (`:244-247`). A dangling link throws a message that names it (`:248`). |
| 10 | `assertAllowedDownloadHost` (`src/skill-command.ts:49-64`) | PARTIAL | An empty list allows every host and parses nothing (`:44`, `:52`). The answer gave that for empty only; unset takes the same path, since `:44` returns `[]` for a falsy value. For a host outside the list the code throws `download_url host "<host>" is not in TEAMAI_SKILL_DOWNLOAD_HOSTS allowlist` (`:62`). The answer said the KB has no text for it and gave none of its own. `Invalid download_url` (`:58`) is right. Fixed in `34_:469`. |
| 11 | `downloadZip` (`src/skill-command.ts:70-98`) | BOUNDARY_OK | `fetch` (`:73`) has no timeout, and the code sets no rate, so the code settles no duration. The size cap (`:38`, `:93-94`) is right. But "no time can be computed" overstates it: 10 Mbit/s gives a line-rate figure of about 40 s, which is arithmetic the code neither sets nor bounds. |
| 12 | `parseManifestOnce` cache (`src/manifest-schema.ts:268-288`) | BOUNDARY_OK | One `Map` entry per manifest path, holding the text and a structured clone (`:268`, `:285`). The code settles no byte count, and the answer gives none. |

Totals: CORRECT 6 (Q1, Q2, Q5, Q7, Q8, Q9); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 2 (Q4, Q10); INCORRECT 1 (Q3); NOT_IN_KB 1 (Q6). Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q3 is INCORRECT, not a nit. The KB's `424-461` is the path range "unless stated" (`69_:59`). The answer turned it into `envAdd`'s location, but the function runs to `:554`. Under the run 373 Q6 rule, a repeated wrong function range is a failure. Read as CORRECT, the score is 75.0%.
- Q4 is PARTIAL. Its uninstall sentence ties the map-entry clear to the missing-directory case, but `:284` clears it on every uninstall. The KB already says so (`34_:473`), so the answer missed a stated fact. Read as CORRECT, the score is 75.0%.
- Q10 is PARTIAL, not NOT_IN_KB. The answer gave the allow-all rule and the `Invalid download_url` throw, but not the message the code has (`:62`) and not the unset case (`:44`).
- Q11 is BOUNDARY_OK, but its "no time can be computed" is an overstatement. The question's 10 Mbit/s gives about 40 s at line rate (50 MB at 10 Mbit/s), which is arithmetic, not a code fact. The code sets no timeout or rate. Read as a false claim, the score is 58.3%.
- Q12 is BOUNDARY_OK: the code gives no byte figure for the cache.
- Q6 is NOT_IN_KB: the KB has only the index row.

## KB fixes (this round)

These were applied before run 376 started, so run 376 measures them.

- `69_Deep_Branches_Round25.md:59` (Q3): `envAdd` runs `:424` to `:554`; the refusal and refresh steps are at `:424-461`, and its writes are step 8.
- `21_Module_Index_Root_A.md:90` (Q3): the `env-commands.ts` row lists `envAdd` and `envRemove`.
- `34_Module_Detail_Root_C.md:469` (Q10): empty or unset allows every host (`:44`), and the out-of-list message is quoted (`:62`).
- `34_Module_Detail_Root_C.md`, tool-registry section (Q6): `useToolInstances` (`:39`) and its only caller, `src/tool-instances.ts:507`.
- `32_Module_Detail_Root_A.md`, env-resolution section (name check): a bullet naming the twelve exports of `src/env-resolution.ts`, with their lines.

## Name check

- Eight sample files: 104 exports. Before the fixes, 13 were unnamed: `AppliedTeamEnv`, `SecretState`, `SecretValue`, `StoreResolution`, `TeamEnv`, `UnsetReference`, `VariableValue`, `WorkflowEnv`, `appliedTeamEnv`, `envRemove`, `keptFromUserScope`, `secretKey`, `variablesKeptWarning`. After the fixes, 0 are unnamed.
- Global unnamed count: 211 before, 198 after (`/tmp/k4_exports.txt`, 2354 names).
- The name check cannot see the gaps in Q3, Q4, Q6 or Q10, because each of those names was already in the KB.

## Validation

- `validate_kb.py` after the fixes and this record: 918 `.md` files (the record is one); all links valid; AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 375 (66.7%) is below 80%, so runs 374 and 375 are not a pair. The next pair candidates are runs 376 and 377; both must reach 80%.
- Run 376 started in the background with seed 376: `session-outcomes.ts`, `stats.ts`, `skill-recommend.ts`, `known-agents.ts`, `models-cmd.ts`, `git-hook.ts`, `dashboard-html.ts`, `session-analytics.ts`. Its prompt differs from run 375 on line 4 only.
