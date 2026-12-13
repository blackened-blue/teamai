# K4 end-to-end validation, run 317

Purpose: the round after run 316 (50.0%). Runs 316 and 317 are not a pair, because run 316 is below 80%.

Method: the candidate files were chosen with `random.Random(317).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/members.ts`, `src/api-key.ts`, `src/skill-content.ts`, `src/team-scripts.ts`, `src/install-prefix.ts`, `src/agy-hooks.ts`, `src/digest.ts`, `src/env-commands.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:708-711 | `memberReadRoots` returns the primary root, then the team repo when it differs. | Matches `src/members.ts:35-39`. | CORRECT |
| 2 | 1 | 32_Module_Detail_Root_A.md:176-178 | `resolveApiKey` returns null when no key is found. | Matches `src/api-key.ts:30-40`. | CORRECT |
| 3 | 1 | 18_CLI_Behaviour_Machine_and_Hooks.md:153 | Gives 15 s but not the constant name or its module. | `POST_DEPLOY_BUDGET_SEC = 15` at `src/team-scripts.ts:36`. The answer did not name the module; the KB is fixed in 34. | PARTIAL |
| 4 | 1 | 33_Module_Detail_Root_B.md:494 | `isVoltaPackageImage` checks for the Volta packages path, case-folded on Windows only. | Matches `src/install-prefix.ts:50-56`. | CORRECT |
| 5 | 2 | none | Not in the KB. | `isTeamScriptEvent` is called from `src/script-commands.ts`. The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | 32_Module_Detail_Root_A.md:751 | No caller outside `digest.ts` recorded. | `summarizeInterventions` is called only from `digest.ts`. The answer was right; the KB is fixed in 32. | CORRECT |
| 7 | 3 | 18_CLI_Behaviour_Machine_and_Hooks.md:140 | Does not say the function checks the list. | `isTeamScriptEvent` checks membership in `TEAM_SCRIPT_EVENTS`, which includes `postDeploy` (`src/team-scripts.ts:44-46`). The answer did not conclude; the KB is fixed in 34. | PARTIAL |
| 8 | 4 | 32_Module_Detail_Root_A.md:162 | `agyHookFile` returns `hooks.json` in the adapter dir. | Matches `src/agy-hooks.ts:13-15`. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:710 | Missing-file case not recorded. | `getMemberConfig` returns null when the file is missing (`src/members.ts:13-17`). The KB is fixed in 33. | NOT_IN_KB |
| 10 | 5 | 33_Module_Detail_Root_B.md:491 | `prefixFromEntryPath` returns null with no `node_modules` segment; no known-prefix check recorded. | Matches `src/install-prefix.ts:17-21`. The answer did not state the full result for paths outside a known prefix. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:179 | Cannot be proven on both OSes. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q4, Q6, Q8)
PARTIAL:        3 / 12   (Q3, Q7, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q5, Q9; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 3) / 12 = 66.7%
```

Fixes made in this run: `34_Module_Detail_Root_C.md` (`POST_DEPLOY_BUDGET_SEC`, `isTeamScriptEvent`), `32_Module_Detail_Root_A.md` (`summarizeInterventions` callers), `33_Module_Detail_Root_B.md` (`getMemberConfig` missing file).
