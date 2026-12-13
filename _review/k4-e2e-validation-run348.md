# K4 end-to-end validation, run 348

Questions: `_review/k4-questions-run348.md`. The questions were written by a fresh `claude -p` process that had not read the knowledge base, from a seeded sample (`random.Random(348)`, eight files). The answers came from a fresh `claude -p` process limited to Read, Grep and Glob, run in a copy of the knowledge base without `_review/`, taken after the run 347 fixes. Grading read the code in `src/`, the knowledge-base lines each answer cited, and the callers of each named function (grep, non-test files).

## Grades

| Q | Type | Cited KB lines | Grade | Why |
|---|---|---|---|---|
| 1 | 1 | 22_:40; 10_:57, :194 | INCORRECT | The module and the mode-based flow are right, but the answer repeats two wrong KB lines. `createDispatcher` does not validate stdin: `dispatch` never parses it, and the callers do (`src/hook-dispatch-cli.ts:381`). It does not detach background rows either: the detached child is started outside it (`src/hook-dispatch-cli.ts:43-75`, `src/hook-fast-path.ts:372`). The branch detail is in `62_Deep_Branches_Round18.md:58-88`, which the answer did not cite. |
| 2 | 1 | 21_:89; 32_:1042 | PARTIAL | The purpose is right ("such as missing secrets"). Missing: the four kinds, the empty results (`src/env-advisories.ts:46`, `:50`) and the no-declarations case (`:54`). |
| 3 | 1 | 22_:75; 33_:742 | PARTIAL | The purpose is right. Missing: the marker rule (`src/env-sh-exports.ts:76`), the `env.sh` export rules (`src/member-env.ts:98-101`) and the declared-secret rule (`:103`). |
| 4 | 1 | 21_:81; 32_:922 | PARTIAL | The purpose is right ("kept out of git as `sharing.gitExclude` says"). Missing: the checks (`src/doctor-git-exclude.ts:186-235`) and the empty result with no project scope (`:166`). |
| 5 | 2 | 32_:428 | CORRECT | `pull.ts:5184` and `:5186` match, and the answer names no other caller. |
| 6 | 2 | 33_:455; 20_:395 | CORRECT | `import.ts:5` and `:110` match. |
| 7 | 3 | 32_:773, :778 | PARTIAL | The refusals are right. The allowed return, `path.resolve(packageDir, entry)` (`src/default-drivers.ts:53`), is missing; the answer says the KB lacks it. |
| 8 | 4 | 33_:304; 75_:151 | CORRECT | The value `10_000` (`src/hook-dispatch.ts:74`) and the whole-reply drop match the constant's comment. |
| 9 | 5 | none | NOT_IN_KB | `reloadToolHomesHistory` had zero KB mentions, so this is a name gap as well as a depth gap. The `{}` return for a missing file is `src/tool-home.ts:491-493`. |
| 10 | 5 | 33_:303; 62_:88 | CORRECT | `mergeHookOutputs` returns `outputs[0]` (`src/hook-dispatch.ts:153`). |
| 11 | 6 | none | BOUNDARY_OK | The code has no timing; the answer gives no number. |
| 12 | 6 | none | BOUNDARY_OK | The code has no timing and no size limit; the answer gives no number. |

Scoreboard:

```
CORRECT:        4 / 12   (Q5, Q6, Q8, Q10)
PARTIAL:        4 / 12   (Q2, Q3, Q4, Q7)
INCORRECT:      1 / 12   (Q1)
NOT_IN_KB:      1 / 12   (Q9)
BOUNDARY_OK:    2 / 12   (Q11, Q12)
E2E accuracy = 6 / 12 = 50.0%
```

Sensitivity: 75.0% (9 / 12) if Q2, Q3 and Q4 count as correct, since each states the purpose correctly and nothing it says is false. The strict grade above is the record's figure.

Finding: six answers failed. Q1 is INCORRECT, not PARTIAL, because it repeated two KB lines that put stdin validation and detaching in the wrong place. Those two KB lines (`22_Module_Index_Root_B.md:40`, `10_Hooks_Design.md:194`) are corrected. Q1 also shows a retrieval miss: the depth needed was in `62_Deep_Branches_Round18.md`, which the answer did not cite. Q2, Q3, Q4 and Q7 are depth gaps: the branches, empty results and return values were not in the KB. Q9 is both a name gap (the function had no KB mention) and a depth gap.

Name coverage was wrong in runs 347 and 348. The name check passed "0 unnamed" because its loop ran once over a multi-line list instead of once per name. The line-by-line check finds 27 unnamed exports in this round's eight files (hook-dispatch.ts 3, tool-home.ts 19, doctor-git-exclude.ts 2, env-advisories.ts 1, coauthor-reconcile.ts 2). Run 347's eight files had 20 (see the correction in that record). All 47 are named now.

Fixed in this run (after grading):
- `22_Module_Index_Root_B.md:40`: the hook-dispatch.ts row no longer says the dispatcher validates stdin; the callers do (Q1).
- `10_Hooks_Design.md:194`: step 8 says background rows run in a detached child started outside `createDispatcher` (Q1).
- `33_Module_Detail_Root_B.md`: the hook-dispatch.ts section (the branch pointer to `62_` and `75_`, and `DispatchMode`, `DispatchError`, `DispatcherConfig`); the member-env.ts lookup rules (Q3); `DeliveryRecorder`; the four `models-cmd.ts` functions.
- `32_Module_Detail_Root_A.md`: `CoAuthorChange` and `CoAuthorReconcileResult`; the `teamaiBin` allowed return and `packageDir` default (Q7); the doctor-git-exclude.ts check branches and empty results (Q4), with `localAgentGitExcludeNotes` and `deliveredGitExcludeNotes`; the env-advisories.ts kinds, empty results and branches (Q2), with `EnvAdvisory`.
- `34_Module_Detail_Root_C.md`: `NamespaceDeclarations` and `isNamespaceDir`; the 13 team-push.ts names; the 19 tool-home.ts names, with `reloadToolHomesHistory` returning `{}` for a missing or unreadable file (Q9).
- Run 347's 20 unnamed exports are named in the same sections.
- `validate_kb.py`: "All links valid (888 files checked)" after the fixes.

Writer key notes:
- Q1: the key's flow is right. Its sources do not include the validate and detach claims that the answer repeated, so the answer's extra claims are wrong by the code, not by the key.
- Q3: the key's rules are right. Its marker rule is `markedAsExported`, which the KB did not describe.
- Q7: the key is right. The key does not mention the `packageDir` parameter, which the KB lists as a second signature.
- Q9: the key is right.
- Q11, Q12: the key says the code does not settle the timing. Right.
- Q12's last source in the key is cut off (`tool-home.ts:5`). The rest of the key is intact.

Stop rule: a pair is two consecutive fresh sets at or above 80%. Run 348 is 50.0% (strict), so runs 347 and 348 are not a pair. The next pair candidates are runs 349 and 350. Run 349 starts after these fixes.
