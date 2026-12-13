# K4 end-to-end validation, run 314

Purpose: the round after run 313 (58.3%). Runs 313 and 314 are not a pair, because run 313 is below 80%.

Method: the candidate files were chosen with `random.Random(314).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/digest-failures.ts`, `src/member-env.ts`, `src/codebase-wiki-lint.ts`, `src/deep-enrich.ts`, `src/agent-observation.ts`, `src/save-session.ts`, `src/roles.ts`, `src/git-hook.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:456-460 | `formatWikiLintReport` formats the team wiki lint report. | Export at `src/codebase-wiki-lint.ts:247`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:689-690 | Data-home parameters not recorded. | `memberEnvironmentWithoutScope(dataHomes)` builds over the given homes with an empty scope (`src/member-env.ts:67-68`). The answer did not state the parameter; the KB is fixed in 33. | PARTIAL |
| 3 | 1 | 33_Module_Detail_Root_B.md:190 | Returns the shell line that prepends `$HOME/<TEAMAI_BIN_DIR>` and runs `hook-dispatch`. | Matches `src/git-hook.ts:52-54`. The KB line said "returns a function", which conflicted; fixed to "shell line" in 33. | CORRECT |
| 4 | 1 | 34_Module_Detail_Root_C.md:227-228 | `isRoleId` checks role ids; body not recorded. | `isRoleId(value)` tests `ROLE_ID` (`src/roles.ts:57-59`). The answer did not state the body; the KB is fixed in 34. | PARTIAL |
| 5 | 2 | 21_Module_Index_Root_A.md:55 | No other module calls it. | `formatResourceGraphLine` is also called from `src/codebase-cmd.ts`. The answer was wrong; the KB is fixed in 32. | INCORRECT |
| 6 | 2 | none | Not in the KB; nearest is the guard line. | `guardedGitHookLine` has no caller outside `git-hook.ts`. The KB lacked the function and is fixed in 33. | NOT_IN_KB |
| 7 | 3 | 32_Module_Detail_Root_A.md:105 | Yes; both fields optional; no refinement recorded. | Matches `src/agent-observation.ts:51`; no refinement. | CORRECT |
| 8 | 4 | none | `GIT_HOOK_TOOL` not in the KB; the line passes `--tool git`. | `GIT_HOOK_TOOL = 'git'` (`src/git-hook.ts:40`). The KB lacked the constant and is fixed in 33. | NOT_IN_KB |
| 9 | 5 | 34_Module_Detail_Root_C.md:242 | With `--push` the push is refused; local log kept; exit code and message not recorded. | The branch logs the error, prints "The local log was still saved.", and sets exit code 1 (`src/save-session.ts:146-152`). The KB is fixed in 34. | PARTIAL |
| 10 | 5 | 33_Module_Detail_Root_B.md:689 | Not recorded for an undefined key. | The lookup returns undefined for an undefined key (`src/member-env.ts:88-92`). The KB is fixed in 33. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:190 | Cannot be proven: not run on both OSes. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        3 / 12   (Q1, Q3, Q7)
PARTIAL:        3 / 12   (Q2, Q4, Q9)
INCORRECT:      1 / 12   (Q5)
NOT_IN_KB:      3 / 12   (Q6, Q8, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (3 + 3) / 12 = 50.0%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`formatResourceGraphLine` caller), `33_Module_Detail_Root_B.md` (`gitHookCommand` wording, `GIT_HOOK_TOOL`, `guardedGitHookLine`, `memberEnvironmentWithoutScope`, undefined-key lookup), `34_Module_Detail_Root_C.md` (`isRoleId`, `save-session` read-only branch).
Caveat: grade for Q1 covers the export and location only.
