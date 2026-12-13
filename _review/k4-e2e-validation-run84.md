# K4 E2E validation, run 84

Source questions: `_review/k4-questions-run84.md` (12 questions).
Method: knowledge base only. Start at `README.md`, follow its routing rules, and read only the documents routing points to. Nothing in the teamai-cli source repository was read. Baseline commit recorded in the KB: `56fabd9e`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §9.1; 34_Module_Detail_Root_C.md (roles-cmd.ts) | `effectiveRoles` (src/roles-cmd.ts:180-186) sets the source: `roleAssignment.source` when set, else `local` when a primary role exists, else `none`; `--json` prints the effective roles and `assignmentFile` (roles-cmd.ts:217). | not checked | pending |
| 2 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.5 (fetch-mr); 33_Module_Detail_Root_B.md (import-from-mr.ts, import-mr.ts); 03_Git_Providers_Design.md §5 Flow 5 | The KB names `fetchMR`, which routes by URL host (src/import-mr.ts:19-56) to per-platform readers such as `fetchGitLabMR` and `fetchGitHubPR`; the KB does not list which fields (title, commits, diff, review threads) are read, and the two documents disagree on where `fetchMR` is defined. | not checked | pending |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (digest-failures.ts, Print); 19_CLI_Behaviour_Workflows_and_Scoring.md §7 | `DigestFailures.print` (src/digest-failures.ts:54-72) attaches `data.improvement` from `SelfImprovement.plan` (src/self-improvement.ts); the KB names no function that refuses an unknown scorer. | not checked | pending |
| 4 | 2 (call relationships) | 19_CLI_Behaviour_Workflows_and_Scoring.md §3 (self-improvement run); 34_Module_Detail_Root_C.md (self-improvement.ts); 08_Workflow_Engine_Design.md (searched, no match) | Declined for the plan step's command: the KB does not name the CLI command or the function that prints it. It records only that the workflow's `if` is evaluated on the `SelfImprovement.plan` output (self-improvement.ts:44-57), and that the workflow steps were not verified. | not checked | pending |
| 5 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.1 and §4.4; 33_Module_Detail_Root_B.md (import-from-mr.ts) | `importCmd` hands `--from-mr` to src/import-from-mr.ts (dispatch at src/import.ts:232-242; run start at import-from-mr.ts:406-438, which starts `teamai-import-from-mr` with publish true). The KB names `ImportFromMr.fetch` as the CLI entry but does not name the function that starts the run. | not checked | pending |
| 6 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md §6 (script run); 34_Module_Detail_Root_C.md (team-scripts.ts, script-commands.ts) | No, the script does not run. `runTeamScript` (src/team-scripts.ts:117-124) returns `skipped` for a path that leaves the team repo; `scriptRun` (src/script-commands.ts:55-61) prints "was not run because its path leaves the team repo" and exits 1. | not checked | pending |
| 7 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md §7 (digest) | No. `--scorer` without `--json` is refused with `invalid_arguments` ("--scorer and --proposal print with --json. Add --json."), at src/index.ts:1437-1441, exit 1. | not checked | pending |
| 8 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.4 (`--output`); 33_Module_Detail_Root_B.md (import-from-mr.ts, `--drafts`) | With `--output <dir>` the accepted draft is written to `<dir>/learning.md` (or `learning-<n>.md` for several MRs) and not published (src/import-from-mr.ts:215-231). The KB gives no rule for `<n>`, and the two documents name the option differently (`--output` in doc 20; `--drafts` with `--target` in doc 33). | not checked | pending |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (roles.ts, role-assignments.ts) | `roles list` reads `<team repo>/manifest/roles.yaml` (`loadRolesManifest`, src/roles.ts:146). Assignments come from `manifest/members.yaml` (role-assignments.ts:13). The KB records no `teamai.yaml` setting that changes either location. | not checked | pending |
| 10 | 5 (error or failure case) | 34_Module_Detail_Root_C.md (roles.ts; roles-cmd.ts); 17_CLI_Behaviour_Sync_and_Setup.md §9.1 | Unparseable manifest: `loadRolesManifest` throws "Invalid roles manifest YAML" (src/roles.ts:162). Plain form prints the error and "Run teamai roles init..." and exits 1 (src/roles-cmd.ts:227-229). `--json` still prints effective roles and `assignmentFile` (roles-cmd.ts:214-217), but the KB gives no exit status for that case. | not checked | pending |
| 11 | 5 (error or failure case) | 32_Module_Detail_Root_A.md (digest-failures.ts, Print); 19_CLI_Behaviour_Workflows_and_Scoring.md §7 | The KB says a plan error with `--scorer` prints `{"error":...}` on stdout, its message on stderr, and exits 1 (digest-failures.ts:60-70). It does not confirm that an unknown scorer reaches that path, and names no unknown-scorer check. The only error source named is `SelfImprovement.plan`. | not checked | pending |
| 12 | 6 (knowledge boundary) | None. Node.js documentation is outside the KB; README "Explicitly not covered" lists third-party libraries and SDKs. | Declined: the KB does not record Node.js's documentation for `child_process.spawn` or `windowsHide`. It records only how teamai calls spawn (01_Shared_Utilities_Design.md, not read for this question). | not checked | pending |

## KB gaps

- **Plan step of `teamai-self-improvement` (Q4):** the workflow steps are listed as "not verified" in 19 (`workflows/teamai-self-improvement.yaml:6-37`), and the CLI command the plan step runs is not named anywhere in the routed documents.
- **Unknown-scorer check (Q3, Q11):** no function or refusal for an unknown scorer name is documented. `SelfImprovement.plan` is the only error source named on this path.
- **`fetchMR` location and fields (Q2):** doc 20 places `fetchMR` at src/import-from-mr.ts:90-122, while doc 33 places the host router at src/import-mr.ts:19-56. The fields each reader retrieves (title, commits, diff, review threads) are not documented.
- **Start function for `import --from-mr` (Q5):** the function at src/import-from-mr.ts:406-438 that starts the run is not named.
- **Option name and numbering for `--from-mr` output (Q8):** doc 20 says `--output`, doc 33 says `--drafts` with `--target`. The rule that sets `<n>` in `learning-<n>.md` is not documented.
- **Exit status of `roles list --json` when the manifest is unreadable (Q10):** only the plain form's exit status is recorded.
- **Relocating the roles manifest (Q9):** no `teamai.yaml` setting that changes `manifest/roles.yaml` is recorded, and the KB does not say whether none exists.
- **`postDeploy` path check (Q6):** the KB does not say whether the "leaves the team repo" check follows symlinks.
- **Node.js `windowsHide` (Q12):** outside the KB (declined as designed).
- **Freshness:** every answer is from the KB at baseline `56fabd9e`. None was checked against source, so the "Code verification" column stays "not checked" as instructed.

## Code verification (run 84, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `effectiveRoles` (`src/roles-cmd.ts:180-186`) sets the source from `roleAssignment.source`, else `local` or `none`. |
| 2 | PARTIAL | `fetchMR` is defined at `src/import-mr.ts:19` and routes by host. The fields it reads were not given. Doc 20 cited the wrong file; fixed. |
| 3 | PARTIAL | `DigestFailures.print` (`src/digest-failures.ts:52-56`) is right; the unknown-scorer refusal was not found. |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | The dispatch is at `src/import.ts:232-234`; the start function is `start` at `src/import-from-mr.ts:406`, which the answer did not name. |
| 6 | CORRECT | `scriptRun` prints `was not run because its path leaves the team repo.` and sets exit 1 (`src/script-commands.ts:55-61`). |
| 7 | CORRECT | `--scorer` without `--json` gives `invalid_arguments` and exit 1 (`src/index.ts:1437-1441`). |
| 8 | PARTIAL | The publish function is at `src/import-from-mr.ts:215`; the file naming for `<n>` was not verified. |
| 9 | CORRECT | `manifest/roles.yaml` (`src/roles.ts` comments) and assignments in `manifest/members.yaml` (`src/role-assignments.ts:13`). |
| 10 | PARTIAL | `Invalid roles manifest YAML` (`src/roles.ts:162`) and the plain-form exit 1 (`src/roles-cmd.ts:227-229`) are right; the `--json` exit status was not given. |
| 11 | PARTIAL | The `{"error":...}` line on stdout is at `src/digest-failures.ts:63-64`; the unknown-scorer path was not confirmed. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q6, Q7, Q9), PARTIAL 6/12 (Q2, Q3, Q5, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q4), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7% (target at least 80%: NOT met).

KB fix made after this run: doc 20 (`fetchMR` is defined in `src/import-mr.ts:19`, not `src/import-from-mr.ts:90-122`).
