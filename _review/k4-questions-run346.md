# K4 question set, run 346

Purpose: a fresh set after the run 345 fixes (see `_review/k4-e2e-validation-run345.md`).

Method: a fresh `claude -p` process wrote the questions with `--allowedTools Read Grep Glob`, from an empty working directory. It was told not to look for any knowledge base and to read only eight files under `src/`. The prompt is `k4/run346/writer-prompt.txt`, built from the run 345 prompt by replacing the file list. The eight files come from `random.Random(346).sample(files, 8)`, where `files` is the sorted basenames of the 216 top-level non-test `src/*.ts` files. The script reproduces the writer's list exactly.

Chosen files: `src/read-gates.ts`, `src/default-workflows.ts`, `src/review-branch.ts`, `src/pi-hooks.ts`, `src/codebase.ts`, `src/push.ts`, `src/webhook.ts`, `src/hook-dispatch-cli.ts`. Seven of the eight produced questions. `src/review-branch.ts` did not.

Types: questions 1-4 are type 1 (component responsibility), 5-6 type 2 (call relationship), 7 type 3 (allowed or refused), 8 type 4 (where data is stored), 9-10 type 5 (error or missing-record), and 11-12 type 6 (knowledge boundary; the key must say the code does not settle it).

## Questions

1. Which module exports `gatherRepoContext`, and what does it do?
2. Which module exports `DefaultWorkflows`, and what does it do?
3. Which module exports `sendWebhook`, and what does it do?
4. Which module exports `readGateVerdict`, and what does it do?
5. Which module calls `injectPiHooks`, other than its own file?
6. Which module calls `hookDispatchCli`, other than its own file?
7. Which branch does `explicitBranchRefusal` refuse, and what does it return for a non-default branch when `selfMode` is false?
8. Where is `STALE_PAYLOAD_AGE_MS` defined, and what does it hold?
9. What does `parseStdin` return when its raw input is not valid JSON, such as a payload cut off partway through?
10. What does `readStore` return for a file path that does not exist?
11. How long does `trySpawnDetachedViaWmi` take to return on a Windows host that runs a team hook?
12. Does Claude Code run the team's hooks on a machine whose managed policy sets `disableAllHooks`, when `claudeHooksEnabled` returns met because no settings file sets it?

## Writer key

```
Q1: `codebase.ts` exports `gatherRepoContext(repoPath)`, which builds the repo context string that a teamai-import-from-repo run gives the AI tool. It joins the last 20 commits, a depth-4 file tree capped at 5000 characters, package.json, an entry file, a types file, and excerpts of README, ARCHITECTURE and up to three docs/ files, separated by blank lines. | Sources: codebase.ts:24-25, codebase.ts:19, codebase.ts:33, codebase.ts:37-48, codebase.ts:52-70, codebase.ts:74-84, codebase.ts:87-100, codebase.ts:103-116, codebase.ts:119-159, codebase.ts:161
Q2: `default-workflows.ts` exports `DefaultWorkflows`, a frozen object that bundles the default-workflow helpers: `PREFIX`, `SHARE_LEARNINGS`, `layer`, `isShipped`, `originOf`, `sourceOfRun`, `overrideProblems`, `callerWarnings` and `isGuarded`. The object is the module's public surface. | Sources: default-workflows.ts:171, default-workflows.ts:30, default-workflows.ts:33, default-workflows.ts:88
Q3: `webhook.ts` exports `sendWebhook(event, payload, config?)`, which posts the event to every configured endpoint whose `events` list contains that event or `*`, in parallel via `Promise.allSettled`. It does nothing when webhooks are disabled or there are no endpoints. Delivery failures are logged inside `sendToEndpoint` and never thrown. | Sources: webhook.ts:11, webhook.ts:16-22, webhook.ts:35-37, webhook.ts:41-43, webhook.ts:46-50
Q4: `read-gates.ts` exports `readGateVerdict(gate, held)`, which switches on `gate.kind` and delegates to a tool-specific check. It returns `{kind:'met'}`, `{kind:'unanswered', fix}` or `{kind:'blocked', fix}`, the three verdicts the type defines. | Sources: read-gates.ts:75-117, read-gates.ts:33-36
Q5: `hooks.ts` calls `injectPiHooks` at line 4047, which is the only non-test caller. The `__tests__/` files also call it, but they are test files, not modules of the CLI. | Sources: hooks.ts:4047, pi-hooks.ts:268
Q6: `index.ts` calls `hookDispatchCli` at line 1557, passing its parsed options and `hookArgs`, and it is the only non-test caller. The `__tests__/` files also call it, but they are test files. | Sources: index.ts:1557, hook-dispatch-cli.ts:461
Q7: `explicitBranchRefusal` refuses only the team repo's default branch, with a message telling the user to choose a destination branch. For a non-default branch with `selfMode` false it returns `null`, which means the branch is allowed. | Sources: push.ts:1230-1234, push.ts:1237-1239, push.ts:1241
Q8: `STALE_PAYLOAD_AGE_MS` is defined in `hook-dispatch-cli.ts` as `10 * 60 * 1000`, which is 600000 ms or ten minutes. `sweepStalePayloads` skips any payload file younger than this and removes older ones. | Sources: hook-dispatch-cli.ts:162-163, hook-dispatch-cli.ts:354
Q9: For invalid JSON, `parseStdin` logs a debug line containing only the event and the raw length, then sets `stdin` to `salvageStdinFields(raw)`, which regex-extracts intact identity fields such as `session_id`, `tool_name` and `cwd`. It then fills `hook_event_name` from the event map when it is missing and resolves `cwd`. A field cut off before its closing quote is lost. | Sources: hook-dispatch-cli.ts:370-421, hook-dispatch-cli.ts:384-396, hook-dispatch-cli.ts:107-117, hook-dispatch-cli.ts:121-127, hook-dispatch-cli.ts:130-157, hook-dispatch-cli.ts:402-418
Q10: `readStore` returns `{ kind: 'missing' }` when the file does not exist, which is distinct from `unreadable`. The doc comment says only an absent store means the tool has not asked yet. | Sources: read-gates.ts:268-277, read-gates.ts:259, read-gates.ts:262-267
Q11: The code does not settle this. The comment says the WMI escape "costs ~0.3s", but that is an estimate written in a comment, and `runPowerShell` has no timeout and no timer, so the real figure depends on PowerShell start-up and WMI on that machine, which the source does not show. | Sources: hook-dispatch-cli.ts:172-174, hook-dispatch-cli.ts:253-265, hook-dispatch-cli.ts:276-294
Q12: The code does not settle this. `claudeHooksEnabled` returns MET when no settings file sets `disableAllHooks`, and its doc says managed policy, which can also turn hooks off, is not read. Whether Claude Code actually runs hooks under managed policy is a runtime fact about Claude Code and the machine's policy file, which this source does not show. | Sources: read-gates.ts:352-357, read-gates.ts:359-372
```

## Key notes

- Q11 and Q12 are type 6. Their keys say the code does not settle them.
- Q12's key is wrong in part. The doc comment at `src/read-gates.ts:352-357` says managed policy "can also turn hooks off" and is not read, so the code settles part of the question: teamai's gate does not see managed policy. The "does not settle" label is wrong, as in runs 343 to 345.
- Q11's label holds. The comment at `src/hook-dispatch-cli.ts:173` gives "~0.3s" as an estimate, and `runPowerShell` (`:276-294`) has no timeout or timer.
- Q5 and Q6 are right: the only non-test callers are `hooks.ts:4047` and `index.ts:1557`.
- The facts in each key were checked against the code during grading. The line ranges were spot-checked, not all re-read.
