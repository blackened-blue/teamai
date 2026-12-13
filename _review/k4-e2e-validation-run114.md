# K4 E2E validation, run 114

Scope: knowledge base only (`/Users/blackened-blue/Desktop/codespaces/knowledge`). No source repository was read. Routing started at `README.md`, then followed the routing table and rules. Questions: `_review/k4-questions-run114.md`.

Columns: "Code verification" is left as "not checked" and "Result" as "pending", as the run requires.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, §3.3 recall enable, disable, status; §3.2 recall, `TEAMAI_RECALL_DISABLED` row | Status prints `Recall: enabled` or `disabled`, then env override, team config and user override lines; the KB does not say which input decides the first line (partial). | not checked | pending |
| 2 | 1 (component responsibility) | `04_Tool_Adapters_Design.md` (tool ids, line 115); `07_Resource_Sync_Design.md` (per-type loop, agents included); `10_Hooks_Design.md` searched | Not covered: the KB names `kiro` as a tool id and says agents are delivered, but has no Kiro agent file format, no instructions key, and no `tool_extras.kiro.hooks.agentSpawn` handling. Declined. | not checked | pending |
| 3 | 1 (component responsibility) | `18_CLI_Behaviour_Machine_and_Hooks.md`, §6 "`teamai source`, `teamai source list`" | Lists git sources with `<name> (synced)` or `(not yet synced)` and repo URL; the KB gives no print order and no rule for synced versus not yet synced (partial). | not checked | pending |
| 4 | 2 (call relationships) | `12_Dashboard_Design.md`, Flow C step 4 and CF-05; `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, §Writes (process_exit row) | Every 15 s `checkPids` ends sessions whose monitor PID is gone and writes a `process_exit` event (`src/dashboard.ts:156-190`, `:196`); the KB does not list the callees in order and does not name the liveness module (partial). | not checked | pending |
| 5 | 2 (call relationships) | `18_CLI_Behaviour_Machine_and_Hooks.md`, §"`teamai update`, `teamai update --check`" (Output, Writes) | On success it runs `teamai hooks inject --silent`; the KB does not describe the entry-script-resolves versus not-resolves cases; a hook refresh failure prints `Hook refresh after update skipped`, the exit code depends only on the install outcome, and the KB does not say a hook failure is recorded on `installations.json` (partial). | not checked | pending |
| 6 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md`, §6.2 Exit codes and refusals | `teamai list rules --agent claude` is refused with `--source local / --agent only apply when listing skills.` and exit 1; `list skills --agent claude` is the accepted skills path, which then checks the agent and exits 1 only if claude is unknown or not installed. | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md`, §"`teamai source add-http <endpoint>`" (Refusals, Exit codes, Writes) | Not accepted: refused with `Your main team repo is already an HTTP backend`, exit 1; the KB lists no writes for refusals, and the refusal line (`src/source.ts:781-784`) precedes the write call (`:800`), so no change is inferred but not stated. | not checked | pending |
| 8 | 4 (where data is stored) | `01_Shared_Utilities_Design.md`, lines 106-107 (debug.log) and Flow 3 home resolution (lines 178-181); `teamai-cli-Deployment-Architecture.md`, user scope row (line 89) | Debug log is `~/.teamai/debug.log`; home comes from the install-home override if set, then `HOME`, then `USERPROFILE`, then `os.homedir()`; with HOME=/home/tester the path is `/home/tester/.teamai/debug.log`. | not checked | pending |
| 9 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md`, §"`teamai source add <repo>`" (Writes) | The clone is `~/.teamai/source-repos/<sha256 of the URL>/repo`, keyed by URL, not name, so the two entries share one directory; the KB does not say whether the URL is normalised before hashing. | not checked | pending |
| 10 | 5 (error or failure) | `18_CLI_Behaviour_Machine_and_Hooks.md`, §"`teamai source add-http <endpoint>`" (Refusals, Exit codes, Writes) | A non-http(s) endpoint is refused by `assertHttpEndpoint` with exit 1; the exact message text and the no-change result are not recorded in the KB; the endpoint check (`src/source.ts:765-773`) comes before the HTTP-backend check (`:781`), so the HTTP-main-repo case likely gives the same message (unverified). | not checked | pending |
| 11 | 5 (error or failure) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, §3.2 recall, `--depth` row and exit table; `15_Additional_Modules_Design.md`, §1 Recall | The command does not stop; an invalid depth warns, uses `context`, and exits 0; the KB does not quote the warning text. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" table (performance, load and latency figures) | Declined: the knowledge base has no timing or performance data for `teamai --version`, so no median can be given. | not checked | pending |

## KB gaps

- **Q1:** which input decides the first line of `recall status` (the KB lists the output lines but not the precedence). The line 208 note on `TEAMAI_RECALL_DISABLED` gives only the recording effect.
- **Q2:** Kiro agent file rendering: extension, top-level keys, the instructions key, and the `tool_extras.kiro.hooks.agentSpawn` handling. Nothing in documents 04, 07 or 10 covers it. Routing sent this question to 04, 07 and 10, and the gap is there.
- **Q3:** the print order of `source list`, and the rule behind `(synced)` and `(not yet synced)`.
- **Q4:** the callee sequence of the PID sweep (read events, derive sessions and runs, check the process, record the exit) and the name of the liveness-check module.
- **Q5:** the two child-process cases (entry script resolves and does not resolve), and what a failed hook refresh records on the installation.
- **Q7 and Q10:** the exact text of the `assertHttpEndpoint` refusal, and an explicit statement that refusals write nothing.
- **Q8:** the environment variable name for the install-home override, which the KB says is read first but does not name.
- **Q9:** whether the URL is normalised before the sha256 hash.
- **Q11:** the exact warning text for an invalid `--depth`.
- **Q12:** declined by design (performance is outside the knowledge base).

## Code verification (run 114, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `recall status` lines were named. The precedence that decides the first line was not given. |
| 2 | NOT_IN_KB | Declined. |
| 3 | NOT_IN_KB | Declined. The print order and the synced rule were not in the KB. |
| 4 | PARTIAL | `checkPids` (`src/dashboard.ts:156`, interval at `:196`) is right. The callee order and liveness module were not given. |
| 5 | PARTIAL | The success path and the refresh failure message were named. The entry-script cases and the installation record were not answered. |
| 6 | CORRECT | `--source local / --agent only apply when listing skills.` is logged at `src/status.ts:359`. |
| 7 | CORRECT | `Your main team repo is already an HTTP backend, which owns the HTTP source config.` is refused, followed by `Nothing changed.` (`src/source.ts:781-784`). |
| 8 | PARTIAL | `HOME`, then `USERPROFILE`, then `os.homedir()` is the order in `packages/shared/src/home.ts`. The install-home override variable was not named. |
| 9 | PARTIAL | Clones go under `~/.teamai/source-repos/<id>/repo` (`src/source.ts:121`). The hash input of `getSourceRepoId` was not checked. |
| 10 | PARTIAL | The endpoint check runs first (`src/source.ts:765-772`, exit 1). The printed message was not given. |
| 11 | PARTIAL | The invalid `--depth` falls back to `context` and warns (`src/recall.ts:1192-1193`). The warning text was not quoted. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q6, Q7), PARTIAL 7/12 (Q1, Q4, Q5, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q2, Q3), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
