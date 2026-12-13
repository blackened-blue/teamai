# K4 E2E validation, run 139

Source question set: `_review/k4-questions-run139.md` (12 questions).
Method: knowledge base only. Start point `README.md`, then the routed documents: `10_Hooks_Design.md`, `02_Default_Resources_Design.md`, `07_Resource_Sync_Design.md`, `01_Shared_Utilities_Design.md`, `17_CLI_Behaviour_Sync_and_Setup.md`, `14_Uncovered_Modules_Design.md`, `15_Additional_Modules_Design.md`, and the module detail pages `32`, `33` and `40` (by module name, per the README file-level routing). No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (leave as 'not checked') | Result (leave as 'pending') |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `10_Hooks_Design.md` (Business rules BR-10, CF-09; Sub-modules table, `src/resources/hooks.ts` row); `40_Module_Detail_Scorers_Resources_Utils.md` § src/resources/hooks.ts (`parseHooksFile` :91-103) | Declined in part: the KB does not name `readBuiltinDisabledListing`. It records only that the builtin override reads `disabled` and per-hook `timeout`, and that zod drops other keys (BR-10). It gives no answer for a schema failure; `parseHooksFile` returns `ok: false` for a whole-file parse error, not for the builtin list. | not checked | pending |
| 2 | 1 (component responsibility) | `40_Module_Detail_Scorers_Resources_Utils.md` § src/utils/yaml.ts (`mergeTeamConfig` :6-58); § src/utils/git.ts (`prepareExplicitBranch` :1442, `MERGED_SHARED_FILES` :1337); `33_Module_Detail_Root_B.md` (`pushCore`, push.ts:1890) | Partial: `mergeTeamConfig` is described as a three-way merge of top-level keys that throws on conflict, and no file write is listed for it. The KB does not say which function writes the merged text, and records no write directory for it. | not checked | pending |
| 3 | 1 (component responsibility) | `40_Module_Detail_Scorers_Resources_Utils.md` § src/resources/hooks.ts (`deliverHookFolders` :536-542, `pruneHookFolders` :549-556); `10_Hooks_Design.md` Flow C steps 2-3 | `pruneHookFolders` removes the folders no longer declared (:554). It keeps any folder named by an installed entry (:552). `deliverHookFolders` syncs with `prune: false` (:540). | not checked | pending |
| 4 | 2 (call relationships) | `10_Hooks_Design.md` Flow C (steps 2 and 3); `14_Uncovered_Modules_Design.md` § 5 (`reconcileTeamHooksForConfig` at hooks.ts:5275, dry-run return at :5341-5342) | Declined: the KB gives the call order (deliver, then prune) but not what happens when `deliverHookFolders` throws. It names no decision variable inside `reconcileTeamHooksForConfig`. | not checked | pending |
| 5 | 2 (call relationships) | `40_Module_Detail_Scorers_Resources_Utils.md` § src/utils/git.ts (`prepareExplicitBranch` :1347-1461, merge at :1442; `carryWorkingTree` :1475-1536); `33_Module_Detail_Root_B.md` (`push` :1266-1456, `pushCore` :1704-1790) | Premise not confirmed: the KB records the `mergeTeamConfig` call in `src/utils/git.ts` `prepareExplicitBranch` (explicit-branch path), not in `src/push.ts` self mode. It says `carryWorkingTree` copies changed paths to a temp dir and then resets the tree, but does not tie that to a self-mode merge before `pushCore`. | not checked | pending |
| 6 | 3 (allowed or refused) | `02_Default_Resources_Design.md` (Layers table, line 63; Replacement, line 191); `07_Resource_Sync_Design.md` (Flow line 29; Namespace rule, line 60); `40_Module_Detail_Scorers_Resources_Utils.md` § src/resources/inherited-folders.ts (`merge` :42) | Partial, and the sources conflict: 07 says an active-namespace item replaces the teamai default as a whole, while 02 says a team hooks folder inherits the files it leaves out. Whether `team-a` is an active namespace is not recorded (`isActiveNamespace`, namespace-resolver.ts:33, is listed but not described). | not checked | pending |
| 7 | 3 (allowed or refused) | `10_Hooks_Design.md` Data Model (`TeamHookSchema`, `command` is a string); `15_Additional_Modules_Design.md` (`PATH_VARIABLES` names `TEAMAI_HOOK_DIR`, line 138); `40_Module_Detail_Scorers_Resources_Utils.md` § src/resources/delivered-folders.ts (`PATH_VARIABLES` :44-49) | Partial: the schema accepts any string as `command`, and the KB records no refusal for it, so it is parsed and reconciled as a root team hook. `TEAMAI_HOOK_DIR` is documented as the path variable for hook folders. The KB does not record where the code says such a hook should be defined. | not checked | pending |
| 8 | 4 (where data is stored) | `32_Module_Detail_Root_A.md` § bootstrap (line 212: `state.json` in the scope's data home, `types.ts:4014-4016`; `loadStateForScope` and `saveStateForScope`, `config.ts:1035-1050`); `17_CLI_Behaviour_Sync_and_Setup.md` § 1.6 (line 107: `getDataHome`, `types.ts:3876-3882`, a config's `dataHome` wins); `01_Shared_Utilities_Design.md` (partition, line 80 and 98: `~/.teamai/projects/<slug>`) | Partial: `saveStateForScope` writes `state.json` into the scope's data home (`config.ts:1035-1050`). The KB does not say which data home a project scope with no `dataHome` resolves to; the partition path is documented, but the fallback link is not. `saveState` is not in the KB. | not checked | pending |
| 9 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md` § 1.6 (line 106: new installs write the partition instead of the legacy config, `config.ts:996-1003`) and § 2.5 (line 211); `33_Module_Detail_Root_B.md` (init Step 6, line 430) | Declined: the KB confirms that `saveLocalConfigForScope` writes the project config (`config.ts:996`) but records no second file for a partition `dataHome`. The `.gitignore` in project scope comes from init (`init.ts:2960`), not from this function. | not checked | pending |
| 10 | 5 (error or failure) | `40_Module_Detail_Scorers_Resources_Utils.md` § src/utils/yaml.ts (`mergeTeamConfig` :6-58; conflict rule :35-37, error at :50) | Answer: a key changed on both sides to different values is a conflict, so base `a: 1`, pending `a: 2`, destination `a: 3` throws, with a message containing `Conflicting keys`. The exact full message text is not recorded in the KB. | not checked | pending |
| 11 | 5 (error or failure) | `40_Module_Detail_Scorers_Resources_Utils.md` § src/resources/hooks.ts (`parseHooksFile` :91-103, parse error at :102); `10_Hooks_Design.md` BR-10 | Declined for the two readers: the KB records that `parseHooksFile` returns `{ ok: false, reason: "<path> does not parse: ..." }` on a parse error (:102). It names neither `readBuiltinDisabledListing` nor `readBuiltinOverride`, so their return values are not recorded. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` § Cognitive boundary declaration, "Explicitly not covered" table (performance, load and latency figures; runtime behaviour not verified by running the CLI) | Declined: the README states that the KB has no performance, load or latency figures, and that benchmarks are described, not measured. No timing for `mergeTeamConfig` is recorded. | not checked | pending |

## KB gaps

- **Function names not in the KB:** `readBuiltinDisabledListing`, `readBuiltinOverride` (Q1, Q11), `saveState` (Q8). The routed documents name `parseHooksFile`, `BuiltinOverrideSchema` and `saveStateForScope`, but not these.
- **Error ordering in hook reconcile:** the KB does not say whether `pruneHookFolders` runs after a `deliverHookFolders` throw, or which variable decides it (Q4).
- **Where the self-mode `teamai.yaml` merge happens:** the KB records the `mergeTeamConfig` call only in `src/utils/git.ts` `prepareExplicitBranch` (:1442). It records no `mergeTeamConfig` call in `src/push.ts` (Q5). The owner of the merged-text write is also not recorded (Q2).
- **Exact error text:** the full `Conflicting keys` message is not quoted (Q10).
- **Namespace hook delivery:** `02_Default_Resources_Design.md` (line 191) and `07_Resource_Sync_Design.md` (line 29) disagree on whether a team hook folder replaces or inherits the default. The KB does not resolve this, and does not say whether `team-a` is an active namespace (Q6).
- **Root `hooks/hooks.yaml` command guidance:** no statement on where a hook that uses `${TEAMAI_HOOK_DIR}` should be defined, and no refusal rule for root-level commands (Q7).
- **Default data home for project scope:** the KB does not state the fallback when `dataHome` is unset (Q8).
- **Second file from `saveLocalConfigForScope`:** not recorded (Q9).
- **Performance figures:** outside the KB by design (Q12).
- **Baseline freshness:** every answer above is from the baseline `56fabd9e`. Code verification was not run, per the file's `not checked` column.

## Code verification (run 139, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. `readBuiltinDisabledListing` exists in `src/hooks.ts` and `src/hook-handlers.ts`, which the KB does not name. |
| 2 | PARTIAL | `mergeTeamConfig` is a merge with no file write (`src/utils/yaml.ts:6`). The function that writes the merged text was declined. |
| 3 | CORRECT | `pruneHookFolders` keeps the destinations it delivers and the folders named by installed entries (`src/resources/hooks.ts:549-554`). |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | The answer said the KB records no `mergeTeamConfig` call in `src/push.ts`. The code does call it there (`src/push.ts:1405` and `:1871`), so the premise was true, and the KB gap was flagged rather than answered. |
| 6 | PARTIAL | The conflicting sources were named. The answer declined to resolve them. |
| 7 | PARTIAL | `command` is a string in the schema, and `TEAMAI_HOOK_DIR` is documented. The definition location was not given. |
| 8 | PARTIAL | `state.json` in the scope's data home is right. The fallback for a project scope without `dataHome` was declined. |
| 9 | NOT_IN_KB | Declined. |
| 10 | CORRECT | The conflict throws `Conflicting keys: <keys>.` (`src/utils/yaml.ts:50`), which matches the answer's `Conflicting keys` wording. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q3, Q10), PARTIAL 4/12 (Q2, Q6, Q7, Q8), INCORRECT 0/12, NOT_IN_KB 5/12 (Q1, Q4, Q5, Q9, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
