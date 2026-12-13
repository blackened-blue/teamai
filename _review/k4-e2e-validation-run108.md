# K4 E2E validation, run 108

Source: `_review/k4-questions-run108.md` (12 questions). Answers use only the knowledge base, following README.md routing. No source repository was read. Baseline commit in the KB: `56fabd9e`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai env, teamai env list", Masking paragraph; 17_CLI_Behaviour_Sync_and_Setup.md, Listings note | `maskEnvValue` (src/resources/env.ts:147-151) masks the value: `abc` (3 characters) prints `****`; `abcd` (4 characters) prints `ab****`. | not checked | pending |
| 2 | 1 (component responsibility) | 12_Dashboard_Design.md, Flow C (SSE push) and route table NA-02; 20_CLI_Behaviour_Knowledge_and_Dashboard.md, route `/events` | `pushSessions` (src/dashboard.ts:101) writes `data: <json>` frames to each client, scoped to its workspace (:111-113), after a 200 ms debounce in `schedulePush` (:124-132). On connect the handler sends the initial session list (:925). The KB records no periodic keepalive on an idle stream, so it cannot confirm or deny one. | not checked | pending |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, update.ts section, "Stale detection" and "Doctor cleanup" bullets; 18_CLI_Behaviour_Machine_and_Hooks.md, doctor `--fix` writes | The owner-gone verdict comes from `isHolderGone` (src/update.ts:519-545), called by `inspectLock`; doctor's zombie list uses `isDeadPidLock` (src/update.ts:965-971) to pick files with a dead pid. Ownerless lock files are never listed or treated as stale, and an unparseable or ownerless file is treated as live with a warning (src/update.ts:490-493). | not checked | pending |
| 4 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md, section 5.1 output table, row "Team resources" (src/status.ts:121-183); 34_Module_Detail_Root_C.md, status.ts section | Declined in part. The KB records the output line and its line range (src/status.ts:121-183) but not the functions that compute the skill and rule counts, nor the argument passed for rules. | not checked | pending |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md, update.ts section, "Doctor cleanup" bullet (src/doctor.ts:1226-1228; src/update.ts:1000-1006) | The doctor action calls `removeZombieLocks`. For each candidate the KB names `acquireLock` and then `releaseLock`, in that order in its sentence (src/update.ts:1000-1006). The KB gives no finer line-level sequence. | not checked | pending |
| 6 | 3 (allowed or refused) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.6 "recall promote" (Behaviour, Verbs); 15_Additional_Modules_Design.md, section 6 "Promotion publish status" (workflow steps, lines 277-287) | No, not in the CLI for the non-dry-run path: with an id and no dry run, it starts `teamai-promote-learning` (src/index.ts:2459-2462) without a candidate check. The candidate check is in the workflow's first step `learning`, which runs `promote-candidate` (exits 65 for a non-candidate, src/index.ts:2507-2528). `PromoteLearning.publish` also throws for a non-candidate id (promotion-publish.ts:33-39). The KB's table row "not a candidate, exit 1" (src/index.ts:2477-2479) belongs to the dry-run branch by its own text. | not checked | pending |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md, section `teamai mcp list, mcp inject, mcp remove`, `mcp inject` bullets (src/mcp-reconcile.ts:151, :3947-3952) and table row `mcp inject` | No exit 1 from this case. The server is skipped, not failed: the line is `skipped <tool>/<server>` with reason "a server with this name already exists and is not managed by teamai". Only `--force` overwrites it. The skip sets no exit code; exit 1 is only for unresolved or unparsed entries. | not checked | pending |
| 8 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md, section `teamai stats`, "Reported totals file" (src/stats.ts:73, :64-68); 39_Module_Detail_Session_Flow_Pkg.md, line 388 | `stats/<username>.yaml`, relative to the reports worktree root, with `<username>` from the local config. It is under the reports worktree when `usesBranchWorktree` holds, else under the team checkout. The KB never states the rule for `usesBranchWorktree` in one sentence. It defines an HTTP team as one that is not a branch worktree, so a non-HTTP team is expected to hold it. This is partly inferred. | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md, `mcp inject` writes (line 585); 33_Module_Detail_Root_B.md, mcp-reconcile.ts section (line 597, src/mcp-reconcile.ts:119) | The user-scope record is `~/.teamai/managed-mcp.json`, holding the ownership of team MCP servers teamai wrote. The KB does not name the function that builds this path. It cites only src/types.ts:1849-1865 for the path definitions. The function part is declined. | not checked | pending |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md, `mcp list` bullets (src/mcp-cmd.ts:44-46, :62-63, :88-112) and table row `mcp list` | Exit code 1 when the entries do not resolve. Whether the "Team MCP servers" heading prints on that path is not stated; the heading is cited at :88-112, after the exit lines, but the KB does not state the order. | not checked | pending |
| 11 | 5 (error or failure) | 17_CLI_Behaviour_Sync_and_Setup.md, section 5.1 output table, row "auto-report" (src/status.ts:116); state.json fields (line 361) | It prints `  auto-report: pending since ...; run \`teamai pull --verbose\` to retry and see why`, shown while the sync state's `autoReportPendingSince` is set. The member is told to run `teamai pull --verbose`. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Cognitive boundary declaration", "Explicitly not covered" (performance, load and latency figures) | Declined. The KB has no latency or timing figures for `teamai status`, and its benchmarks are described, not measured. A time for 500 skills would need a measured run, not a KB lookup. | not checked | pending |

## KB gaps

- **Q2:** The KB records no keepalive or heartbeat frame on the `/events` stream. It is silent, so an idle-stream keepalive can be neither confirmed nor denied.
- **Q4:** Function names for the skill and rule counts in `teamai status` ("Team resources") and the argument passed for rules. The KB has only the line range src/status.ts:121-183.
- **Q6:** The KB does not say in one sentence where the non-dry-run path checks candidacy. The table row for "not a candidate" sits under the dry-run text, so the answer is inferred from the workflow step and the verb.
- **Q8:** No one-sentence definition of `usesBranchWorktree` for git-mode teams. The non-HTTP case is inferred from the HTTP definition in 39_Module_Detail_Session_Flow_Pkg.md.
- **Q9:** The builder function for the user-scope `managed-mcp.json` path is not named. The path is cited at src/types.ts:1849-1865 only.
- **Q10:** Whether `teamai mcp list` prints its "Team MCP servers" heading when entries do not resolve. The KB gives the exit code only.
- **Q12:** Performance and latency figures are outside the KB by design (README cognitive boundary). No KB source can answer this.

## Code verification (run 108, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `maskEnvValue` (`src/resources/env.ts:147-151`): under 4 characters gives `****`, otherwise the first two characters and `****`. So `abc` gives `****` and `abcd` gives `ab****`. |
| 2 | PARTIAL | `pushSessions` (`src/dashboard.ts:101`) is named. The keepalive question was declined; the source has no keepalive write on `/events`, which the answer did not state. |
| 3 | CORRECT | `isDeadPidLock` (`src/update.ts:965-971`) returns false for an ownerless lock (`names no owner: never provably stale`) and otherwise calls `isHolderGone`. |
| 4 | NOT_IN_KB | Declined. The count functions and the rule-count argument were not in the KB. |
| 5 | CORRECT | `removeZombieLocks` (`src/update.ts:1000-1006`) calls `acquireLock` and then `releaseLock` for each listed lock. |
| 6 | CORRECT | Without `--dry-run`, `src/index.ts:2459-2462` starts `teamai-promote-learning` before any candidate check. The check is the `promote-candidate` step (`:2507`). |
| 7 | CORRECT | The skip reason is `UNRECORDED_SERVER_REASON` (`src/mcp-reconcile.ts:151`). The answer's exit behaviour (no exit 1 for this case) was not re-checked in `mcp-cmd.ts`. |
| 8 | PARTIAL | The non-HTTP case uses the reports worktree (`src/stats.ts:60`). The file name `stats/<username>.yaml` was not verified. |
| 9 | PARTIAL | The path is correct for user scope (`managedMcpManifestPath` at `src/types.ts:1849-1855` joins `managed-mcp.json` onto the data home). The function name was declined. |
| 10 | PARTIAL | Exit 1 is correct (`src/mcp-cmd.ts:44-46`), and it returns before the heading at `:88`. The answer did not say the heading is not printed. |
| 11 | CORRECT | `src/status.ts:116` prints `auto-report: pending since ...; run \`teamai pull --verbose\` to retry and see why`. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 6/12 (Q1, Q3, Q5, Q6, Q7, Q11), PARTIAL 4/12 (Q2, Q8, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 1/12 (Q4), BOUNDARY_OK 1/1.
E2E accuracy = (6 + 1) / 12 = 58.3%.
