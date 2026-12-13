# K4 end-to-end validation, run 75

Source: knowledge base only. Questions: `_review/k4-questions-run75.md` (12 questions).
Method: README routing rules (Rules 1, 3 and 4), then the documents the routing points to:
`15_Additional_Modules_Design.md`, `17_CLI_Behaviour_Sync_and_Setup.md`, `18_CLI_Behaviour_Machine_and_Hooks.md`,
`19_CLI_Behaviour_Workflows_and_Scoring.md`, `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (lines 1-453),
`10_Hooks_Design.md`, `09_Sessions_and_Scoring_Design.md`, `12_Dashboard_Design.md`,
`teamai-cli-Deployment-Architecture.md`. The teamai-cli repository was not read. Each claim is at priority P3 at most.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 15_Additional_Modules_Design.md §1 (Recall); 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.2 | formatResults() (src/recall.ts:741-833) builds each result block (header, per-result lines, Snippet) and the footer; the top-level command calls recall() (src/recall.ts:1094) first, and recall() calls formatResults at src/recall.ts:1551-1552 after the cut to five (:1504). The KB does not quote the action-to-recall() call itself. | not checked | pending |
| 2 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md §7 (mcp remove); 15_Additional_Modules_Design.md §3 (MCP config writer) | mcp remove removes every teamai-managed server from every tool config (src/mcp-cmd.ts:194) and releases clean git exclude blocks (:199). The record of what teamai wrote is managed-mcp.json: ~/.teamai/managed-mcp.json for user scope, or <data home>/managed-mcp.json and <data home>/workspaces/<id>/managed-mcp.json (src/types.ts:1849-1865). The KB does not name the function behind the remove-all option; it mentions only a "removing everything" branch at src/mcp-reconcile.ts:3414-3416. Partial. | not checked | pending |
| 3 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §2 (init, self mode); teamai-cli-Deployment-Architecture.md §7 (team repo checkout) | Declined for the specific question: no section records which directory init stores as the business repo root for a run from a subfolder, or which function chooses it. Nearby facts only: teamai init . (self mode) needs a git repo (initSelfMode, src/init.ts:1565; refusal at :1606-1607), and a workspace install inside a git repo uses a git-anchored clone path. | not checked | pending |
| 4 | 2 (call relationships) | 10_Hooks_Design.md (handler table, stop row); 18_CLI_Behaviour_Machine_and_Hooks.md §8 (contribute-check); 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.1 (contribute) | The stop event's handler registry includes a contribute check (src/hook-handlers.ts:1393-1400). The hidden contribute-check command runs contributeCheck (src/contribute-check.ts:850) only with --stdin; its per-session state is <teamai home>/sessions/<id>.json (src/contribute-check.ts:114-116). The KB does not name the gate function that runs before the check, does not confirm that the Stop handler calls contributeCheck directly, and does not name the function that computes the hint. Partial. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md §6 (list, list --json) | list --json prints one JSON object with a key per resource type, and env is left out on purpose (src/status.ts:378-395; env excluded at :386-387). Registration is src/index.ts:299-310. The KB gives only line numbers in src/status.ts and names no function that the action calls or that prints each section. Partial. | not checked | pending |
| 6 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md §7 (uninstall: dry run, refusedForLiveRuns) | uninstall --dry-run still prints the plan and writes nothing (src/uninstall.ts:3849, :4476-4478). A live run is refused while a driver runs (refusedForLiveRuns, src/uninstall.ts:3996); a dry run only warns. A plain uninstall without --agent in the same state is refused with "Cannot uninstall while teamai drives run <run>" and exits 1 (src/uninstall.ts:4001-4002). The run-lock check also applies to the home-only path (:4038). The KB does not state the exit code of the dry run. | not checked | pending |
| 7 | 3 (allowed or refused) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §2 (dashboard); 12_Dashboard_Design.md Flow D; teamai-cli-Deployment-Architecture.md §6 | The KB records no browser launch: the start flow is listen on 127.0.0.1 (src/dashboard.ts:1036), then three printed lines: "Dashboard running at http://localhost:<port>", "Watching for AI coding session events...", "Press Ctrl+C to stop." (src/dashboard.ts:1037-1039), all inside startDashboard (src/dashboard.ts:52). The KB names no separate print function. The absence of a browser step is a KB negative, not verified. | not checked | pending |
| 8 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md §6 (env set) and Secrets section; 15_Additional_Modules_Design.md §2 (env secret store) | A global value is kept in <teamai home>/secrets/machine.json, mode 0600 (src/secret-store.ts:145-147, :196-197). It is never in the team repo: the team repo holds only declarations (env/secrets.yaml). The KB cites the path lines but does not name the function that decides the path; the writers it names are updateSecretStore (src/secret-store.ts:211) and writeSecretStore (:196). | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md §7 (stats: owner file); 19_CLI_Behaviour_Workflows_and_Scoring.md §6 (session) | Partial and open: the KB says a session owner file is seeded when missing by readSessionOwnerState (src/session-owners.ts:388-395), and stats reads it (src/stats.ts:271). It records no path for that file, no function that appends to it, and no publish status to teamai-reports. The stats file stats/<username>.yaml on the reports branch is a different file (src/stats.ts:73). | not checked | pending |
| 10 | 5 (error or failure case) | 17_CLI_Behaviour_Sync_and_Setup.md §7.3 (skill exclude remove); 15_Additional_Modules_Design.md §4 (skill exclusion) | Prints "None of those were excluded." and exits 0 (src/exclude.ts:86); a dry-run variant also exists. The KB records a file write only for the success path (excludedSkills saved, lastPullRev reset; src/exclude.ts:29, :97-99). It does not state whether the no-op branch writes anything, so "no file written" is not confirmed from the KB. Partial. | not checked | pending |
| 11 | 5 (error or failure case) | 17_CLI_Behaviour_Sync_and_Setup.md §11.3 (tags add and remove) | KB gap: the KB records only the help text, which says the type must be skills or rules (src/index.ts:625-647). It names no check, message or exit status for any other type. The refusals it does record (no tags given, unreadable tags.yaml) are not about the type. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" (internals of AI coding tools); teamai-cli-Deployment-Architecture.md §5 (hook files) | Declined: Claude Code's internal hook-merge behaviour is outside this KB, and the question asks for Claude Code's own documentation, not teamai's code. The KB records only that teamai writes hook entries into ~/.claude/settings.json (Deployment §5), and that says nothing about how Claude Code merges user and project hook lists. | not checked | pending |

## KB gaps

- **Q3:** no section says which directory init records as the business repo root for a run from a subfolder, or which function makes that choice.
- **Q4:** the gate function that runs before the contribute check, the function that computes the hint, and whether the Stop handler calls contributeCheck directly are not named.
- **Q5:** function names for the list --json action and for the printer of each resource section are not recorded; only line numbers are.
- **Q2:** the function and option behind "remove everything" in the MCP writer are not named.
- **Q6:** the exit code of uninstall --dry-run when a live run is detected is not stated.
- **Q7:** the KB has no record of whether the dashboard opens a browser; only the printed lines are recorded.
- **Q8:** the function that encloses the machine-path code at src/secret-store.ts:145-147 is not named.
- **Q9:** the session owner file's path, the function that appends to it, and whether it is published to teamai-reports are not recorded. Document 09 (Sessions and Scoring) does not cover scope ownership.
- **Q10:** whether the no-op branch of skill exclude remove writes anything is not stated.
- **Q11:** there is no record of how tags add or remove treats an invalid type (no check, message or exit code).
- **Q12:** outside this KB by design (README, "Explicitly not covered"); needs Claude Code's own documentation.
- **Not read:** document 20, lines 454-574 (codebase, review and CI). No question was routed there.
- **Open claims:** documents 15, 17 and 18 carry "Not verified" sections. None of their items was used as an answer; where an answer depended on a traced claim, the summary says so.

## Code verification (run 75, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `formatResults` (`src/recall.ts:741`) builds the result blocks; `recall` (`:1094`) is the function the command calls. |
| 2 | PARTIAL | `mcpRemove` (`src/mcp-cmd.ts:190`) calls `reconcileMcpForConfig` with `removeAll: true` (`:193-196`); the answer did not name either. The managed record is correct as far as read. |
| 3 | NOT_IN_KB | Declined; the business-repo root choice is not in the KB. |
| 4 | PARTIAL | The Stop registry holds `contributeCheckHandler` (`src/hook-handlers.ts:1396`); `contributeCheck` is at `src/contribute-check.ts:850`. The gate function and the hint function were not named. |
| 5 | PARTIAL | `env` is left out (`src/status.ts:386-387`). The action and the section printer were not named. |
| 6 | CORRECT | `uninstall --dry-run` returns before refusing (`src/uninstall.ts:4000`), so it previews; without `--agent` a live driven run is refused with `Cannot uninstall while teamai drives run ...` (`:3995-3997`) and exit 1 (`:4001`). |
| 7 | CORRECT | Three printed lines in `startDashboard` (`src/dashboard.ts:1036-1039`); no browser-launch call in `src/dashboard.ts`. |
| 8 | PARTIAL | The path lines are right; the enclosing function was not named. |
| 9 | NOT_IN_KB | The file is `~/.teamai/dashboard/session-owners.jsonl` (`src/session-owners.ts:77`, `:56`); the answer gave no path and no appending function. |
| 10 | PARTIAL | `None of those were excluded.` (`src/exclude.ts:86`) and no exit code change are right. The return at `:88` happens before the save, so no file is written; the answer could not confirm that. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q1, Q6, Q7), PARTIAL 5/12 (Q2, Q4, Q5, Q8, Q10), INCORRECT 0/12, NOT_IN_KB 3/12 (Q3, Q9, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3% (target at least 80%: NOT met).

KB fixes made after this run: doc 18 (`mcpRemove` and `reconcileMcpForConfig` with `removeAll`; session owner file path `~/.teamai/dashboard/session-owners.jsonl`).
