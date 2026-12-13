# K4 end-to-end validation, run 360 (2026-12-12)

**Result: 66.7% strict (8 of 12: CORRECT 6, BOUNDARY_OK 2). Sensitivity: 75.0% if Q1 or Q10 reads as correct; 83.3% if both do.**

## Set

- Sample: `random.Random(360)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `dry-run-guard.ts`, `hermes-hooks.ts`, `env-advisories.ts`, `self-improvement.ts`, `clone.ts`, `doctor-delivery.ts`, `session-owners.ts`, `contribute.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the shared template with only the rule-1 file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, copied after the run 359 fixes, limited to Read, Grep and Glob.
- Pipeline: started 11:58:15, done 12:00:04 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was not read.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `dryRunRefusal` (`dry-run-guard.ts:197`) | PARTIAL | The path builder, the `DRY_RUN_PREVIEW` refusal text, `ci extract-mr --output` and the exit code 1 (`src/index.ts:158`) are right. The answer states `import --from-iwiki`, `--from-tools` and `--from-claude` as refused without their exemptions: `--from-iwiki` is allowed with `--from-org`, `--from-repo` or `--from-repo-list`, and `--from-tools` and `--from-claude` are allowed with `--from-mr` or `--dir` (`:205-216`). `32_:1019` and `69_:75` state the rule without them; `14_:267` has "unless a source that previews is given". Fixed. |
| 2 | `envAdvisories` (`env-advisories.ts:41`) | CORRECT | Returns `[]` when the team env does not apply or the declarations fail (`:46`, `:50`), returns the `ignored` exports when there are no declarations (`:54`), and is printed by pull (`pull.ts:5042`), doctor (`doctor.ts:1277`), and `reportMissingSecrets` in mcp (`mcp-cmd.ts:68`) and env (`env-commands.ts:68`). |
| 3 | `shallowFetch` (`clone.ts:376`) | NOT_IN_KB | The KB named it at `32_:414` and `21_:48` without any behaviour. Code: reads the branch, runs `git fetch --depth=50 origin` (with the token header for github, gitlab and gitcode), then `git reset --hard origin/<branch>`, and returns `{ sha }`. Fixed in `32_`. |
| 4 | `lastInstructionsSection` (`hermes-hooks.ts:61`) | CORRECT | Reads `<home>/logs/agent.log` newest first. Returns `rendered`, `crowded-out` (the shared 8,000-character or 32-section budget), `too-long` (over `HERMES_SECTION_LIMIT`), `skipped`, or `unseen` when no line matches or the log is unreadable (`:62-84`). |
| 5 | callers of `recordSessionOwners` | CORRECT | `team-push.ts:1159` is the only caller. It passes `dataHomeKey(getDataHome(reportsConfig))` (`:1162`). KB `39_:1146` says the same. |
| 6 | callers of `remoteHeadSha` | CORRECT | `import-repo.ts:280` and `:286` are the only callers. KB `32_:418` lists `:280`. |
| 7 | `ownsInstructionsPlugin` (`hermes-hooks.ts:241`) | NOT_IN_KB | The KB had only the call site (`33_:286`). Code: true when `<home>/plugins/teamai-instructions` does not exist. When it exists, true only if `plugin.yaml` carries teamai's marker, so a missing (`absent`) or unmarked (`foreign`) file refuses (`src/utils/fs.ts:722`). Fixed in `33_`. |
| 8 | `HERMES_SECTION_LIMIT` (`hermes-hooks.ts:40`) | CORRECT | `4000`, the character cap of one prompt section. A larger section is skipped and reported, not truncated. It is passed as `max_chars` (`:309`). |
| 9 | `creditedPrompts` (`session-owners.ts:461`) | CORRECT | Returns `undefined` when the credit mixes no such parts (`:466`) and when no transcript places them (`:521`). KB `34_:403` says the same. |
| 10 | `shallowClone` (`clone.ts:271`) | PARTIAL | The throw is right: `git clone failed (exit N): <stderr, token redacted>` at `:310`, which matches the KB's `git <cmd> failed` pattern. The `localPath` part is missing: the clone first removes whatever is at `localPath` and creates the directory (`:283-284`). The KB had only the failed-clone removal (`32_:413`). Fixed in `32_`. |
| 11 | `rebuildIndexAfterContribute` (`contribute.ts:68`) | BOUNDARY_OK | The code states no duration and has no timer or item bound on the rebuild. The answer gives no figure. Its order is right: before publish (`:473`), and after publish only when something was published (`:486-488`). |
| 12 | Hermes rendering of `HERMES_INSTRUCTIONS_SECTION` | BOUNDARY_OK | Whether Hermes renders the section next session depends on Hermes's shared budget and plugin settings. teamai reads only `agent.log`, after the fact (`hermes-hooks.ts:57-59`). The answer says so. |

Totals: CORRECT 6 (Q2, Q4, Q5, Q6, Q8, Q9); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 2 (Q1, Q10); NOT_IN_KB 2 (Q3, Q7); INCORRECT 0. Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q1 is PARTIAL, not INCORRECT. The answer repeats an unqualified import rule that two KB lines (`32_:1019`, `69_:75`) also state. The rule is false for inputs such as `import --from-tools --from-mr`, so a strict reader could call it INCORRECT. The pass count is the same either way.
- Q10 is PARTIAL, not INCORRECT. The throw is right. The `localPath` part omits a behaviour the KB also lacked. The answer says the KB "does not mention localPath", yet also says a failed clone removes its target, so the two statements conflict.
- Q2 is CORRECT. Its callers were checked, including `reportMissingSecrets` for mcp and env.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: the dry-run decision line (the import exemptions, `:1019`); a new `Clone target` bullet (the pre-clone removal at `:283-284` and the clone error at `:310`); a new `shallowFetch` bullet (`:376`, `:380`); the run 359 route bullet changed to markdown-link citations, the file's convention.
- `69_Deep_Branches_Round25.md:75`: the import exemptions.
- `33_Module_Detail_Root_B.md`: an `ownsInstructionsPlugin` bullet (the states it refuses, and its return when the directory is missing).
- `21_Module_Index_Root_A.md` (clone row) and `22_Module_Index_Root_B.md` (hermes-hooks row): the 11 unnamed exports (`CloneOpts`, `CloneResult`, and nine hermes names).

These fixes were applied before run 361 starts, so run 361 measures them.

## Name check

- Eight sample files: 91 exports, 11 unnamed before the round, 0 after (nine in `hermes-hooks.ts`, two in `clone.ts`).
- Global unnamed count: 532 before, 521 after (`/tmp/k4_unnamed.txt`).

## Validation

- `validate_kb.py`: all links valid (902 files, counted before this record was written). Bidirectional 81/81. AI Quick Reference 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 359 (58.3%) and 360 (66.7%) are below 80%, so they are not a pair. The next pair candidates are runs 361 and 362.
