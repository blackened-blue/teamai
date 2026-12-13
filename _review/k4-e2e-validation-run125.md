# K4 end-to-end validation, run 125

Answers come from the knowledge base only. Routing started at `README.md`. Documents read: `04_Tool_Adapters_Design.md`, `10_Hooks_Design.md`, `14_Uncovered_Modules_Design.md`, `15_Additional_Modules_Design.md`, `22_Module_Index_Root_B.md`, `23_Module_Index_Root_C.md`, `33_Module_Detail_Root_B.md`, `34_Module_Detail_Root_C.md`, `45_Deep_Branches_Config_Stores_Ledger.md`, `58_Deep_Branches_Round14.md`. No source repository was read. Code verification is left as "not checked" and Result as "pending", as the run requires.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34 `votes.ts` section; 15 section 1 (`readIndexVoteFiles`, `incrementRecalled`) | Not covered: the KB names no function that clears staged vote deltas after a confirmed push, and no failure mode for clearing before the push; it only says `readIndexVoteFiles` adds the member's own undelivered deltas (`votes.ts:673-720`). | not checked | pending |
| 2 | 1 (component responsibility) | 34 `votes.ts` section (`migrateV1ToV2` at `votes.ts:125`); 15 section 1 | Partial: `migrateV1ToV2` is the v1-to-v2 converter, and `readIndexVoteFiles` keeps v1 entries in v1 form without migrating them; the KB does not name the function that writes the migration to disk or a read-only alternative for dry-run callers. | not checked | pending |
| 3 | 1 (component responsibility) | 34 `read-gates.ts` section; 23 index row for `read-gates.ts`; 14 section 5 | Partial: the read-gate module only reads and never writes tool files (verdict function `readGateVerdict`, `read-gates.ts:75`); the KB does not describe Claude project MCP approval state, so whether a team-server approval is ever written is answered only as "read-only". | not checked | pending |
| 4 | 2 (call relationships) | 34 `votes.ts` section | Declined: the KB records the lock file `${votePath}.lock` (`votes.ts:50`) and that a busy lock skips the mutation (`votes.ts:61`), but does not name the module that supplies acquire and release, nor whether it is imported statically or per call. | not checked | pending |
| 5 | 2 (call relationships) | 15 section 1 (`autoUpvote`); 10 handler table (votes sync and votes push rows); 34 `votes.ts` section | Declined: the KB never names `stageVotesMerge` or `confirmVotesSynced`, so the two callers and how each sequences confirmation after the push cannot be stated; the hook table lists the votes handlers but their bodies were not traced. | not checked | pending |
| 6 | 3 (allowed or refused) | 04 Overview point 4 and Configuration table; 34 `tool-instances.ts` section; 23 index row for `tool-instances.ts` | Partial: the KB says a team file `tools/<name>.yaml` with `extends:` is loaded as an instance of the shipped tool it names, and `acme-pi` matches the instance name rule; `pi` is one of the 25 shipped ids, but the KB gives no allow-list of which tools an instance may extend. | not checked | pending |
| 7 | 3 (allowed or refused) | 34 `read-gates.ts` section; 14 section 5 | Declined: the KB lists the Claude settings files in read order (`read-gates.ts:359`) and the three verdicts (`met`, `unanswered`, `blocked`), but has no entry for a `claude-hooks-enabled` gate or for `disableAllHooks` precedence, so the verdict cannot be stated. | not checked | pending |
| 8 | 4 (where data is stored) | 15 section 1; 34 `votes.ts` and `viz.ts` sections; 33 `hook-handlers.ts` section (vote ledger path) | Partial, with a conflict: the member's undelivered deltas sit in the member's own votes file `<votesDir>/<username>.yaml` (`hook-handlers.ts:798-800`); the team copy is read from the reports ref on origin (`votes/*.yaml`, `votes.ts:648-720`), while `viz.ts` reads the team's `votes` folder. The KB does not place a copy in the team repository checkout. | not checked | pending |
| 9 | 4 (where data is stored) | 34 `votes.ts` section | Partial: the KB gives only the TTL, one day (`LEDGER_TTL_MS`, `votes.ts:75`), enforced by `pruneLedger` and `pruneUpvoteLedger` under the lock (`votes.ts:91-116`); where the ledger is kept and which timestamp starts the window are not recorded. | not checked | pending |
| 10 | 5 (error or failure) | 15 section 1 (auto-upvote, `recall.ts:840-867`); 34 `votes.ts` section | Partial: the KB says `autoUpvote` logs an exception and does not rethrow (`recall.ts:864-866`) and that a busy lock returns false; it does not say what a corrupt YAML file contains after the call, nor what `incrementRecalled` returns for corrupt input. | not checked | pending |
| 11 | 5 (error or failure) | 33 `pid-monitor.ts` section; 10 Monitoring section | Partial: the KB gives the `ps` timeout as 2000 ms (`pid-monitor.ts:86-90`) and says `resolveMonitorPid` walks up from the hook's parent to the first non-shell process (`pid-monitor.ts:226-227`); it does not record what the function returns when every lookup fails, nor whether a later lookup runs `ps` again. | not checked | pending |
| 12 | 6 (knowledge boundary) | README, Cognitive boundary, "Explicitly not covered" table | Declined: performance, load and latency figures are explicitly outside the KB; benchmarks are described, not measured. No timing for `ps` exists in the KB. | not checked | pending |

## KB gaps

1. Vote-delta lifecycle around the push: no function names for staging, confirming or clearing deltas (`stageVotesMerge`, `confirmVotesSynced`). The bodies of the votes sync and votes push hook handlers in `hook-handlers.ts` were not traced.
2. Votes migration write path: only `migrateV1ToV2` (`votes.ts:125`) is named; the writer and a read-only alternative are missing.
3. Votes lock helper: the module that supplies acquire and release, and its import style, are not recorded (`votes.ts:50` gives only the lock path).
4. Claude project MCP approvals: the KB lists Claude settings files for read gates but does not describe MCP approval state.
5. `claude-hooks-enabled` gate and `disableAllHooks` precedence: absent.
6. Upvote dedup ledger: storage location and the timestamp that starts its window are missing; only the one-day TTL is recorded.
7. Team copy of a member's votes file: the KB gives two locations (reports ref on origin, and the team's `votes` folder read by `viz.ts`) and does not reconcile them. Needs clarification before use.
8. Corrupt votes file: behaviour of `incrementRecalled` and the file contents after `autoUpvote` are not recorded.
9. `resolveMonitorPid` on failure: the return value and whether results are cached are not recorded.
10. Extendable tools for `tools/<name>.yaml` instances: no allow-list is recorded.
11. Timing figures (Q12): out of scope by design; the KB cannot answer them.

## Code verification (run 125, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. `confirmVotesSynced` runs once a push is delivered (`src/hook-handlers.ts:933`, `src/team-push.ts:1235`), which the KB does not record. |
| 2 | PARTIAL | `migrateV1ToV2` is named. The writer function was declined. |
| 3 | PARTIAL | "Read only" was stated for the read-gate module. Not verified against the Claude approval code. |
| 4 | NOT_IN_KB | Declined. The lock module's import style was not recorded. |
| 5 | NOT_IN_KB | Declined. The two callers are `src/hook-handlers.ts:914` and `src/team-push.ts:1244`, and the KB did not name them. |
| 6 | PARTIAL | The `extends` loading is right in principle. The allow-list of extendable tools was declined. |
| 7 | NOT_IN_KB | Declined. `disableAllHooks` is read in `src/claude-hook-host.ts:37`, which the KB did not name. |
| 8 | PARTIAL | The member votes file path is named, and the team copy location is flagged as conflicting. |
| 9 | PARTIAL | The one-day TTL is right (`src/votes.ts:75`). The ledger location and window start were declined. |
| 10 | PARTIAL | The no-rethrow rule for `autoUpvote` is given. The corrupt-file result was declined. |
| 11 | PARTIAL | The 2000 ms `ps` timeout is right (`src/pid-monitor.ts:86-90`). The failure return and caching were declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 7/12 (Q2, Q3, Q6, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q1, Q4, Q5, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
