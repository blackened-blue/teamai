# K4 end-to-end validation, run 318

Purpose: the round after run 317 (66.7%). Runs 317 and 318 are not a pair, because run 317 is below 80%.

Method: the candidate files were chosen with `random.Random(318).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/skill-cmd.ts`, `src/secret-store.ts`, `src/builtin-rules.ts`, `src/member-env.ts`, `src/kiro-hooks.ts`, `src/team-scripts.ts`, `src/local-agent.ts`, `src/dashboard-scope.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 23_Module_Index_Root_C.md:63 | `skillShow` shows the skill card. | Export at `src/skill-cmd.ts:52`. | CORRECT |
| 2 | 1 | 23_Module_Index_Root_C.md:52 | Module named; classification not stated. | `storedEntryKind` returns `kind`, defaulting to `'secret'` (`src/secret-store.ts:39-41`). The answer did not state it; the KB is fixed in 34. | PARTIAL |
| 3 | 1 | none | Not in the KB. | `isDeployedRecallRule` checks the SHA-256 of the content against known deployed recall rule hashes (`src/builtin-rules.ts:197-199`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 4 | 1 | 32_Module_Detail_Root_A.md:630 | Filters by scope; with no config the whole log is returned. | `filterEventsByScope` returns all events when there is no config (`src/dashboard-scope.ts:58`). | CORRECT |
| 5 | 2 | none | Not in the KB. | `teamScriptPrompts` is called from `src/script-commands.ts`. The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | 33_Module_Detail_Root_B.md:536 | `uninstall.ts` gates the built-in Kiro file. | Callers are `uninstall.ts` and `kiro-hooks.ts` (own file). | CORRECT |
| 7 | 3 | none | Not in the KB. | The function checks the SHA-256 against the deployed hashes; empty content is not among them. The KB lacked the rule and is fixed in 32. | NOT_IN_KB |
| 8 | 4 | 40_Module_Detail_Scorers_Resources_Utils.md:816 | `teamai-context`; location not recorded. | `TEAMAI_CONTEXT_RULE_NAME` is at `src/builtin-rules.ts:47`. The answer did not give the location; the KB is fixed in 32. | PARTIAL |
| 9 | 5 | 34_Module_Detail_Root_C.md:301 | Path given; missing-config case not described. | `getTeamSecretsPath` derives the path from the repo identity alone (`src/secret-store.ts:63-68`). The KB is fixed in 34. | PARTIAL |
| 10 | 5 | 53_Deep_Branches_Round9.md:137 | Not stated. | `buildKiroHooks()` returns the built-in Kiro hooks JSON regardless of team hooks (`src/kiro-hooks.ts:78-82`). The KB is fixed in 33. | NOT_IN_KB |
| 11 | 6 | README.md:93-94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:535 | Cannot be proven on both OSes. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        3 / 12   (Q1, Q4, Q6)
PARTIAL:        3 / 12   (Q2, Q8, Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      4 / 12   (Q3, Q5, Q7, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (3 + 3) / 12 = 50.0%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`TEAMAI_CONTEXT_RULE_NAME`, `isDeployedRecallRule`), `33_Module_Detail_Root_B.md` (`buildKiroHooks`), `34_Module_Detail_Root_C.md` (`storedEntryKind`, `getTeamSecretsPath`, `teamScriptPrompts` caller).
