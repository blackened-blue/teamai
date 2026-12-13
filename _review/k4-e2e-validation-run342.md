# K4 end-to-end validation, run 342

Purpose: a fresh set after the run 341 fixes. Run 342 is 83.3% on the strict grade, at or above 80%. Run 341 (66.7%) came before it, so there is no completed pair yet. Run 343 started after the run 342 fixes; a pair needs run 343 at or above 80%. The pair candidates are runs 342 and 343.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run342.md`). The population (216 files) and the sample were checked with `random.Random(342).sample(files, 8)`, which matches the file list in the writer prompt. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/` and was taken at the start of the run. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: as in runs 325 to 341. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, including a false claim taken from a wrong knowledge-base line. A correct answer that leaves out secondary branches or a secondary detail is not marked down. A question with two cases is PARTIAL when the answer settles one case and says the knowledge base is silent on the other.

Chosen files: `src/codebuddy-team-hooks.ts`, `src/doctor-delivery.ts`, `src/recall-quality.ts`, `src/cli-int.ts`, `src/claude-hook-host.ts`, `src/namespaced-entries.ts`, `src/team-scripts.ts`, `src/code-knowledge-recall.ts`. Six of the eight produced questions; `doctor-delivery.ts` and `namespaced-entries.ts` did not.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:57; 32_Module_Detail_Root_A.md:523, :527, :529 | `runCodebuddyTeamHook` does nothing and returns 0 "outside the selected project or its child scopes", and inside them it forwards stdout, stderr and the exit status. | `codebuddy-team-hooks.ts:167` returns 0 when the cwd is outside the gate root or inside a child scope; output is forwarded only otherwise (`:181-193`). KB line 523 was ambiguous about child scopes, and the answer read them as forwarding. | INCORRECT |
| 2 | 1 | 23_Module_Index_Root_C.md:34; 34_Module_Detail_Root_C.md:107, :109, :110, :111, :133 | `recordRecallQuality` records one recall's outcome in the session's recall cache, is best-effort and does not throw. Its listed caller is `src/recall.ts:1535`, and it is skipped when `TEAMAI_RECALL_DISABLED=1` or `--dry-run` is set. | `recall-quality.ts:114-143` (grading pass); the caller's skip check is at `recall.ts:1533-1535`. The answer matches the code and the KB lines it cites. | CORRECT |
| 3 | 1 | 21_Module_Index_Root_A.md:44; 32_Module_Detail_Root_A.md:356, :363, :366 | `claudeHookOtherHostSkip` returns the skip prefix; without PowerShell and without a Copilot event it returns `CURSOR_HOOK_SKIP` alone. `hooks.ts` imports, re-exports and calls it at `:1250`. | `claude-hook-host.ts:161`, `:168-169` (the `CURSOR_HOOK_SKIP` return); `hooks.ts:1250` (call). | CORRECT |
| 4 | 1 | 21_Module_Index_Root_A.md:50; 32_Module_Detail_Root_A.md:427, :435; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:204 | `queryCodeKnowledge` does BM25 recall with a graph-neighbour boost, returns `[]` when no wiki page loads, and `recall.ts` passes `--depth` through. | `code-knowledge-recall.ts:637-645` (grading pass). | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:111 | `contribute-check.ts` at `:438` is the only caller. | `contribute-check.ts:9` (import), `:438` (call); `recall-quality.ts:151` (definition). Test files also call it and are not counted. | CORRECT |
| 6 | 2 | 32_Module_Detail_Root_A.md:363, :365; 10_Hooks_Design.md:191 | `hook-dispatch-cli.ts`, with the only listed call at `:494`. | `hook-dispatch-cli.ts:32` (import), `:40` (re-export), `:494` and `:606` (calls). The module is right; the KB did not list `:606` (fixed). The question asks only for the module. | CORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:372, :373; 21_Module_Index_Root_A.md:45; 12_Dashboard_Design.md:183 | `parseIntOption` refuses non-digit strings, NaN, fractions, values outside `[min, max]` and unsafe integers, and throws `<name> must be ...`. It does not give the return value for `' 8080 '`. | `cli-int.ts:7-15`: the code returns `8080` for `' 8080 '` with min 1 and max 65535 (`:8`, `:15`). The KB was silent on the return value (fixed). | PARTIAL |
| 8 | 4 | 32_Module_Detail_Root_A.md:431 | `RELATION_WEIGHT` in `code-knowledge-recall.ts`, holding `DEPENDS_ON` 3, `REFERENCES` 2, `MAPS_TO` 2 and `CONTAINS` 1. | `code-knowledge-recall.ts:55` (the Map). | CORRECT |
| 9 | 5 | 32_Module_Detail_Root_A.md:524 | `decodeCodebuddyProjectGate` returns `null` both for invalid JSON and for JSON that fails the schema. | `codebuddy-team-hooks.ts:17` (schema), `:27-35` (decode). | CORRECT |
| 10 | 5 | 34_Module_Detail_Root_C.md:582; 18_CLI_Behaviour_Machine_and_Hooks.md:149; 17_CLI_Behaviour_Sync_and_Setup.md:367; 33_Module_Detail_Root_B.md:915 | `runTeamScript` returns status `absent`, not an error, for a declared script file that does not exist. The answer notes that pull uses `runDeclaredPostPull` for `postPull`. | `team-scripts.ts:111-119` (absent result), `:216-224` (`resolveScript` absent path). The answer's "absent" is right and it states its basis. | CORRECT |
| 11 | 6 | 20_CLI_Behaviour_Knowledge_and_Dashboard.md:204; 15_Additional_Modules_Design.md:95, :96 | No timing in the knowledge base; the performance part is marked "Not verified". | `code-knowledge-recall.ts:685` (token budget) and `:708-710`; the code has no timing. | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:521, :522; 81_Deep_Branches_Round37.md:41, :42 | The KB says the gate is one shell-safe base64url argument and does not name the shell for CodeBuddy; the answer declines to say whether the argument arrives unchanged. | `codebuddy-team-hooks.ts:4-5` (IDE through cmd.exe, CLI through Git Bash), `:21` (base64url). The code does not show how cmd.exe passes the argument on. The answer's claim is limited to what the KB says. | BOUNDARY_OK |

```
CORRECT:        8 / 12   (Q2, Q3, Q4, Q5, Q6, Q8, Q9, Q10)
PARTIAL:        1 / 12   (Q7)
INCORRECT:      1 / 12   (Q1)
NOT_IN_KB:      0 / 12
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (8 + 2) / 12 = 83.3%
```

Sensitivity: Q6 is CORRECT under the rule, since the question asks for the module and the answer names it. The answer lists one of the two call sites. Read strictly (both call sites required), it is PARTIAL and the score is 75.0%. Q12 is BOUNDARY_OK: the file header names cmd.exe for the IDE, which is a statement about the IDE's shell, not evidence of how the argument is handled, so the answer's refusal to settle it stands.

Finding: two answers failed. Q1 is INCORRECT. `32_Module_Detail_Root_A.md:523` said the hook "does nothing and returns 0 outside the selected project or its child scopes", which does not say clearly that a child scope returns 0. The code returns 0 for a child scope too (`codebuddy-team-hooks.ts:167`), and the answer read the line as forwarding inside child scopes. Q7 is PARTIAL: the refusal rules are right, but the knowledge base gave no return value for `parseIntOption`, so the answer could not say what `' 8080 '` returns.

Writer key: no errors found on re-reading (see `_review/k4-questions-run342.md`). The key's Q1 is correct that a child scope returns 0.

Fixes made in this run (after grading; run 343 started after them, so its answering copy includes them):
- `32_Module_Detail_Root_A.md`, codebuddy-team-hooks Run line (:523): the child-scope return is stated, and the return of 1 on timeout (Q1). A Shells note gives the base64url argument alphabet and the cmd.exe and Git Bash split in the file header (Q12 boundary).
- `32_Module_Detail_Root_A.md`, cli-int Parse line (:372): `parseIntOption` returns the `Number` value, with the `' 8080 '` example (Q7).
- `32_Module_Detail_Root_A.md`, claudeHookRunsInAnotherHost callers (:365): the second call at `hook-dispatch-cli.ts:606` (Q6).
- Name coverage: the 59 unnamed exports of the eight files were named in `32_Module_Detail_Root_A.md` (claude-hook-host, code-knowledge-recall and doctor-delivery sections), `33_Module_Detail_Root_B.md` (namespaced-entries section) and `34_Module_Detail_Root_C.md` (team-scripts section).

Name coverage: the eight files have 98 exports. Before this round 59 had no knowledge-base mention (`doctor-delivery.ts` 24, `namespaced-entries.ts` 25, `claude-hook-host.ts` 4, `team-scripts.ts` 4, `code-knowledge-recall.ts` 2). After the fixes all 98 are named (grep check, 0 unnamed).

Link check (`validate_kb.py`): All links valid (876 files checked) after the run 342 fixes. The overall score of 60/100 is unchanged; it comes from search-anchor and README index coverage, which this round did not touch.

Stop rule: run 342 is 83.3% on the strict grade (10 of 12 pass), at or above 80%. Run 341 (66.7%) came before it, so there is no completed pair yet. Run 343 started after these fixes; a pair needs run 343 at or above 80%. The pair candidates are runs 342 and 343.
