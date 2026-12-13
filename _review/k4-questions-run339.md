# teamai validation questions, run 339

Method: the candidate files were chosen with `random.Random(339).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt, which was checked with the same Python call. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Runner note: the same runner as runs 335 to 338. The writer prompt is the run 332 template with its file list replaced. The steps were the same: a fresh writer, a split into questions and key, a copy of the knowledge base without `_review/` taken at the start of the run, and a fresh answering `claude -p` process limited to Read, Grep and Glob.

Chosen files: `src/contribute-check.ts`, `src/workflow-offers.ts`, `src/webhook.ts`, `src/score-commands.ts`, `src/codex-team-hooks.ts`, `src/mcp-resolved-files.ts`, `src/bootstrap.ts`, `src/opencode-version.ts`. All eight produced questions.

## Questions

1. Which module exports `WorkflowOffers`, and what does it do?
2. Which module exports `runCodexDispatcher`, and what does it do?
3. Which module exports `settleResolvedMcpFiles`, and what does it do?
4. Which module exports `bootstrapSelfMode`, and what does it do?
5. Which module calls `opencodeMajorVersion`, other than its own file?
6. Which module calls `untrackResolvedMcpFiles`, other than its own file?
7. Which `sessionStartIso` inputs does `hasGitCommitInSession` refuse without running git, and what does it return for an allowed input when git reports a commit?
8. Where is `majorVersions` defined, and what does it hold?
9. What does `readContributeState` return for a session whose state file is missing and which has no swept record?
10. What does `sendToEndpoint` return, and does it retry, when an endpoint answers with HTTP 404?
11. How many milliseconds pass between a call to `sendWebhook` and the HTTP response from a Feishu endpoint?
12. How many milliseconds does `computeSmartScore` take when given 2 million events?

## Answer key (writer's key; not given to the answering agent)

Q1: `workflow-offers.ts` exports `WorkflowOffers`, an object of three functions. `proposals` picks a proposer by workflow name and returns an empty object when none exists, `contractInputs` keeps the declared inputs whose type matches a proposer's contract, and `offerable` returns the start config a hook may offer or undefined in restricted sessions. | Sources: workflow-offers.ts:1-6, workflow-offers.ts:32-44, workflow-offers.ts:56-60, workflow-offers.ts:69-86, workflow-offers.ts:88

Q2: `codex-team-hooks.ts` exports `runCodexDispatcher`, which runs the team hooks of the project the payload's `cwd` belongs to for one Codex event. It runs the matching hooks in parallel, returns 2 if any hook exits 2, and otherwise merges the hooks' stdout and returns 0. | Sources: codex-team-hooks.ts:292-300, codex-team-hooks.ts:303-321, codex-team-hooks.ts:323, codex-team-hooks.ts:330-336

Q3: `mcp-resolved-files.ts` exports `settleResolvedMcpFiles`, which updates the sidecar record under lock to match the observed project MCP config files. It forgets a file that is missing or holds no server unless git tracks it, adds a tool for a file that holds a resolved value, and drops noted servers that have left their file. A file that does not parse is left as it is. | Sources: mcp-resolved-files.ts:187-199, mcp-resolved-files.ts:200-204, mcp-resolved-files.ts:122, mcp-resolved-files.ts:229-235, mcp-resolved-files.ts:265

Q4: `bootstrap.ts` exports `bootstrapSelfMode`, which for a self-mode repo with no local config writes the local config, seeds tool dirs, injects hooks and registers the member, all under a lock. It returns `'already'` when a config exists, `'skip'` when the repo is not in self mode, the lock is held, or planning fails, and `'bootstrapped'` on success. | Sources: bootstrap.ts:34, bootstrap.ts:253-256, bootstrap.ts:261-263, bootstrap.ts:266-273, bootstrap.ts:276-281, bootstrap.ts:290, bootstrap.ts:303-333, bootstrap.ts:337-362, bootstrap.ts:366

Q5: Two non-test call sites in `src/` call `opencodeMajorVersion`: `doctor-delivery.ts` at line 905, in a `< 2` check, and `opencode-hooks.ts` at line 524, in a `>= 2` check. | Sources: doctor-delivery.ts:905, opencode-hooks.ts:524, opencode-version.ts:16

Q6: Grep under `src/` finds one non-test caller of `untrackResolvedMcpFiles`, which is `mcp-reconcile.ts` at line 3887. That call passes the targets and turns a thrown error into its message. | Sources: mcp-reconcile.ts:3887, mcp-resolved-files.ts:147-164

Q7: For any `sessionStartIso` that fails the ISO-timestamp regex, the function returns false before running git. For a matching timestamp it runs `git log --after=<iso>` in `cwd` with a 3-second timeout and returns true when the trimmed output is non-empty. It also returns false when git fails. | Sources: contribute-check.ts:405-408, contribute-check.ts:411-417, contribute-check.ts:418-420

Q8: `majorVersions` is a module-level `Map` in `opencode-version.ts` (line 8), keyed by binary name or path, with values typed `Promise<number>`. It caches each binary's version probe so that `--version` is asked once per run. | Sources: opencode-version.ts:8, opencode-version.ts:10-12, opencode-version.ts:16-24

Q9: The function returns the default state `{ contributed: false }`. When `readJson` yields no value, it reads the swept record and returns the default merged with it if that record parses, or the default alone if it does not. Any thrown error also yields the default state. | Sources: contribute-check.ts:146-155, contribute-check.ts:136-140, contribute-check.ts:228-231, contribute-check.ts:174-176

Q10: The function returns `false` and logs a warning that the endpoint returned the status and that it is not retrying. A 429 or 5xx status does not take this path, so it falls through to the retry loop, which retries up to `retries` times with exponential delay. | Sources: webhook.ts:51-54, webhook.ts:93-103, webhook.ts:105, webhook.ts:114-119

Q11: The code does not settle this. `sendWebhook` (webhook.ts:11) posts the payload with a per-endpoint `timeout` (webhook.ts:83) and retries with backoff (webhook.ts:115), but it records no latency, and the real round-trip time depends on the network and the Feishu service, which these files do not show. | Sources: webhook.ts:11-44, webhook.ts:83, webhook.ts:86-91, webhook.ts:115

Q12: The code does not settle this. `computeSmartScore` makes a single linear loop over the events (contribute-check.ts:365-374) followed by constant-time arithmetic, but none of these files measure or state its duration, which depends on the JavaScript runtime and the hardware. | Sources: contribute-check.ts:358-374, contribute-check.ts:391-394

Key notes: no writer-key errors were found on re-reading. The Q5 key names the two direct call sites (grep confirms `doctor-delivery.ts:905` and `opencode-hooks.ts:524`). The Q3 key's "unless git tracks it" matches `ResolvedMcpFile.tracked`, which the code documents as git's flag.
