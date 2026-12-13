# K4 E2E validation, run 180

Answers come from the knowledge base only (baseline `56fabd9e8e7493efc140133ed095131e6ef26f8f`). No source repository was read. Routing started at `README.md`; each row names the document and section used. Where the KB does not cover a point, the answer says so.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section "yaml.ts" (Package: shared); 01_Shared_Utilities_Design.md, module map | parseYaml uses resolveKnownTags false; set, omap, pairs, binary, timestamp and js are kept as written, warnings for those six tags are not printed, and every other library warning goes to process.emitWarning (the KB does not describe the resulting value shape). | not checked | pending |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, section "outcomes.ts"; 22_Module_Index_Root_B.md, row src/outcomes.ts | WorkOutcomeSchema is a union on kind (commit sha, pr url, learning id) and uniqueOutcomes keeps each outcome once, but the KB does not state the comparison key, so the commit-versus-learning case with the same string is not answered. | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, section "tool-definitions"; 04_Tool_Adapters_Design.md, Core mechanisms; 29_Module_Index_Packages_A.md, row src/facts.ts | The comment says every command loads BUILT_IN_FACTS, which leaves out family adapters (launch, session and token readers come from BUILT_IN_TOOLS, loaded on first use); 04 also lists version detectors in facts, which 42 and 29 do not. | not checked | pending |
| 4 | 2 (call relationships) | 41_Module_Detail_Packages_Core.md, sections "Package: runtime-paseo, offer.ts" and "Package: shared, fs-failure.ts"; 30_Module_Index_Packages_B.md, row runtime-t3 offer.ts | The KB has no call chain for the runtime-t3 offer.ts check; the documented analogue is runtime-paseo offer.ts: offerOf (:92-185), reportsTokens check (:165-166), then canList in shared fs-failure.ts (:35). | not checked | pending |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md, section "outcomes.ts", Callers line | The KB names one caller of addOutcomeStats, team-push.ts:1227; the other named caller, dashboard-collector.ts:1897, calls uniqueOutcomes instead, and what team-push does with the returned value is not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md, section "outcomes.ts"; OUTCOME_MODES at src/outcomes.ts:23 | Declined: the KB says addOutcomeStats copies the existing value and adds each delta row without writing, but records no check for run-mode keys outside OUTCOME_MODES, so whether that row is kept or the delta refused is not covered. | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, section "fs-failure.ts" | canList returns false: accessSync with R_OK and X_OK fails with EACCES, which parses as a failure that is not missing, so the check at fs-failure.ts:45 (only a missing folder returns true) decides false. | not checked | pending |
| 8 | 4 (where data is stored) | 12_Dashboard_Design.md, Data flow and CF-06; 38_Module_Detail_Providers_Dashboard_Maintenance.md, events-file bullets; 20_CLI_Behaviour_Knowledge_and_Dashboard.md, session_outcome row; 34_Module_Detail_Root_C.md, section "session-outcomes.ts" | Events go to ~/.teamai/dashboard/events.jsonl (folder built by getMachineDashboardDir, types.ts:2001-2002, via getEventsPath, dashboard-collector.ts:1375-1376); session_outcome lines are written by contribute and session-outcomes, not by the dashboard report, and no PR-lookup cache file is documented (reported-outcomes.json, built by snapshotPathIn, records reported outcomes instead). | not checked | pending |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, sections "stats.ts" and "team-push.ts"; 09_Sessions_and_Scoring_Design.md, Monitoring and alerting; 33_Module_Detail_Root_B.md, outcomes.ts Callers | Usage is read from and written to stats/<username>.yaml in the team checkout or the reports worktree (stats.ts:63-68), and team-push.ts:1227 adds outcome counts, but the KB does not say which branch that write lands on or under which key the counts are stored. | not checked | pending |
| 10 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section "yaml.ts" | The set tag warning is never printed, and parseYaml throws the first document error (yaml.ts:23); the KB does not state the order between warnings and that throw for other tags. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section "fs-failure.ts" | canList rethrows the error, because FsFailureSchema requires a code and a plain Error without one does not parse (fs-failure.ts:43), so it does not return a boolean. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" table; 41_Module_Detail_Packages_Core.md, section "yaml.ts" | Declined: third-party libraries and lockfile versions are outside the KB, so the warning text and the prefix comparison for the pinned yaml version are not in it; the KB records only resolveKnownTags false (yaml.ts:17), and the source at baseline 56fabd9e would need checking. | not checked | pending |

## KB gaps

- runtime-t3 offer.ts: the KB lists the file's role only (30_Module_Index_Packages_B.md); no call chain or canList use is documented for it. Only runtime-paseo offer.ts is traced in detail.
- uniqueOutcomes (src/outcomes.ts:52-53): the comparison key is not stated, so identity across outcome kinds is unknown.
- addOutcomeStats (src/outcomes.ts:38-50): no second caller is documented (dashboard-collector.ts:1897 uses uniqueOutcomes), and no behaviour for unknown run-mode keys is recorded.
- team-push.ts:1227: what happens to the returned outcome counts is not recorded.
- stats/<username>.yaml: the branch that receives the outcome counts and the key that holds them are not documented.
- PR lookups for outcome detection: no cache file is documented; the KB describes live provider calls only (findOpen, history), with no cache.
- session_outcome writers: the KB names contribute (contribute.ts:183-199) and session-outcomes (session-outcomes.ts:419) as writers; the dashboard report path is documented for other events, so the dashboard's part in writing session_outcome is unclear.
- BUILT_IN_FACTS contents: 04_Tool_Adapters_Design.md says it includes version detectors, while 29 and 42 do not list them. This conflict is not resolved in the KB.
- yaml.ts: the KB says tags are "kept as written" but does not describe the resulting value shape per tag, nor the order of warnings and the thrown error.
- Third-party yaml library (warning text, comparison prefix, locked version): excluded by the KB's own boundary; a check against the baseline source is needed.

## Code verification (run 180, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `parseYaml` uses `resolveKnownTags: false`, keeps `set`, `omap`, `pairs`, `binary`, `timestamp` and `js` as written without their warnings, and passes other warnings to `process.emitWarning` (`packages/shared/src/yaml.ts:4-24`). |
| 2 | PARTIAL | The union on `kind` was stated. The comparison key was declined. |
| 3 | PARTIAL | The `BUILT_IN_FACTS` comment was stated from the KB. The code comment was not verified. |
| 4 | NOT_IN_KB | The chain was declined and replaced by the paseo analogue. |
| 5 | INCORRECT | The callers are `src/digest.ts:378` and `src/team-push.ts:1227` (`addOutcomeStats` is called in both). The answer named `dashboard-collector.ts` as the second caller, which is wrong. |
| 6 | NOT_IN_KB | Declined. The code iterates only `OUTCOME_MODES` (`src/outcomes.ts:38-50`), so an unknown mode key is ignored rather than refused. |
| 7 | CORRECT | `canList` returns false for EACCES because only a missing folder returns true (`packages/shared/src/fs-failure.ts:35-46`). |
| 8 | PARTIAL | The dashboard events file location was stated. The PR-lookup cache was declined. |
| 9 | PARTIAL | `stats/<username>.yaml` is written by team-push (`src/team-push.ts:63`). The branch and key were declined. |
| 10 | PARTIAL | `parseYaml` emits warnings in a loop before it throws the first error (`packages/shared/src/yaml.ts:15-22`). The answer said the order was not stated. |
| 11 | CORRECT | A plain Error without a `code` fails `FsFailureSchema`, so `canList` rethrows it (`packages/shared/src/fs-failure.ts:43`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q1, Q7, Q11), PARTIAL 5/12 (Q2, Q3, Q8, Q9, Q10), INCORRECT 1/12 (Q5), NOT_IN_KB 2/12 (Q4, Q6), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
