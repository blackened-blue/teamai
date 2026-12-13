# K4 end-to-end validation, run 88

Source: knowledge base only (`/Users/blackened-blue/Desktop/codespaces/knowledge`), routed from `README.md`. No source repository was read. Questions: `_review/k4-questions-run88.md`. Code baseline in the KB: `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, section `mcp list` (lines 566-570); 33_Module_Detail_Root_B.md, section `mcp-cmd.ts`; 22_Module_Index_Root_B.md | `mcpList` in `src/mcp-cmd.ts` (entry at :37) prints "MCP-capable tools detected" at `src/mcp-cmd.ts:129-139`; the KB does not name the helper that decides which tools are capable. | not checked | pending |
| 2 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md, sections 10.4 and 9.6; 16_CLI_Command_Reference.md (`projects remove`, `src/index.ts:570`); 22_Module_Index_Root_B.md | `projects remove` is handled in `src/projects-cmd.ts` (remove branch at :447-461), runs through `runManifestEdit` (`src/manifest-edit.ts:30-64`), and the changed manifest is written by `saveProjectsManifest` (call at `src/projects-cmd.ts:328`); the handler name and the definition site of `saveProjectsManifest` are not in the KB. | not checked | pending |
| 3 | 1 (component responsibility) | 19_CLI_Behaviour_Workflows_and_Scoring.md, section `workflow respond` (lines 191-210); 16_CLI_Command_Reference.md (line 283) | `respondToHitl` (`src/workflow/run-controls.ts:217-274`) writes the run file and `--note` is parsed at `src/index.ts:935`, but the KB does not say which function stores the note on the step answer or which module exposes it as `steps.<id>.note`. | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 4 (`digest --json`, lines 174-199); 19_CLI_Behaviour_Workflows_and_Scoring.md, section `digest --json`; 32_Module_Detail_Root_A.md, `digest-failures.ts`; 51_Deep_Branches_Round7.md (plan step) | Chain: `src/index.ts:1423-1446` → `DigestFailures.print` (`src/digest-failures.ts:50`) → `DigestFailures.read` (:29) → `readScorerLabels` (`src/dashboard/scorers.ts:377`, refreshes the reports checkout) → `FailureLinks.read` and `ScorerResults.failures` → with `--scorer`, `SelfImprovement.plan` (called at `src/digest-failures.ts:61`); the module that reads the proposal branch from origin is not recorded, and the path the KB does trace reads origin's default branch (`tasksOnOrigin`, `src/digest-failures.ts:179-197`). | not checked | pending |
| 5 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md, section `mcp list` (lines 566-570); 15_Additional_Modules_Design.md, section "MCP config writer" (lines 179, 184); 33_Module_Detail_Root_B.md, `mcp-cmd.ts` | Not settled: the KB says `mcp list` prints each server's "installed tools" (`src/mcp-cmd.ts:88-112`) and records what the writer reads (each tool's MCP config located by `locate`, the managed-MCP manifest, team `mcp.yaml`), but it does not trace how `mcp list` combines them. | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 4 (line 179, 197); 19_CLI_Behaviour_Workflows_and_Scoring.md, section `digest --json` (line 471) | No. `--proposal` without `--json` is refused with `invalid_arguments: --scorer and --proposal print with --json. Add --json.` and exit 1 (`src/index.ts:1437-1441`); the KB records no file for the refusal and does not say which output stream it uses. | not checked | pending |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md, section 10.4 (line 638) | Yes, the KB shows no refusal for active directories: `remove` warns that directories with the project active fall back to role-only filtering (`src/projects-cmd.ts:460`) and that the namespace content stays in the team repo (`src/projects-cmd.ts:461`), so it does not delete that content; whether the command asks for confirmation is not recorded. | not checked | pending |
| 8 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md, sections 10.1 (line 613) and 10.4 (line 638); 15_Additional_Modules_Design.md | The new entry goes into `manifest/projects.yaml` in the local team repo checkout, written by `saveProjectsManifest` (call at `src/projects-cmd.ts:328`) inside the `runManifestEdit` path, then committed by `pushManifestChange`. | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md, section "Writes" of `mcp inject` (line 584); 15_Additional_Modules_Design.md, section "MCP config writer"; 33_Module_Detail_Root_B.md, `mcp-reconcile.ts` (line 597); 08_Workflow_Engine_Design.md (line 79) | For user scope the record is `~/.teamai/managed-mcp.json` (`src/types.ts:1849-1865`, written at `src/mcp-reconcile.ts:1777`); the KB does not name the function that returns that path; the directory comes from `getDataHome` (`src/types.ts:3876-3884`), falling back to `getTeamaiHome` (user scope: `~/.teamai`, with `getTeamaiHomeDir` at `src/types.ts:1975-1977`). | not checked | pending |
| 10 | 5 (error or failure case) | 15_Additional_Modules_Design.md, sections "Secrets" (line 118) and "Desired set" (lines 162-167); 18_CLI_Behaviour_Machine_and_Hooks.md, section `mcp list` (lines 568, 570) | The KB says an unset `env` reference is kept unresolved (`src/env-resolution.ts:340-345`) and `mcp list` prints the secret name with a state (`src/mcp-cmd.ts:88-112`), but it does not record the wording of that state, and it does not say whether an unset variable makes the exit status 1 (`src/mcp-cmd.ts:44-46`, `:62-63`); the printing function is `mcpList` (`src/mcp-cmd.ts:37`) at the KB's level of detail. | not checked | pending |
| 11 | 5 (error or failure case) | 19_CLI_Behaviour_Workflows_and_Scoring.md, section `digest --json` (lines 475-480); 14_Uncovered_Modules_Design.md, section 4 (lines 188, 194) | No error is reported: without `--scorer` the command prints `{"data": <view>}` to stdout and exits 0, written by `DigestFailures.print` in `src/digest-failures.ts:50-56`; the KB does not show `--proposal` being used without `--scorer`, so it appears to have no effect here (my inference, not recorded in the KB). | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, section "Explicitly not covered" (performance, load and latency figures); 14_Uncovered_Modules_Design.md, section 4 | Declined: the knowledge base holds no timing or load figures for this command, and its boundary excludes them; the KB has no measurement from this command. Point to the command at `src/index.ts:1423-1446` and to a timed run by the team on its own repo. | not checked | pending |

## KB gaps

1. The function that decides "MCP-capable tools detected" in `mcp list`, and how it is related to the per-tool `TOOLS` channels (Q1).
2. The name of the `projects remove` handler in `src/projects-cmd.ts`, and the definition site of `saveProjectsManifest` (Q2, Q8).
3. The comparison `mcp list` makes to decide that a server is installed in a tool (Q5).
4. The function name that returns the managed-MCP record path; the KB has only the path and the line numbers (Q9).
5. The wording of the secret state `mcp list` prints for an unset variable, and whether that makes the exit status 1 (Q10).
6. How `workflow respond --note` is stored on the step answer, and which module exposes it as `steps.<id>.note` (Q3).
7. The module that reads the `teamai/self-improvement/<scorer>` proposal branch from origin during `digest --json --scorer --proposal`; the KB traces only origin's default branch in `tasksOnOrigin`, and the dashboard's `proposedChanges` (`src/dashboard/self-improvement.ts:238-278`) is not on this path (Q4).
8. Where a refused `digest` argument combination writes its message (stdout or stderr), and whether any file is involved (Q6).
9. Timing and load figures for `digest` on large repositories; this is outside the KB by design (Q12).

## Code verification (run 88, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `MCP-capable tools detected` header is at `src/mcp-cmd.ts:129`, and `mcpList` at `:37`. The helper that picks the tools was not named. |
| 2 | PARTIAL | `saveProjectsManifest` is called at `src/projects-cmd.ts:328` and defined at `src/projects.ts:174`. The handler name was not given. Doc 17 fixed. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | `SelfImprovement.plan` is called at `src/digest-failures.ts:61`. The origin proposal-branch reader was not identified. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | The refusal (`src/index.ts:1437-1441`, exit 1) is right. The output stream was not stated; it is `log.error`, which the answer did not name. |
| 7 | CORRECT | The warnings at `src/projects-cmd.ts:460-461` say directories fall back to role-only filtering and the namespace content stays in the team repo. There is no refusal, and nothing is deleted. |
| 8 | PARTIAL | The write call at `:328` and the `runManifestEdit` path are right; the defining file `src/projects.ts:174` was not given. |
| 9 | PARTIAL | The record is `~/.teamai/managed-mcp.json` (`src/types.ts:1792`). The function that returns the path was not named. |
| 10 | NOT_IN_KB | Declined; the printed state and exit change are not in the KB. |
| 11 | CORRECT | Without `--scorer`, `DigestFailures.print` prints `{"data": view}` to stdout and returns with no exit code (`src/digest-failures.ts:52-57`), so exit 0. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q7, Q11), PARTIAL 6/12 (Q1, Q2, Q4, Q6, Q8, Q9), INCORRECT 0/12, NOT_IN_KB 3/12 (Q3, Q5, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0% (target at least 80%: NOT met).

KB fix made after this run: doc 17 (`saveProjectsManifest` is defined at `src/projects.ts:174`).
