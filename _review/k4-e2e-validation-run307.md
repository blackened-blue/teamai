# K4 end-to-end validation, run 307

Purpose: the round after run 306 (66.7%). Runs 306 and 307 are not a pair, because run 306 is below 80%.

Method: the candidate files were chosen with `random.Random(307).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/score-commands.ts`, `src/package-info.ts`, `src/graph-aggregate.ts`, `src/tool-home-record.ts`, `src/shared-instruction-source.ts`, `src/global-options.ts`, `src/pid-monitor.ts`, `src/namespaced-entries.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 23_Module_Index_Root_C.md:48 | `scoreCommand` is the `teamai score` entry point. | Export at `src/score-commands.ts:252`. The detail list (try runs, labels, data branches) was not checked line by line. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:816 | Returns the package name from `package.json`; the value's form not described. | `getCurrentPackageName` returns `loadPackageJson().name` (`src/package-info.ts:69-71`). The answer did not state the exact value. | PARTIAL |
| 3 | 1 | 33_Module_Detail_Root_B.md:222 | Removes withheld codebases' nodes and edges; returns null when no global graph exists. | Export at `src/graph-aggregate.ts:194`. Details not checked line by line. | CORRECT |
| 4 | 1 | 34_Module_Detail_Root_C.md:400 | Checks which of `claudemd/` and `agentsmd/` exist. | Matches `src/shared-instruction-source.ts:38-42`. | CORRECT |
| 5 | 2 | 22_Module_Index_Root_B.md:92 | No other module calls `parseProcessTable`. | Grep finds no caller outside `pid-monitor.ts`. | CORRECT |
| 6 | 2 | 33_Module_Detail_Root_B.md:758 | Names only `env-commands.ts:841`. | Callers are `env-commands.ts:841` and `src/resources/mcp.ts:427`. The `mcp.ts` caller was missing and is fixed in 33. | PARTIAL |
| 7 | 3 | none | Not in the KB. | `shadowedSharedInstructionFiles` returns `[]` for fewer than two dirs, otherwise entries with `deliveredFrom` and `shadowedIn` (`src/shared-instruction-source.ts:77-89`). Its only caller is `doctor-delivery.ts:2935`. The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 8 | 4 | 33_Module_Detail_Root_B.md:214 | `GLOBAL_OPTIONS` at `src/global-options.ts:6`, with `--dry-run` and `-v, --verbose`. | Export at `src/global-options.ts:6`. Entries not re-checked line by line. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:841 | Returns `undefined` when the parent cannot be read or is not a positive pid. | Matches `src/pid-monitor.ts:137-141`. | CORRECT |
| 10 | 5 | 33_Module_Detail_Root_B.md:764 | Return value for an unknown type not recorded. | `ENTRY_FILE` and `ENTRY_NOUN` have no key for an unknown type, so `file` and `noun` are `undefined` (`src/namespaced-entries.ts:42, 74-83`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:226-229 | Cannot be proven from the KB; not run on both OSes. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q3, Q4, Q5, Q8, Q9)
PARTIAL:        2 / 12   (Q2, Q6)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q7, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Fixes made in this run: `33_Module_Detail_Root_B.md` (`resources/mcp.ts` caller of `entryFileAbsolutePath`, `entryLayout` for an unknown type), `34_Module_Detail_Root_C.md` (`shadowedSharedInstructionFiles`).
Caveat: grades for Q1, Q3 and Q8 cover the export and location only; the detail claims were not re-checked line by line.
