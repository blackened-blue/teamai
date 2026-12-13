# K4 end-to-end validation, run 297

Purpose: the round after run 296 (66.7%). Runs 296 and 297 are not a pair, because run 296 is below 80%.

Method: the candidate files were chosen with `random.Random(297).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/plugin-lifecycle.ts`, `src/import-repo.ts`, `src/team-ref.ts`, `src/known-agents.ts`, `src/builtin-agents.ts`, `src/skill-recommend.ts`, `src/hook-fast-path.ts`, `src/workspace-children.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:834 | `commandFingerprint` fingerprints the plugin's command; the KB does not say which inputs it covers. | SHA-256 of `installCmd`, `updateCmd`, `runCmd` (`src/plugin-lifecycle.ts:95-100`). The KB lacked this and is fixed in 33. | PARTIAL |
| 2 | 1 | 33_Module_Detail_Root_B.md:435, :439 | `<provider>__<owner>__<repo>`, with `/` in the owner replaced; throws `Unsupported repo URL` otherwise. | Matches `src/import-repo.ts:210-218` and `src/utils/repo-cache.ts:66-70`. | CORRECT |
| 3 | 1 | 34_Module_Detail_Root_C.md:545 | Tells the member the pinned ref and commit, and how to follow the default branch again. | Matches `src/team-ref.ts:33-35`. | CORRECT |
| 4 | 1 | 33_Module_Detail_Root_B.md:538 | `[]` for empty input and duplicates dropped; the KB does not state the single-name result. | Splits on commas, trims, and dedupes (`src/known-agents.ts:38-50`), so a single name is returned as one entry. The KB lacks this. | PARTIAL |
| 5 | 2 | 02_Default_Resources_Design.md:136 | Only `deployBuiltinAgents` in the same file; no other module named. | `shippedAgentRender` is called by `src/resources/agents.ts:482` and `:2466`. The KB was wrong and is fixed in 32. | INCORRECT (KB defect) |
| 6 | 2 | 34_Module_Detail_Root_C.md:794 | Lists `status.ts`, `namespaced-entries.ts` and others as importers. | `status.ts` and `namespaced-entries.ts` do not reference it. The real callers are 17 modules. The KB was incomplete and is fixed in 34. | INCORRECT (KB defect) |
| 7 | 3 | 34_Module_Detail_Root_C.md:544 | Yes; self mode is blocked with "does not apply in self mode". | Matches `src/team-ref.ts:26`. | CORRECT |
| 8 | 4 | 10_Hooks_Design.md:216 | Holds `TEAMAI_HOOK_LOGIN`; the KB does not say which file defines it. | Defined at `src/hook-fast-path.ts:50`. The name is right; the location was not stated. | PARTIAL |
| 9 | 5 | 34_Module_Detail_Root_C.md:868 | Throws `TeamRefError` with the branch list. | Matches `src/team-ref.ts:37-44`. | CORRECT |
| 10 | 5 | 34_Module_Detail_Root_C.md:471 | Not documented. | `getRecommendations` returns `[]` when `teamStats` is empty (`src/skill-recommend.ts:55`). The KB lacked this and is fixed in 34. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:834 | Cannot be proven from the KB; no Windows result. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q2, Q3, Q7, Q9)
PARTIAL:        3 / 12   (Q1, Q4, Q8)
INCORRECT:      2 / 12   (Q5, Q6; KB defects, fixed)
NOT_IN_KB:      1 / 12   (Q10; KB gap, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (4 + 3) / 12 = 58.3%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (callers of `shippedAgentRender`), `33_Module_Detail_Root_B.md` (inputs of `commandFingerprint`), `34_Module_Detail_Root_C.md` (callers of `readWorkspaceChildren`, empty result of `getRecommendations`).
