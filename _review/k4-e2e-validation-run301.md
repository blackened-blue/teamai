# K4 end-to-end validation, run 301

Purpose: the round after run 300 (66.7%). Runs 300 and 301 are not a pair, because run 300 is below 80%.

Method: the candidate files were chosen with `random.Random(301).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/kiro-hooks.ts`, `src/roles.ts`, `src/usage-tracker.ts`, `src/openclaw-hooks.ts`, `src/projects.ts`, `src/member-settings-report.ts`, `src/script-commands.ts`, `src/dsh-hooks.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 53_Deep_Branches_Round9.md:124-125 | `kiroTeamHookFile()` returns `<kiro home>/hooks/teamai-team.json`. | Matches `src/kiro-hooks.ts:34-36`. | CORRECT |
| 2 | 1 | 34_Module_Detail_Root_C.md:227 | `isRoleId` checks role ids; the function body is not quoted. | Matches `src/roles.ts:57-59`, which tests `ROLE_ID`. The KB did not state the function body. | PARTIAL |
| 3 | 1 | 34_Module_Detail_Root_C.md:680-686 | Not described. | `extractSkillName` reads the skill field of a tool call and returns a name, a folder, or `null` (`src/usage-tracker.ts:76-100`). The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 4 | 1 | 32_Module_Detail_Root_A.md:864 | `hooks.json` under `<host home>/.teamai/dsh/`. | Matches `src/dsh-hooks.ts:33-35` and `src/locate.ts:1538-1539`. | CORRECT |
| 5 | 2 | none | No caller in the knowledge base. | The caller is `src/skill-use.ts:299`. The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | 34_Module_Detail_Root_C.md:289 | `scriptRun` is called from `src/index.ts:794-795`. | Matches `src/index.ts:794-795`. | CORRECT |
| 7 | 3 | none | Not in the KB. | `isValidSkillName` refuses a slash because `SKILL_NAME_REGEX` allows only letters, digits, `_`, `-`, `:` and `.` (`src/types.ts:2087-2090`). The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 8 | 4 | none | Not in the KB. | `OPENCLAW_A2A_CONTROL_RECORD` is `openclaw-a2a-control.json` (`src/openclaw-hooks.ts:64`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 9 | 5 | none | Not in the KB. | `isDshInstalled` returns whether the DSH tool home exists (`src/dsh-hooks.ts:29-31`), so `false` when it does not. The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 10 | 5 | 33_Module_Detail_Root_B.md:532 | With a missing team file, the throw does not fire; the missing-file, no-team-hooks case is not documented. | `reconcileKiroTeamHooks` removes the team file when no team hooks are declared, a no-op when it is missing (`src/kiro-hooks.ts:65-75`). The KB lacked it and is fixed in 33. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from the KB by static reading. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        3 / 12   (Q1, Q4, Q6)
PARTIAL:        2 / 12   (Q2, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      5 / 12   (Q3, Q5, Q7, Q8, Q9; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (3 + 2) / 12 = 41.7%
```

Fixes made in this run: `34_Module_Detail_Root_C.md` (`extractSkillName`, `isValidSkillName` and its caller), `33_Module_Detail_Root_B.md` (`OPENCLAW_A2A_CONTROL_RECORD`, `reconcileKiroTeamHooks` with no team hooks), `32_Module_Detail_Root_A.md` (`isDshInstalled`).
