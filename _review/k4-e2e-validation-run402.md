# K4 end-to-end validation, run 402 (2026-12-13)

**Result: 91.7% strict (11 of 12: CORRECT 9, BOUNDARY_OK 2; NOT_IN_KB 1). 83.3% if any one of Q9, Q11 or Q12 counts as a failure. Run 402 is at or above 80%, so runs 402 and 403 are the pair under test. Run 401 (58.3%) is not part of it. Run 403 has started.**

## Set

- Sample: `random.Random(402)`, k=8, over the top-level `src/*.ts` candidates: `webhook.ts`, `openclaw-home.ts`, `codebase-cmd.ts`, `shared-instruction-source.ts`, `score-drain.ts`, `lint-resource-graph.ts`, `known-agents.ts` and `hermes-config.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, in the background. Started 03:05:21, split ok, done 03:07:30 (+07), per `pipeline.status`. No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 402` differs from the run 401 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for each claim the answers rely on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `resolveOpenclawWorkspace` (`src/openclaw-home.ts:81`) | CORRECT | The module and line are right. An existing `workspacePath` returns `found` (`:85`). The candidate is the agent default's `workspace` (`:89`), then `OPENCLAW_WORKSPACE_DIR` (`:90`), then `<stateDir>/workspace` (`:96`). An invalid `openclaw.json` returns `unreadable-config` with a `fallback` (`:100-101`). A parsed config returns `found` or `none` (`:104`). `22_:84` and `33_:919` agree. |
| 2 | `hermesContextFileBudget` (`src/hermes-config.ts:23`) | CORRECT | A positive `context_file_max_chars` gives `explicit: true` (`:30-31`). Otherwise the default is 20,000 with `explicit: false` (`:34`). A parse failure returns the default with `error` (`:35-36`). `22_:36` and `33_:258` agree. |
| 3 | `existingSharedInstructionDirs` (`src/shared-instruction-source.ts:38`) | CORRECT | It runs `readdir` on each of `claudemd` and `agentsmd` (`:17`, `:42`). Only ENOENT means absent (`:46`). Other errors are thrown (`:47`). The result is sorted with `agentsmd` first (`:55`, `:62-63`). `23_:62` and `34_:460-462` agree. |
| 4 | `startDeepEnrich` (`src/codebase-cmd.ts:49`) | CORRECT | It takes `lockTeamwiki(target)` before the run (`:64`). It reads `concurrency` from the `teamai-codebase-deep-enrich` default folder (`:63`) and starts the run through `runShortcut` (`:70`). It is called at `:242` and imported at `src/index.ts:2251`. `21_:51`, `32_:477-478` and `32_:481` agree. |
| 5 | Caller of `lintResourceGraph` outside its file | CORRECT | `src/codebase-cmd.ts` is the only production caller. `lintResourceGraphForMember` (`:349-352`) calls it, and the `--lint` paths at `:303` and `:323` call that wrapper. `viz.ts` calls `computeLintResourceGraph` (`:509`, `:527`), not `lintResourceGraph`. `32_:476` agrees. |
| 6 | Callers of `sendWebhook` outside its file | CORRECT | Two modules call it. `src/hook-handlers.ts` calls it from `sendWebhookEvent` (`:1302-1324`), which the `skill-use` path (`:598`) and the mapped hook events (`:1342`) use. `src/index.ts` calls it from `notifyWebhook` (`:104-111`, call at `:107`). `34_:917` and `71_:137` agree. |
| 7 | `enableHermesPlugin` return and writes | NOT_IN_KB | The code returns `false` and writes nothing when `name` is in `plugins.disabled` (`src/hermes-config.ts:400`), or already in `plugins.enabled` (`:404`). Otherwise it appends `name` to `plugins.enabled`, writes config.yaml and returns `true` (`:405-408`). The answer says the KB does not cover this, and it does not: `33_` names the function only as an import (`:274`). Its account of `isHermesPluginDisabled` is right. KB gap fixed. |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | The line is right. Each `KnownAgent` has `id`, `displayName`, `category` and `skillsPath` (`:71-79`). The first entry is `claude` with `.claude/skills` (`:89`). The last is the central `agents` entry with `.agents/skills` (`:138`, the array closes at `:139`). `AgentCategory` is `coding`, `lobster` or `central` (`:69`). `22_:62` and `33_:607` agree. |
| 9 | `loadWebhookConfig` with no usable `teamai.yaml` | CORRECT | `loadTeamConfig` returns `null` when `teamai.yaml` is missing (`src/config.ts:312-316`) or invalid (`:322-325`). `loadWebhookConfig` then throws `No usable team config (teamai.yaml) in <path>.` (`src/webhook.ts:154`). The answer flagged its inference from the wording, and the code confirms it. `34_:915` names the throw, and the explicit null path is now documented there. |
| 10 | `readSoulRules` when SOUL.md is absent | CORRECT | `readFileSafe` returns `null` for any read failure (`src/utils/fs.ts:198-204`), so `readSoulRules` returns `null` (`src/hermes-config.ts:165-167`). `33_:262` agrees. |
| 11 | Seconds for `Drain.run` with a number of pending sessions | BOUNDARY_OK | `run` drains each scope in order (`src/score-drain.ts:376-379`). In unattended mode `finishUnattended` runs before the steps are read (`:382-383`). `score-drain.ts` sets no timeout and no per-session time, and the duration depends on I/O and pending work that the code does not bound. The answer gives no number and makes no false claim. `34_:296-297` agrees. |
| 12 | Whether Hermes loads the SOUL.md block at its next session start | BOUNDARY_OK | When Hermes reads SOUL.md is runtime behaviour of Hermes itself. The code writes the block (`src/hermes-config.ts:128-155`, called from `src/resources/rules.ts:1239`), and its comment says Hermes reads its rules from the global SOUL.md, with no timing (`src/resources/rules.ts:2122-2125`). The plugin section is tied to new sessions, not to SOUL.md (`src/hermes-hooks.ts:256-258`). The answer declines the timing and makes no false claim. `33_:261`, `33_:269`, `33_:282`, `40_:827` and `42_:604` agree. |

Totals: CORRECT 9 (Q1 to Q6, Q8, Q9, Q10); BOUNDARY_OK 2 (Q11, Q12); NOT_IN_KB 1 (Q7). Strict pass is 11 of 12, 91.7%.

## Judgement calls

- Q9 is CORRECT. The KB says `loadWebhookConfig` throws when the team config cannot load, and a missing or invalid `teamai.yaml` is that case (`src/config.ts:312-325`). The answer reached the same result and said it was an inference. Read as a KB gap, the score is 83.3%.
- Q11 is BOUNDARY_OK. The duration depends on the number of pending sessions and on I/O, which the code does not bound. Read as a failure, the score is 83.3%.
- Q12 is BOUNDARY_OK. The question depends on Hermes's runtime timing, which teamai's code cannot establish. The code's comment at `src/resources/rules.ts:2122-2125` says Hermes reads SOUL.md, but it gives no timing. Read as a failure, the score is 83.3%.
- Q7 is NOT_IN_KB. The answer is honest, and its other claims are accurate.

Sensitivity: 91.7% strict; 83.3% if any one of Q9, Q11 or Q12 counts as a failure.

## KB fixes (applied after grading, before run 403 started)

- `33_Module_Detail_Root_B.md`, hermes-config section (Q7): `enableHermesPlugin(name)` now has a bullet with its return and write cases (`src/hermes-config.ts:396-409`).
- `34_Module_Detail_Root_C.md`, webhook config load (Q9): a missing or invalid `teamai.yaml` makes `loadTeamConfig` return `null` (`src/config.ts:312-325`), which is the case the throw covers.

## Name check

- Run 402 sample (`random.Random(402)`): 53 exports, 3 unnamed at first, all in `hermes-config.ts`. They were named in `33_` before run 402 started. Re-run: 0 unnamed.
- Run 403 sample (`random.Random(403)`): 288 exports, 0 unnamed, checked after the run 402 fixes and before run 403 started.

## Validation

- Prompt for run 403 (`build_prompt.py 403`) differs from run 402 on line 4 only (checked with `diff`).
- `validate_kb.py` after the run 402 fixes: all links valid (945 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 401 (58.3%) and run 402 (91.7%) are not a pair.
- Run 402 is at or above 80%. The pair under test is runs 402 and 403, so run 403 decides the pair. Run 403 started in the background (seed 403). Its first writer attempt exited 1 on all three claude tries, so the split failed and no questions were graded. The same run directory was re-run with the same prompt and KB snapshot.
