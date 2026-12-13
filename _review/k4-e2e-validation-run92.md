# K4 E2E validation, run 92

Source: knowledge base only (README routing, then documents 17 and 18 and the README boundary section). No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18, section 6 "teamai remove" (Registration, Writes, Not verified) | Removal flow is in src/remove.ts (entry 16-82, core 93-399), registered at src/index.ts:417-421; per-type removal is removeItem in src/resources/skills.ts (1566-1576), rules.ts:666, agents.ts:1118 and mcp.ts:414; the code that dispatches to them by type is not named in the KB. | not checked | pending |
| 2 | 1 (component responsibility) | 18, section 7 "teamai webhook list, test" (Config, Request, Exit codes) | The HTTP send and retries (2^n backoff, no retry on 4xx except 429) are in src/webhook.ts (send 51-53, retries 80-121); the function that builds the endpoint list from config is not named in the KB; the config schema is at src/types.ts:4332-4340, which is the schema, not that function. | not checked | pending |
| 3 | 1 (component responsibility) | 17, section 6 "list and list --json" (Registration, Output, Exit codes) | list is implemented in src/status.ts (registered at src/index.ts:299-310); the type check is the "Unknown resource type" branch at src/status.ts:368-369 against RESOURCE_TYPES (src/types.ts:2023-2040); the checking function's name is not recorded. | not checked | pending |
| 4 | 2 (call relationships) | 18, section 6 "teamai remove" (Writes, Exit codes) | Self mode without dry run uses a knowledge worktree at &lt;repo.localPath&gt;/knowledge-wt (src/remove.ts:59-60, src/utils/reports-branch.ts:307-308); a dry run of any mode uses a preview checkout in the OS temp directory, teamai-preview-* (src/remove.ts:57-58, reports-branch.ts:494); the KB does not name the helper functions. | not checked | pending |
| 5 | 2 (call relationships) | 18, section 8 "teamai stats" (Input, Reported totals file, Output) | Local events are read from &lt;data home&gt;/usage.jsonl, or ~/.teamai/user-usage.jsonl for user scope (src/usage-tracker.ts:34-41); reported totals are read from stats/&lt;username&gt;.yaml (src/stats.ts:73-84); the reading and combining function names are not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | 18, section 7 "teamai bind-project" (Dry run, Exit codes) | Refused: bind-project is on the no-preview list (src/dry-run-guard.ts:119), so --dry-run prints "teamai bind-project has no --dry-run preview, nothing was run" and exits 1 (refusal raised at src/dry-run-guard.ts:192-193, checked at src/index.ts:156-158). | not checked | pending |
| 7 | 3 (allowed or refused) | 18, section 6 "teamai remove" (Exit codes, Options) | Does not reach the team repo refresh: the --role check is in the entry function (src/remove.ts:38-39), before the refresh at src/remove.ts:108-110, so the KB implies no team repo access (inferred from line order, not stated); exit 1; the printed text is not recorded in the KB, so it is not given. | not checked | pending |
| 8 | 4 (where data is stored) | 18, section 8 "teamai track" (Writes) and section 7 "teamai stats" (Input); 17, section 1.6 (Scope) | The usage log is usage.jsonl under the data home (getDataHome, src/types.ts:3876-3882), at src/usage-tracker.ts:34-41 and appended at :217; user scope uses ~/.teamai/user-usage.jsonl; the function that chooses between them is not named in the KB. | not checked | pending |
| 9 | 4 (where data is stored) | 18, section 8 "teamai stats" (Reported totals file, Writes) | In git mode the totals are stats/&lt;username&gt;.yaml in the reports branch worktree when usesBranchWorktree holds (src/stats.ts:64-68), else in the team repo checkout; a stats/ folder on the default-branch clone is ignored (stats.ts:61-63); the decider is usesBranchWorktree (src/utils/reports-branch.ts:116); the KB does not name the branch for stats explicitly (17, section 2.5 names teamai-reports for member files). | not checked | pending |
| 10 | 5 (error or failure case) | 18, section 7 "teamai bind-project" (Exit codes, Behaviour); 17, section 1.1 (exit codes) | Prints "Local agent not initialized. Run teamai init --http first."; thrown in src/local-agent.ts:7695-7697; reported on stderr by reportCommandError (src/index.ts:91-97); exit 1. | not checked | pending |
| 11 | 5 (error or failure case) | 18, section 8 "teamai webhook list, test" (Output, Exit codes) | Prints "No webhook endpoints configured." as a warning and exits 0; the same branch covers "no match", with the exact URL match at src/webhook.ts:173-175 and the branch at src/webhook.ts:183-186; the KB records the branch but does not name the function that decides it. | not checked | pending |
| 12 | 6 (knowledge boundary) | README, "Explicitly not covered" and "Performance, load and latency figures" | Declined: the KB has no timing or load data for any command, and it states the CLI was not run; the time on a 2020 laptop with one million log lines can only be measured on that machine. | not checked | pending |

## KB gaps

- **Function names missing** (the KB gives files and lines but no name): the webhook endpoint builder (No. 2), the list type check (No. 3), the self-mode and dry-run removal helpers (No. 4), the stats read and combine functions (No. 5), the usage-log path chooser (No. 8), and the webhook no-match decision (No. 11).
- **Per-type dispatch in remove** is not described. Doc 18 section "Not verified" says removeItem in rules, agents and mcp was located but not read (No. 1).
- **Routing gap**: the README row "Exact CLI behaviour" lists update, recall, skill, promote, contribute, score, models, env, mcp and uninstall. It does not list remove, stats, webhook, bind-project or list, which are covered only in documents 17 and 18. Those were found by content, not by routing.
- **Exact text for the --role refusal** on a non-MCP type (No. 7) is not recorded; only the condition and exit code are.
- **Workspace data-home path** for usage.jsonl is given only as "data home" (getDataHome); the KB does not state the resolved directory for a workspace install (No. 8).
- **Speed and load** (No. 12) are outside the KB by design.
- All answers come from static reading of the KB at baseline 56fabd9e. No command was run, so every claim is unverified against code (code verification column left as "not checked").

## Code verification (run 92, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `remove` entry at `src/remove.ts` and its registration at `src/index.ts:417` are right; the dispatch helper was not named. |
| 2 | PARTIAL | `src/webhook.ts` send and retry are right; the endpoint-list function was not named. |
| 3 | PARTIAL | The unknown-type check is `src/status.ts:367-369` against `RESOURCE_TYPES`; the checking function was not named. |
| 4 | PARTIAL | The helper names (`withKnowledgeWorktree`, `withDefaultBranchPreview`) were not given. |
| 5 | PARTIAL | `src/usage-tracker.ts:34-41` and `src/stats.ts:73-84` are right; the function names were not given. |
| 6 | CORRECT | `bind-project` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:119`); the refusal text and exit 1 are right. |
| 7 | PARTIAL | The `--role` check at `src/remove.ts:37-41` runs before any repo access, exit 1. The printed text (`--role and --project apply to \`teamai remove mcp\` only.`) was not given. |
| 8 | PARTIAL | The usage path at `src/usage-tracker.ts:34-41` is right; the chooser `getUsagePath` was not named. |
| 9 | PARTIAL | The reports-branch decider was named loosely; the function was not identified. |
| 10 | CORRECT | `throw new Error('Local agent not initialized. Run \`teamai init --http\` first.')` at `src/local-agent.ts:7695-7697`, reported by `reportCommandError` with exit 1. |
| 11 | PARTIAL | The `No webhook endpoints configured.` warning and return without exit code are at `src/webhook.ts:183-186`. That branch fires when the endpoint list is empty; whether a non-matching URL reaches it depends on the filter, which the answer did not trace. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q6, Q10), PARTIAL 9/12 (Q1, Q2, Q3, Q4, Q5, Q7, Q8, Q9, Q11), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0% (target at least 80%: NOT met).
KB fix made after this run: none. The gaps are function names and printed texts.
