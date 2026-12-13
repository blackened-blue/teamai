# K4 end-to-end validation, run 74

Scope: answers from the knowledge base only (`/Users/blackened-blue/Desktop/codespaces/knowledge`). Routing started at `README.md` (baseline `56fabd9e8e7493efc140133ed095131e6ef26f8f`). No source repository was read. Questions: `_review/k4-questions-run74.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `01_Shared_Utilities_Design.md`, sections "Module map" (`redact.ts` row), "Core signatures", "Configuration" | Declined for the header step: the KB names `redact` (`redact.ts:150`) and `redactWithEnv` (`:215`), and `writeToFile` in `debug-log.ts:89`, but does not say which module masks credential-carrying headers on report, sync or ack requests, or which module calls it. | not checked | pending |
| 2 | 1 (component responsibility) | `12_Dashboard_Design.md`, sections "AI Quick Reference" (code entry), "Non-API routes" (NA-01), "Flow D: start and stop" | `handleRequest` in `src/dashboard.ts` answers `/` (route branch `:512-516`) with the page from `getDashboardHtml` in `src/dashboard-html.ts:7`. The server starts in `startDashboard` (`src/dashboard.ts:52`), reached from the `dashboard` command in `src/index.ts:1451-1455`. | not checked | pending |
| 3 | 1 (component responsibility) | `18_CLI_Behaviour_Machine_and_Hooks.md`, sections 6 (`source remove-http`) and 8 (`hooks inject`); `10_Hooks_Design.md`, "Sub-modules" | Declined: the KB shows OpenClaw as an adapter file written by `hooks inject` (`src/hooks-cmd.ts:72-111`) and removed in `source remove-http` (`src/local-agent.ts:7488-7489`), but does not name the function that decides whether the OpenClaw team-hooks plugin file is written or removed, nor its condition. | not checked | pending |
| 4 | 2 (call relationships) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section 8 ("hooks remove"); `10_Hooks_Design.md`, "Flow C" and "Flow D" | Partly answered: `hooks remove` calls `migrateLegacyManagedHooks` first (`src/hooks-cmd.ts:378`), does not call `reconcileTeamHooksForConfig`, and handles Pi explicitly (`src/hooks-cmd.ts:469`). The KB does not name the module the Pi extension removal is handed to, nor the check that runs before deletion. | not checked | pending |
| 5 | 2 (call relationships) | `17_CLI_Behaviour_Sync_and_Setup.md`, section 5.1 ("status" output); `15_Additional_Modules_Design.md`, section 4 ("Not verified") | Partly answered, mostly a gap: section 5.1 lists the `status` lines (`Scope`, `data`, team repo, sync state, team resources, unpushed resources) and no `workspace:` line. Section 15 names `readWorkspaceChildren` (`src/workspace-children.ts:83`), `climb`, `walk` and `readChildConfig`, but says their bodies were not read, so the call path to the child-name line is not in the KB. | not checked | pending |
| 6 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md`, section 11.3 ("tags add" and "tags remove") | Declined: the KB says the type must be `skills` or `rules` (per help text, `src/index.ts:625-647`) and lists refusals for missing tags and an unreadable `tags.yaml` (`src/tags.ts:217-218`, `:232-233`, `:271-272`, `:285-288`). It records no refusal for other types and no exit code for that case, so it cannot say whether the removal runs. | not checked | pending |
| 7 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, section 3.1 ("contribute": Options, Exit codes, Writes); `01_Shared_Utilities_Design.md`, "Configuration" (`TEAMAI_AGENT_SESSION_ID`) | Partly answered: the KB ties the `session_outcome` write to a known session (`src/contribute.ts:183-199`), the contributed mark to a named session (`:498-500`), and the step outcome to a workflow attempt marker (`:220-255`); the session id may come from `TEAMAI_AGENT_SESSION_ID`. Reading these together, no outcome or mark is written, but the KB does not name the deciding function, so this conclusion is my inference. | not checked | pending |
| 8 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md`, section 2.5 (Writes table) and section 8 ("members") | Partly answered: `members/<username>.yaml` lives on the `teamai-reports` branch (older members on the default-branch clone), and `init` writes it through `updateReports` (`src/init.ts:2733-2752`, `writeFile` at `:2752`). The KB does not describe a self-bootstrap registration path; `src/bootstrap.ts:295` appears only as a `lastPullRev` reset, so the self-bootstrap writer is not identified. | not checked | pending |
| 9 | 4 (where data is stored) | `02_Default_Resources_Design.md`, section "Configuration" (params row, line 185), the workflows row (line 93), and "Replacement" (lines 62-63, 191) | Answered: the default `min_confidence` is `0.9` (range 0-1), stored in the shipped default folder `workflows/teamai-promote-learning/params.yaml`; its keys and ranges are checked by the folder schema in `src/default-folders.ts:92`. A team overrides it with a `params.yaml` in a team folder of the same name, at the team root or in an active namespace. | not checked | pending |
| 10 | 5 (error or failure case) | `17_CLI_Behaviour_Sync_and_Setup.md`, section 7.2 ("skill get") | Answered: `Skill not found: <name>` followed by an `Available:` list, on stderr, exit code 1; produced by `notFound` in `src/skill-content.ts:464-469`, with the command registered in `src/index.ts:332-359`. | not checked | pending |
| 11 | 5 (error or failure case) | `19_CLI_Behaviour_Workflows_and_Scoring.md`, section 6 ("session push") | Declined for the no-origin case: the KB lists `session push` failures as exit 1 (busy or failed single push, `src/session-flow/session-cmd.ts:412-420`) and the archive push (`:651-655`), but records no message for a missing `origin` remote and does not name the modules that produce the failure text. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, section "Explicitly not covered"; `01`-`20` are silent on Pi runtime behaviour | Declined: the KB states that the internals of AI coding tools are not covered and records only how teamai reads and writes each tool's files. Pi's runtime behaviour on an extension import error must come from Pi itself, not from this KB. | not checked | pending |

## KB gaps

1. **Header masking for backend HTTP requests (Q1).** No component section maps the debug-log path for report, sync and ack requests to a masking function. The HTTP source and local-agent flows are described in `17` and `18` only at the command level.
2. **OpenClaw team-hooks plugin decision (Q3).** The function that writes or removes the OpenClaw plugin file, and its condition, appear in no routed document. `10_Hooks_Design.md` covers hook entries, not OpenClaw plugin files.
3. **`hooks remove` with a Pi path (Q4).** The callee for Pi extension removal and the pre-delete check are not documented.
4. **`status` `workspace:` line (Q5).** The line is absent from `17` section 5.1. The workspace-children call path is open in `15` section 4.
5. **`tags remove` type validation (Q6).** No code refusal for types other than `skills` and `rules` is recorded, and no exit code for that case.
6. **Deciding function for `contribute --file` without a session (Q7).** The KB gives the line ranges (`src/contribute.ts:183-199`, `:220-255`, `:498-500`) but names no function.
7. **Self-bootstrap member writer (Q8).** `init` is the documented writer; the self-bootstrap path is not described.
8. **`session push` with no `origin` remote (Q11).** The exact message, exit code and producing modules are not recorded.
9. **Out of scope by design (Q12).** Pi internals are declared outside the KB.
10. **Freshness.** Every answer relies on the baseline `56fabd9e`. None of the cited lines was checked against the current source (Rule 7), and the README's cross-document consistency check is still pending.

## Code verification (run 74, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined; the header masking module is not in the KB. |
| 2 | CORRECT | `/` route in `handleRequest` (`src/dashboard.ts:495`, branch `:512-516`) returns `getDashboardHtml` (`src/dashboard-html.ts:7`); `startDashboard` (`src/dashboard.ts:52`); command `dashboard` (`src/index.ts:1451`). |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | `migrateLegacyManagedHooks` (`src/hooks-cmd.ts:378`) and the Pi branch (`:469`) are right. The module the Pi removal is handed to and its check were not named. |
| 5 | NOT_IN_KB | Declined; the workspace-children call path is not in the KB. |
| 6 | NOT_IN_KB | Declined. |
| 7 | PARTIAL | Line ranges (`src/contribute.ts:183-199`, `:220-255`, `:498-500`) are right. The deciding function `contribute` (`src/contribute.ts:334`) and `recordStepOutcome` (`:220`) were not named. |
| 8 | PARTIAL | The branch (`teamai-reports`) and `members/<name>.yaml` are right. The self-bootstrap writer is `bootstrap.ts:338-358` (commit `[teamai] Register member`), which the answer said was not identified; the answer gave `init` instead. |
| 9 | CORRECT | `workflows/teamai-promote-learning/params.yaml` has `min_confidence: 0.9`; the strict schema with ratio ranges is at `src/default-folders.ts:92`. |
| 10 | CORRECT | `notFound` (`src/skill-content.ts:464-469`): message, `Available:` list, exit code 1, and `diagnostic` writes to stderr (`:460-462`). |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q2, Q9, Q10), PARTIAL 3/12 (Q4, Q7, Q8), INCORRECT 0/12, NOT_IN_KB 5/12 (Q1, Q3, Q5, Q6, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3% (target at least 80%: NOT met).

KB fix made after this run: doc 17 (self-bootstrap member registration writer `src/bootstrap.ts:338-358` added to the `members/` writes row).
