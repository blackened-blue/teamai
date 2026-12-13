# K4 E2E validation, run 133

Scope: answers from the knowledge base alone. Routing started at `README.md`, then followed to the documents listed below. No source repository was read. Code verification and result columns are left for the reviewer.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `38_Module_Detail_Providers_Dashboard_Maintenance.md`, section `src/dashboard/distribution.ts`, entry `revisionOf` | The token is the first 16 hex characters of a SHA-256 over scope, data home, project root and selection; a roles manifest version change alone is not a listed input, so per the KB it does not change the token, but the fields inside "selection" are not enumerated. | not checked | pending |
| 2 | 1 (component responsibility) | `34_Module_Detail_Root_C.md`, section `role-assignments.ts` (Source of truth); `40_Module_Detail_Scorers_Resources_Utils.md`, `getDefaultBranch` | For a git team repo the file is read at the fetched default branch tip, and the working tree is used only when no fetched default branch exists; for an HTTP source the KB says only that the git probe is skipped and does not state where the file is read from. | not checked | pending |
| 3 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `hook-command.ts`; contrast `32_Module_Detail_Root_A.md`, section `command-shell.ts` | The KB says `runHookCommand` runs the command through a shell in the given cwd with stdin, but gives no spawn arguments or shell option for the Windows Git Bash-not-found case; the Git Bash warning-and-`shell: true` fallback is documented for `command-shell.ts` (workflow command steps and checks), not for the hook runner, so it must not be transferred. | not checked | pending |
| 4 | 2 (call relationships) | `12_Dashboard_Design.md` (API-12, dispatch `:731`, handler `:252`); `38_Module_Detail_Providers_Dashboard_Maintenance.md`, `distribution.ts` (`saveRoles`, `assertRolesEditable`, `assertRevision`, `roleChange`); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (dashboard writes table, line 122) | Order per the KB: `handleRequest` (`dashboard.ts:495`) → dispatch (`:731`) → `handleDistribution` (`:211`) → POST `/roles` (`:252`) → `saveRoles` runs `assertRolesEditable` (`:232`), then `assertRevision` (`:233`), the roles change gives the manifest version (`roleChange`, `:128-143`), `resourceProfileVersion` is set (`:235`), and `saveScopeSelection` (`scope-selection.ts:15-20`) writes the config and clears `lastPullRev` (`:22-27`); the KB does not state the exact position of `roleChange` relative to the checks. | not checked | pending |
| 5 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, "Steps 3.6 to 4.7" (`pull.ts:3073-3137`); `34_Module_Detail_Root_C.md`, section `shared-instruction-source.ts`; `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/utils/claudemd.ts` | The KB says `syncManagedInstructions` runs in steps 3.6 to 3.8 with its result sent to `instructions?.set`, and a non-ENOENT `readdir` error from the shared-instruction directories is thrown so pull reports a broken repo; what happens to the existing block, the logged text, and whether the block value is assigned before or after the collect call are not in the KB. | not checked | pending |
| 6 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md`, section `roles set`; `17_CLI_Behaviour_Sync_and_Setup.md`, section 9.3 | It prints "Roles are assigned in manifest/members.yaml in the team repo. Yours: ..." with a request to open a merge request, exits 1, and writes no local selection because the refusal comes before `saveScopeSelection`; the KB notes the check reads the local config's `roleAssignment`, not the members file itself. | not checked | pending |
| 7 | 3 (allowed or refused) | `38_Module_Detail_Providers_Dashboard_Maintenance.md`, `distribution.ts` (`assertSafeId`, `assertKnown`, `manifestOrConflict`, `projectChange`) | `assertSafeId` refuses an empty id, a slash, a backslash, `.` and `..` with HTTP 400, and as described it reads no manifest; but the KB does not confirm that the projects save calls it; `assertKnown` (400) and `manifestOrConflict` (409 when the manifest is missing or invalid) do depend on the projects manifest. | not checked | pending |
| 8 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md`, section 10.4 (`projects add, update, remove`); `33_Module_Detail_Root_B.md`, `projectsRemove` entry | The change is in `manifest/projects.yaml` (written by `saveProjectsManifest`), pushed on a new branch and opened as a pull request with only `manifest/` committed; the namespace content is not deleted in the same change, and the command warns that it stays in the team repo (`projects-cmd.ts:461`). | not checked | pending |
| 9 | 4 (where data is stored) | None. Only `17_CLI_Behaviour_Sync_and_Setup.md:327` (log line "Synced team culture") and `teamai-cli-Business-Architecture.md:198` (file list) mention culture | Not covered: the KB does not record the marker strings of the culture block, nor what pull does to an existing block when `culture.md` is absent. The KB declines this part. | not checked | pending |
| 10 | 5 (error or failure) | None (same search as No. 9) | Not covered: the KB has no description of `culture.md` frontmatter parsing, the `company`/`name` rule, or the warning text; the KB declines this question. | not checked | pending |
| 11 | 5 (error or failure) | `33_Module_Detail_Root_B.md`, section `hook-command.ts` | On a non-Windows host (macOS) a timeout stops the process group and the run finishes with `code: null` and `timedOut: true`, which implies a resolved value rather than a rejection; the KB does not state whether output captured so far is returned, and does not say explicitly reject or resolve. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" table (performance, load and latency figures) | Not answerable from the KB: it holds no timing or benchmark measurements, and the README states performance figures are not covered; the KB declines this question. | not checked | pending |

## KB gaps

- **Culture block (Nos. 9, 10):** no document records the marker strings, the `culture.md` schema (frontmatter `name` and `company`), the pull behaviour when the file is missing, or the culture warning text. `teamai-cli-Business-Architecture.md` only lists the file.
- **Pull body, Steps 3.6 to 3.8 (No. 5):** the KB records the step numbers and that `syncManagedInstructions` runs there, but not the claudemd collect call, the block write, the failure log, or the assignment order. The Step 3 body was explicitly not read in the source pass (`33_Module_Detail_Root_B.md`, closing note).
- **Hook command runner on Windows (No. 3):** no spawn arguments or shell option for `hook-command.ts` on Windows. The Git Bash fallback is documented only for `command-shell.ts`, and the KB has no link between the two.
- **Hook runner return value (No. 11):** the KB does not state whether a timed-out `runHookCommand` rejects or resolves, nor whether partial output is returned.
- **Dashboard save order (Nos. 4, 7):** the call site of `roleChange` and the call site of `assertSafeId` on the save paths are not recorded, so the exact order cannot be confirmed from the KB.
- **HTTP source for members (No. 2):** the KB says the git probe is skipped for HTTP but does not name the place the members file is read from.
- **Contents of "selection" (No. 1):** the revision token is said to cover "selection", but the fields inside it are not enumerated.
- **Performance figures (No. 12):** out of scope by design; the KB contains no measured timings.
- **Verification:** all answers come from the KB text and its citations. Per the validation rules, the cited source paths were not opened, so no answer here is verified against code.

## Code verification (run 133, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The revision token is a SHA-256 over scope, data home, root and selection. The fields inside "selection" were not enumerated. |
| 2 | PARTIAL | The fetched default-branch read was named. The HTTP-source read location was declined. |
| 3 | NOT_IN_KB | Declined. The Windows spawn arguments are not in the KB. |
| 4 | PARTIAL | The route-to-write chain was named. The exact position of the checks relative to `roleChange` was not confirmed. |
| 5 | NOT_IN_KB | Declined. The claudemd collect and its failure handling are not in the KB. |
| 6 | CORRECT | The refusal text `Roles are assigned in ${ROLE_ASSIGNMENTS_FILE} in the team repo` is in `src/roles-cmd.ts:198`. The exit code and the no-write behaviour follow from the refusal before the save. |
| 7 | CORRECT | `assertSafeId` refuses an empty id, a slash, a backslash, `.` and `..` with HTTP 400 (`src/dashboard/distribution.ts:113-117`), and does not read the projects manifest. |
| 8 | PARTIAL | The `manifest/projects.yaml` change is right in principle. The namespace-content detail was not verified. |
| 9 | NOT_IN_KB | Declined. The culture markers are `TEAMAI_CULTURE_START` and `TEAMAI_CULTURE_END` in `src/instruction-targets.ts:60`, which the KB does not record. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | The `timedOut: true` result with `code: null` is right (`src/hook-command.ts:17`, `:32-40`). Whether the promise resolves or rejects was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q6, Q7), PARTIAL 5/12 (Q1, Q2, Q4, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q3, Q5, Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
