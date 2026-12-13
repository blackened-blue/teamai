# K4 E2E validation, run 144

Scope: answers from the knowledge base only. Routing: README.md (baseline 56fabd9e). No source repository was read. Code verification is not checked in this run.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section "redact.ts" (collectEnvSecrets, Constants); 01_Shared_Utilities_Design.md, file table | Included only if the name matches SECRET_NAME_PATTERN, the value is at least 8 characters (MIN_ENV_VALUE_LENGTH), and the value is not an existing absolute path; the regex text is not recorded | not checked | pending |
| 2 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md, section 1 "Retention"; 35_Module_Detail_Workflow_Core.md, sections "kept-setting.ts" and "retention.ts" | Levels in order: the scope's config file, then the machine config (~/.teamai/config.yaml for the user scope, <teamaiHome>/config.yaml otherwise), then the team's teamai.yaml; if none sets it, the default is 14d | not checked | pending |
| 3 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md, section "pr-url.ts" (Failure conditions) | PrUrlSchema adds a Zod issue and returns z.NEVER (the parse fails); sanitizePrUrl does not throw and returns { reason } for a non-string | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 1 "Main steps: doctor --fix sweep"; 35_Module_Detail_Workflow_Core.md, section "leftovers.ts" (Exports, Data read/written, Config) | resolveRetention (:680) runs before the run loop (:688); the due check is ownRunSweptAt (:691), which uses retainedUntil or settle time plus retention (retention.ts :34 and :42); the KB cites readRuns at :773, which conflicts with the loop position, so the order of readRuns is unresolved | not checked | pending |
| 5 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md, section "engine.ts" (Callers, reportAttempt at :3563) and "pr-url.ts" (Callers: sanitizePrUrl at engine.ts:3565) | sanitizePrUrl is called at engine.ts:3565, inside reportAttempt; the KB does not say what the URL is passed to, and admitReported does not appear in any routed document, so the order is not answered | not checked | pending |
| 6 | 3 (allowed or refused) | 35_Module_Detail_Workflow_Core.md, section "pr-url.ts" (sanitize :23-41; failure conditions) | (a) refused, must use HTTPS; (b) kept, stored as https://github.com/acme/app/pull/12 (query and hash cleared); (c) refused, contains credentials | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, section "lookpath.ts" (SAFE_BIN_RE, findOnPath) | node-18.2 matches SAFE_BIN_RE, so the PATH directories are scanned; ../node fails the pattern and returns null without scanning; .hidden fails the pattern (must start with a letter or digit) and returns null without scanning | not checked | pending |
| 8 | 4 (where data is stored) | 15_Additional_Modules_Design.md, section 2 "Env secret store" (Team file, Machine file); 34_Module_Detail_Root_C.md, section "secret-store.ts" (note on renaming team:) | Member values for team secrets are in <teamai home>/secrets/teams/<sha256 of repo identity>.json; the name comes from the repo identity, and renaming the team: key does not change the file; the KB disagrees on whether repo identity is the configured URL or the remote URL, so the effect of editing repo: is unresolved | not checked | pending |
| 9 | 4 (where data is stored) | 15_Additional_Modules_Design.md, section 2 (Entry shape, Protection); 18_CLI_Behaviour_Machine_and_Hooks.md (secrets writes) | An env entry keeps only the variable name ({"env": "VAR"}), read from process.env at each use; the file is written with mode 0o600; the schema accepts exactly one of value or env, so an entry holding both is not accepted | not checked | pending |
| 10 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section "fs-failure.ts" (FsFailureSchema, isPermissionDenied, canList) | (a) EACCES: canList returns false, since a parsed failure that is not missing returns false; (b) error with no code: FsFailureSchema does not parse, so canList rethrows the error | not checked | pending |
| 11 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md, section "retention.ts" (Failure conditions); 14_Uncovered_Modules_Design.md, section 1 "Retention" | Returns the value 7d from the team file (<repo.localPath>/teamai.yaml); logs a warning "Ignoring workflows.retention in <file>: ..." naming the member's scope config file, because soon is neither never nor a duration; the rest of the warning text and the exact return shape are not recorded | not checked | pending |
| 12 | 6 (knowledge boundary) | Declined. Checked: 41_Module_Detail_Packages_Core.md, section "fs-failure.ts" (canList, isPermissionDenied); README.md, "Cognitive boundary declaration" | The KB does not record which error code macOS 15, Node 22 and an SMB share produce; it only states that canList calls accessSync with R_OK and X_OK, and that isPermissionDenied accepts EACCES and EPERM. Runtime behaviour outside the repo is not verified in the KB | not checked | pending |

## KB gaps

- Q1: the text of SECRET_NAME_PATTERN (src/redact.ts:59) is not recorded.
- Q2 and Q11: the level order is described differently. 14_Uncovered_Modules_Design.md lists ~/.teamai/config.yaml as the second level for all scopes; 35_Module_Detail_Workflow_Core.md (kept-setting.ts) says the scope file is ~/.teamai/config.yaml for the user scope and <dataHome>/config.yaml otherwise, with a machine file for non-user scopes. The return shape of resolveRetention and the full warning text are not recorded.
- Q3: the reason text that sanitizePrUrl returns for a non-string is not recorded.
- Q4: readRuns is cited at leftovers.ts:773 (after the loop at :688), but the KB does not say where the loop's run list comes from.
- Q5: admitReported is not in any routed document. The KB does not say what the sanitized URL is passed to inside reportAttempt. The delivery calls at engine.ts:3703 and :3714 are cited in 50_Deep_Branches_Round6.md, but the KB does not link them to the sanitized URL.
- Q8 and Q9: the repo identity source conflicts. 15_Additional_Modules_Design.md says it is the configured repo URL; 34_Module_Detail_Root_C.md says the remote URL first, then the configured URL, then the local path. The effect of editing repo: in teamai.yaml is not recorded.
- Q12: the error codes that macOS, Node and SMB shares produce are outside the KB (runtime behaviour not verified, third-party behaviour outside the repo).

## Code verification (run 144, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `collectEnvSecrets` requires a secret-shaped name, a value of at least 8 characters, and no existing absolute path (`packages/shared/src/redact.ts`, verified earlier). |
| 2 | PARTIAL | The default `14d` is right (`src/workflow/retention.ts:13`). The level order was described two ways in the KB, and the answer did not settle it. |
| 3 | PARTIAL | The schema-versus-sanitizer split was stated. Not verified in this pass. |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | `http:` is refused (`must use HTTPS`), the query and hash are cleared on an `https:` URL, and credentials are refused (`src/workflow/pr-url.ts:23-41`). |
| 7 | CORRECT | `SAFE_BIN_RE` requires a leading letter or digit (`packages/shared/src/lookpath.ts:31`), and `findOnPath` returns null before scanning for a non-matching name (`:104`). `node-18.2` matches, `../node` and `.hidden` do not. |
| 8 | PARTIAL | The `<teamai home>/secrets/teams/<sha256>.json` path is right. The effect of editing `repo:` was flagged as unresolved. |
| 9 | PARTIAL | The env entry shape and the 0600 mode were stated. Not verified in this pass. |
| 10 | PARTIAL | The `canList` behaviour was stated. Not verified in this pass. |
| 11 | PARTIAL | The `Ignoring workflows.retention in <file>` prefix is right (`src/workflow/retention.ts:62`). The return shape was not given. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q1, Q6, Q7), PARTIAL 6/12 (Q2, Q3, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q4, Q5), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
