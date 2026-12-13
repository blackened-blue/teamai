# K4 end-to-end validation, run 153

Source: knowledge base only (`/Users/blackened-blue/Desktop/codespaces/knowledge`). No source repository was read. Questions: `_review/k4-questions-run153.md`.

Routing used: README routing rules (module index 21 to 31, then module detail 32 to 43 for file-level questions; Technical Architecture chapter 3 for call-path questions; component documents and deep branches where they hold the detail).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (src/folder-markers.ts row); 33_Module_Detail_Root_B.md, section folder-markers.ts | holdsMarker returns false for a null marker, else reads the directory listing and tests for an exact string match of the marker name; any read error returns false; the case-insensitive file system point is not covered | not checked | pending |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (driver-identity.ts row); 32_Module_Detail_Root_A.md, section driver-identity.ts | workspace is the resolved workspace path passed in; machine is the host name, or 'unknown' when it cannot be read; sameDriver needs kind, machine and workspace all equal | not checked | pending |
| 3 | 1 (component responsibility) | 29_Module_Index_Packages_A.md (type-of-service.ts row); 41_Module_Detail_Packages_Core.md, section type-of-service.ts | Patches the Socket prototype's setTypeOfService, swallows only EINVAL errors (returns this) and rethrows others; on Node versions without setTypeOfService (the KB says before Node 24) it returns early and does nothing; a marker symbol makes repeat calls return early | not checked | pending |
| 4 | 2 (call relationships) | 13_CLI_Core_Design.md (code entry, preAction at src/index.ts:133); 14_Uncovered_Modules_Design.md, section 6 (when the guard runs); 62_Deep_Branches_Round18.md (migration trigger); Technical Architecture chapter 3 has no chain for this | The dry-run refusal runs first (src/index.ts:155-158, dryRunRefusal in src/dry-run-guard.ts); the auto-migration runs after it (src/index.ts:178-182, maybeMigrate in src/migrate.ts:578), and only for init, pull and push (MIGRATION_TRIGGER_COMMANDS) plus queueing commands | not checked | pending |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md, section env-reserved.ts; 15_Additional_Modules_Design.md, section Reserved names | reservedTeamEnvWarning (src/env-reserved.ts:38-52) relies on isReservedTeamEnvKey (:25), which rejects the TEAMAI_ENV_SH_<hash> markers (:30), defined in src/env-reserved.ts; the KB lists env-commands.ts:41 as the only caller, so the pull call in the question is not confirmed by the KB; the KB says <hash>, not 64 hex digits | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 6 (special cases); 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 4.3 (--dry-run row) | import --from-repo <url> --dry-run is the preview: it reads the remote head with git ls-remote and prints "[dry-run] Would import ..." with no clone, lock or AI; import --from-iwiki --dry-run is refused by the guard in src/dry-run-guard.ts:205-216 unless a previewing source is given, with exit 1; the exact refusal text for this special case is not in the KB | not checked | pending |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md, section Reserved names and the env.sh bullets (lines 123-139) | No export: ZDOTDIR is in TEAM_ENV_RESERVED_NAMES; the filter that drops it is envShVariables (src/env-resolution.ts:425-434, line 432), not src/resources/env.ts, whose generateEnvFile only writes the entries it receives; the member sees the reserved-name warning from pull (src/pull.ts:949, src/resources/env.ts:528-529) and no export line | not checked | pending |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md, section env-sh-exports.ts; 21_Module_Index_Root_A.md (env-sh-exports.ts row) | Record file env.sh.exports.json beside env.sh; each entry is a digest, not the value (the digest method is not stated); KEPT_PER_KEY = 20 entries kept per key; written so that only this user can read it, but the numeric file mode is not stated | not checked | pending |
| 9 | 4 (where data is stored) | 15_Additional_Modules_Design.md, section Skill exclusion; 17_CLI_Behaviour_Sync_and_Setup.md, section 7.3; 32_Module_Detail_Root_A.md, section exclude.ts | The field is LocalConfig.excludedSkills (src/types.ts:1085), saved in the user config or, through saveLocalConfigForScope, the project or workspace config; saving sets state.lastPullRev to null, so the next pull is a full sync | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md, section env-sh-exports.ts (readRecord, lines 925-927) | Not covered: the KB records only that readRecord returns an empty map when the record is missing; what happens to valid JSON that is not an object of string arrays, and whether anything is logged, is not recorded; the model declines to answer | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section fs-failure.ts (canList, lines 93-100) | Folder that exists but whose parent cannot be entered: a permission failure is parsed and is not "missing", so canList returns false (the errno is inferred, not stated); folder that does not exist: ENOENT counts as missing, so canList returns true; a non-parsing error is rethrown | not checked | pending |
| 12 | 6 (knowledge boundary) | 10_Hooks_Design.md (line 226); 11_Dev_and_Verification_Design.md (lines 26, 175); 31_Module_Index_Scripts_Plugin_Website.md (scripts/agent-wait-budget.ts row) | Declined: the KB describes what the agent wait budget counts (process starts and file writes that a hook or pull makes the agent wait on, first and second run, counts not time), but holds no CI report and no per-PR first-run figure for teamai pull; CI reports are outside the KB boundary | not checked | pending |

## KB gaps

- **Q1:** The KB says the lookup is an exact string match on the directory listing, but does not explain why a lower-case `rule.md` fails on a case-insensitive file system. The answer to the "why" is an inference from that rule.
- **Q3:** The "before Node 24" condition is stated in the KB as a fact (41_Module_Detail_Packages_Core.md, type-of-service.ts) but is not traced to a version check in the document.
- **Q5:** Premise conflict. The question says pull calls reservedTeamEnvWarning, but 32_Module_Detail_Root_A.md lists only env-commands.ts:41 as its caller, while 15_Additional_Modules_Design.md says pull also warns (src/pull.ts:949) without naming the function. The KB also does not say the marker has 64 hex digits, only `<hash>`, and does not name the call from reservedTeamEnvWarning to isReservedTeamEnvKey.
- **Q6:** The exact refusal text for the --from-iwiki special case, and the exit code of a successful --from-repo dry run, are not stated.
- **Q7:** Premise conflict. The question says the filter is in src/resources/env.ts. The KB places the filter in src/env-resolution.ts (envShVariables), and the KB does not say what pull prints in the reserved-name case, beyond the warning location.
- **Q8:** The numeric file mode of env.sh.exports.json, and how each digest is computed, are not stated.
- **Q10:** Behaviour of readRecord for valid JSON of the wrong shape, and any logging, is not covered.
- **Q11:** The errno that accessSync returns for a folder inside a parent the user cannot enter is not stated in the KB (the answer assumes a permission error).
- **Q12:** Per-PR CI wait-budget reports are outside the KB. Only the mechanism is covered.
- **Routing:** Technical Architecture chapter 3 has no call chain for the preAction order (Q4) or for the reserved-name check (Q5), so both questions depended on component documents and deep branches.

## Code verification (run 153, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The exact-string match against the directory listing was stated (`src/folder-markers.ts`). The case-sensitivity explanation was declined. |
| 2 | CORRECT | The `machine` falls back to `unknown` when the host name cannot be read (`src/driver-identity.ts:10-15`). |
| 3 | PARTIAL | The swallow-`EINVAL` and rethrow rules were stated (`packages/shared/src/type-of-service.ts`). The Node 24 threshold was taken from the KB and not traced to code. |
| 4 | CORRECT | The dry-run refusal runs first in `preAction` (`src/index.ts:155-158`), before the migration step. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | The `--from-repo` preview and the `--from-iwiki` refusal were stated. The exact refusal text was declined. |
| 7 | CORRECT | `ZDOTDIR` is a reserved name, and the filter is `envShVariables` in `src/env-resolution.ts:425`, which corrects the question's premise. |
| 8 | PARTIAL | The record file beside `env.sh` and the 20-entry cap were stated. The numeric mode was declined. |
| 9 | CORRECT | `excludedSkills` is a `LocalConfig` field (`src/types.ts:1085`), saved through the scope config path. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | The missing-folder and parent-permission cases were stated. The errno for the parent case was inferred, not verified. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q2, Q4, Q7, Q9), PARTIAL 5/12 (Q1, Q3, Q6, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q5, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
