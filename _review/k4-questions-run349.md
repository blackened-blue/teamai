# K4 round 349: questions and writer key

Writer: a fresh `claude -p` process with `--add-dir` on `src/` and `--allowedTools Read Grep Glob`, run from an empty directory outside the knowledge base. It had not read the knowledge base. Sample: `random.Random(349).sample(files, 8)` over the 216 top-level `src/*.ts` files, excluding tests and `.d.ts`: launch-context.ts, opencode-version.ts, machine-id.ts, global-options.ts, team-push.ts, instruction-targets.ts, read-only.ts, env-sh-exports.ts.

## Questions

1. Which module exports `explainRunMode`, and what does it do?
2. Which module exports `getMachineId`, and what does it do?
3. Which module exports `GLOBAL_OPTIONS`, and what does it do?
4. Which module exports `mergeStatsWithinTeamSkills`, and what does it do?
5. Which module calls `assertNotReadOnly`, other than its own file?
6. Which module calls `resolveInstructionTargets`, other than its own file?
7. Which inputs does `hookLimitProblem` refuse, and what does it return for an allowed input?
8. Where is `RECORD_FILE` defined, and what does it hold?
9. What does `readRecord` return when the record file exists but is not valid JSON?
10. What does `editBlock` return when a block's start marker appears twice in the content?
11. How many seconds does `reportUsage` take to resolve when the push to the team repo is slow?
12. If the OpenCode binary takes longer than 5 seconds to print its version, does `opencodeMajorVersion` resolve to 2?

## Writer answer key

Q1: `launch-context.ts` exports `explainRunMode`, which returns the run mode and its source. It uses `TEAMAI_MODE` when that parses as attended or unattended; otherwise it picks `unattended` when `CI` is set and `attended` when it is not. A non-empty invalid `TEAMAI_MODE` is kept as `ignored` in the result. | Sources: launch-context.ts:43-55

Q2: `machine-id.ts` exports `getMachineId`, which caches the first result for the process lifetime. The first call runs `detectMachineId`, which uses `ioreg` on darwin, `reg` on win32, and `/etc/machine-id` or `/var/lib/dbus/machine-id` otherwise. If the platform read returns nothing or throws, it falls back to `os.hostname()`, then to an empty string. | Sources: machine-id.ts:27, machine-id.ts:37-42, machine-id.ts:45-65

Q3: `global-options.ts` exports `GLOBAL_OPTIONS`, a list of `[flags, description]` pairs for the root program's own options, which come before any subcommand. It holds `--dry-run`, which previews with no changes and makes a command with no preview exit 1 without running, and `-v, --verbose`. The file's comment says `index.ts` registers them and that recall adoption skips them (#884). | Sources: global-options.ts:2-9

Q4: `team-push.ts` exports `mergeStatsWithinTeamSkills`, which keeps only the new events whose skill name is in `teamSkills`. It then passes that filtered list to `mergeStats` together with the existing stats. Names published before the filter existed are kept, and an empty catalog only blocks new additions. | Sources: team-push.ts:160-163, team-push.ts:165-172

Q5: `assertNotReadOnly` is defined in `read-only.ts` and called from `contribute.ts`, `import-from-mr.ts`, `maintenance/promotion-publish.ts`, `pkg/commands.ts`, `push-file.ts`, `push.ts`, `remove.ts`, and `save-session.ts`. `hook-handlers.ts` mentions it only in a comment, not a call. | Sources: read-only.ts:10, contribute.ts:396, import-from-mr.ts:414, maintenance/promotion-publish.ts:25, pkg/commands.ts:239, push-file.ts:131, push.ts:1297, remove.ts:46, save-session.ts:146, hook-handlers.ts:1470

Q6: `resolveInstructionTargets` is defined in `instruction-targets.ts`, and its calls inside that file (lines 367 and 502) are excluded. Other non-test callers are `doctor-delivery.ts`, `local-agent.ts` (twice), `pull.ts` (twice), `recall-toggle.ts`, `teamai-only-files.ts`, and `uninstall.ts`. | Sources: instruction-targets.ts:418, instruction-targets.ts:367, instruction-targets.ts:502, doctor-delivery.ts:2997, local-agent.ts:4564, local-agent.ts:4635, pull.ts:3553, pull.ts:4847, recall-toggle.ts:104, teamai-only-files.ts:81, uninstall.ts:1560

Q7: `hookLimitProblem` refuses text when `hook.limit` is set and `text.length` is greater than it, returning a message that names the tool, the text length, and the limit. An allowed input, one with no limit or text no longer than the limit, returns `null`. | Sources: instruction-targets.ts:193-199

Q8: `RECORD_FILE` is the constant `'env.sh.exports.json'`. `envShExportsPath` joins it onto the directory of the env.sh path, so the record sits beside env.sh, as the file header also says. | Sources: env-sh-exports.ts:2-3, env-sh-exports.ts:21, env-sh-exports.ts:87-89

Q9: `readRecord` returns an empty Map. `JSON.parse` throws, the error is caught and `raw` stays `null`, and `RecordSchema.safeParse` then fails. It logs a debug line saying the file is ignored until the next pull rewrites it, and it does not throw. | Sources: env-sh-exports.ts:96-102, env-sh-exports.ts:104-110

Q10: `editBlock` returns `{ malformed: true }` and leaves the content unedited, because the check requires exactly one start and one end marker. `planFile` turns that into a warning and returns `null`, so the file is left unchanged. | Sources: instruction-targets.ts:636-637, instruction-targets.ts:653, instruction-targets.ts:743-747

Q11: The code does not settle this. `reportUsage` resolves only after the push through `updateReports` and its success bookkeeping, and it sets no timeout of its own, while the caller may bound its wait. The push's duration depends on the network, the remote repo, and the reports lock, and none of these are shown in the eight files, and `updateReports` is defined outside them. | Sources: team-push.ts:1084-1085, team-push.ts:1280-1293

Q12: The code does not settle this. `opencodeMajorVersion` only chains `probeVersion(binary)` into `opencodeMajorOf`, and its doc comment claims a 5-second limit with a V2 fallback. That timeout and fallback live in `probeVersion` and `opencodeMajorOf`, imported from `@teamai/shared/exec` and `@teamai/tool-core/launch`, which are not among the eight files. | Sources: opencode-version.ts:5-6, opencode-version.ts:10-15, opencode-version.ts:20

## Key notes (checked during grading)

- Q1: right. `explainRunMode` (`src/launch-context.ts:43-55`) returns `ignored` only for a non-empty value that fails `RunModeSchema`.
- Q5: right. The grep of non-test files shows the eight callers the key lists, plus the comment at `src/hook-handlers.ts:1470`.
- Q6: right. The key's caller list matches the grep of non-test files, with the two calls inside `instruction-targets.ts` (`:367`, `:502`) excluded.
- Q7: right. `src/instruction-targets.ts:194` returns `null` when there is no limit or the text fits.
- Q8: right. `RECORD_FILE` is `src/env-sh-exports.ts:21`, and `envShExportsPath` joins it at `:88`.
- Q9: right. `src/env-sh-exports.ts:104-110` logs the debug line and returns an empty map on a failed parse.
- Q10: the first two sentences are right (`src/instruction-targets.ts:653`). The `planFile` claim (`:743-747`) is checked during grading.
- Q11: wrong (writer key). The reports push goes through `updateReports`, `updateImpl` and `commitAndPushAt`, and pushes on `createGitWithBlockTimeout` (`src/utils/branch-worktree.ts:923`), which ends a git command that produces no output for 30 s. `reportUsage` sets no limit of its own. Graded NOT_IN_KB.
- Q12: wrong (writer key). `probeBinary` returns `''` when the 5 s timeout fires (`packages/shared/src/exec.ts:102-116`), and `opencodeMajorOf('')` returns `ASSUMED_OPENCODE_MAJOR` = 2 (`packages/tool-core/src/launch.ts:35-39`). Graded NOT_IN_KB.
