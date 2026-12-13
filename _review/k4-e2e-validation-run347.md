# K4 end-to-end validation, run 347

Questions: `_review/k4-questions-run347.md`. The questions were written by a fresh `claude -p` process that had not read the knowledge base, from a seeded sample (`random.Random(347)`, eight files). The answers came from a fresh `claude -p` process limited to Read, Grep and Glob, run in a copy of the knowledge base without `_review/`, taken after the run 346 fixes. Grading read the code in `src/`, the knowledge-base lines each answer cited, and the callers of each named function (grep, non-test files).

## Grades

| Q | Type | Cited KB lines | Grade | Why |
|---|---|---|---|---|
| 1 | 1 | 22_:48; 33_:426, :428 | PARTIAL | The module and the graph write are right. The matching rule (`import-iwiki.ts:309-332`) is not in the KB, and the answer says so. |
| 2 | 1 | 34_:160; 23_:38 | PARTIAL | The failure cases are right. The success return (`resource-namespaces.ts:64-70`) is not in the KB. |
| 3 | 1 | 33_:119, :133 | INCORRECT | Repeats 33_:119: `paths` is "what the delivered blocks list". The code drops foreign paths from `paths` (`git-exclude-delivered.ts:258`). The callers are right. |
| 4 | 1 | 33_:872 | PARTIAL | The purpose and "the fix, or null" are right. The four checks (`openclaw-hooks.ts:613, :615, :618, :621`) are absent. |
| 5 | 2 | 33_:132, :1010 | CORRECT | The module, `pull.ts`, is right. The dry-run call at `pull.ts:4616` is a secondary detail. |
| 6 | 2 | 33_:128, :131-136 | NOT_IN_KB | The KB lists no caller. The code calls it at `doctor-git-exclude.ts:85`. The answer's first word, "None", is wrong about the code. |
| 7 | 3 | 33_:424 | CORRECT | Refusals, trimming and return shapes match `import-iwiki.ts:34-51`. |
| 8 | 4 | 33_:872-876 | PARTIAL | The value (`openclaw-a2a-control.json`, `openclaw-hooks.ts:64`) and the location (`:229-231`) are right. The record format (`:233-249`) is absent. Sensitivity: CORRECT if "what it holds" means the constant's value. |
| 9 | 5 | 33_:422-425 | NOT_IN_KB | The KB does not describe the empty page tree. The code returns `none` at `import-iwiki.ts:124-128`. |
| 10 | 5 | 38_:1240; 51_:75 | NOT_IN_KB | The KB does not describe the `NotInitializedError` path. The code is at `models-cmd.ts:80-82`. |
| 11 | 6 | 10_:239 (cited as unrelated) | NOT_IN_KB | The KB has no `OPENCLAW_MAX_HANDLER_MS`. The code sets 600000 ms (`openclaw-hooks.ts:416, :510`), so it settles part. BOUNDARY_OK on the writer's label. |
| 12 | 6 | 33_:425, :548-549 | BOUNDARY_OK | Neither bytes nor time is in the code or the KB. The code gives five pages per batch (`import-iwiki.ts:54, :57-80`) and the 200-page cap (`:116`). |

Scoreboard:

```
CORRECT:        2 / 12   (Q5, Q7)
PARTIAL:        4 / 12   (Q1, Q2, Q4, Q8)
INCORRECT:      1 / 12   (Q3)
NOT_IN_KB:      4 / 12   (Q6, Q9, Q10, Q11)
BOUNDARY_OK:    1 / 12   (Q12)
E2E accuracy = 3 / 12 = 25.0%
```

Sensitivity: 50.0% (6 / 12) if Q4 and Q8 count as correct (the purpose and the constant's value are right) and Q11 counts as boundary ok (the writer's label). The strict grade above is the record's figure.

Finding: nine answers failed, and all nine are depth gaps. The knowledge base names each function but not its branches, return values, callers or record format. The name check's "0 unnamed" was a bug (its loop ran once over a multi-line list), so the claim below about it is withdrawn. None of the nine failing questions asked about an unnamed export. Q3 repeated a wrong knowledge-base line: `paths` is not "what the delivered blocks list", because the code drops foreign paths (`git-exclude-delivered.ts:258`).

Fixed in this run (after grading):
- `33_Module_Detail_Root_B.md`: `fetch`'s empty page tree (`import-iwiki.ts:107, :124-128, :147-148`, Q9); the `reconcileIwikiWithCodebase` matching and write (`:183-185`, `:253`, `:309-317`, `:323-332`, `:339-354`, Q1); `DeliveredUnion.paths` (`git-exclude-delivered.ts:258, :262`, Q3); the `applyDeliveredGitExclude` dry-run caller (`pull.ts:4616`, Q5); the `reportDeliveredGitExclude` caller (`doctor-git-exclude.ts:85`, Q6); the `teamHookPluginBlocker` checks (`openclaw-hooks.ts:613, :615, :618, :621`, Q4); the A2A record format (`:229-231, :233-249`, Q8); the OpenClaw handler limit and the 10 s earlier end (`:416, :438, :510`, Q11).
- `34_Module_Detail_Root_C.md`: `withStepRoleKnowledge`'s success return (`resource-namespaces.ts:64-70`, Q2).
- `23_Module_Index_Root_C.md`: `withStepRoleKnowledge` in the `resource-namespaces.ts` row (Q2).
- `38_Module_Detail_Providers_Dashboard_Maintenance.md`: `teamContext`'s error path (`models-cmd.ts:72, :80-82`, Q10).

Name coverage (corrected): 20 unnamed exports in the eight files. The first name check reported 0 because its loop ran once over a multi-line list. The 20 are `NamespaceDeclarations`, `isNamespaceDir`, `modelsConfigure`, `modelsRemove`, `modelsRestore`, `syncTeamModelProfiles`, 13 team-push.ts exports and `DeliveryRecorder`. All 20 are named in the run 348 fixes (`33_Module_Detail_Root_B.md`, `34_Module_Detail_Root_C.md`).

Link check: after the fixes, `validate_kb.py` reports "All links valid (887 files checked)".

Writer key notes:
- Q11's key says the code does not settle the limit. The code does set it: `OPENCLAW_MAX_HANDLER_MS = 600000` (`openclaw-hooks.ts:416`), passed as `timeoutMs` for the `PreToolUse` handler (`:510`), with the team-hooks run ending 10 s earlier (`:438`). Only OpenClaw's enforcement lies outside these files. The key is wrong in part, as in run 346 Q12.
- Q3's key is right: `paths` drops a path that is foreign in another live checkout.
- Q5's key adds the dry-run call (`pull.ts:4616`) and a test file. The module answer is right either way.
- Q12's key is right.

Stop rule: a pair is two consecutive fresh sets at or above 80%. Run 347 is 25.0%, so runs 346 and 347 are not a pair. The next pair candidates are runs 348 and 349. Run 348 started after these fixes.
