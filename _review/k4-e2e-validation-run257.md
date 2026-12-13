# K4 end-to-end validation, run 257

Purpose: a fresh confirmation round after run 256.

Method: the candidate files were chosen by a fixed seed (`random.seed(257)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run257.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 62_Deep_Branches_Round18.md (line 88); 33_Module_Detail_Root_B.md (line 281) | `mergeHookOutputs` merges several hook outputs into one. It returns null for none and the output itself for one. It joins the follow-up messages when all are strings, and otherwise returns the first output. | `mergeHookOutputs` (`src/hook-dispatch.ts:136-179`). | CORRECT |
| 2 | 1 (component responsibility) | 04_Tool_Adapters_Design.md (line 112) | `launchAdapterOf` takes a tool id and returns that tool's launch adapter, from the launch adapter table. | `launchAdapterOf` (`src/launch-registry.ts:54-56`) returns `LAUNCH_ADAPTERS[launchAdapterIdOf(tool)]`. | CORRECT |
| 3 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (lines 14, 59) | `extractCodebase` runs the staged extraction of a codebase into a temporary teamwiki, then publishes the changed items. | `extractCodebase` (`src/codebase-extract.ts:807`). | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 964); 21_Module_Index_Root_A.md (line 95) | `readEnvShExports` reads the record of `env.sh` exports that teamai wrote, so that stale exports can be recognised. | `readEnvShExports` (`src/env-sh-exports.ts:114`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 848) | `seedProjectAgentRoot` is called by `hook-handlers.ts` on session start, at line 143. | Call: `src/hook-handlers.ts:143`. `src/hooks.ts:1281` is a comment, not a call. | CORRECT |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 578, 832) | `reconcilePlugins` is called by `local-agent.ts`, at line 1941. | Calls: `src/local-agent.ts:1941` and `:2049`. Both are in `local-agent.ts`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `unresolvedPlaceholders` and `substituteVars`; no passage. | The KB does not describe either function. | `substituteVars` (`src/plugin-lifecycle.ts:327-331`) replaces each `${name}` it has a value for. `unresolvedPlaceholders` (`:334-342`) lists the `${name}` names still in the string. A placeholder that was resolved is removed from the string, so it is not listed. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 962); 21_Module_Index_Root_A.md (line 95) | `envShExportsPath` is the record file `env.sh.exports.json`, the path that `envShExportsPath(envShPath)` returns for an `env.sh`. The KB does not state the directory; the source puts it beside `env.sh`. | `envShExportsPath` (`src/env-sh-exports.ts:87-89`) joins the `env.sh` directory with `RECORD_FILE`. | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 144) | `agyHookReply` writes its reply to stdout. It translates the team decision, and a pre-tool block is emitted as `{"decision":"deny","reason":...}`. | `agyHookReply` (`src/agy-hook-io.ts:152-156`). | CORRECT |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (line 411) | `checkoutName` gives the repo's name for a checkout root with repo anchors, and otherwise the directory's own name. The KB does not say what it returns for a filesystem root. | `checkoutName` (`src/codebase-extract.ts:636-639`) returns `path.basename(dir)` when there are no anchors. For `/` that is an empty string. | PARTIAL (the rule is covered; the filesystem-root case is not) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai codebase extract` timing with 50,000 files; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (line 144) | Declined: the repository shows how the reply is translated, not whether a plugin command ran on a member's machine. | Nothing to verify in the repository: a command's run on one machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 6, 8, 9)
- PARTIAL: 1 (row 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **`substituteVars` and `unresolvedPlaceholders` (row 7).** The KB does not describe either (`src/plugin-lifecycle.ts:327-342`).
- **`checkoutName` on a filesystem root (row 10).** The KB gives the rule but not this case (`src/codebase-extract.ts:636-639`).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 256 (50.0%) came immediately before it, so runs 256 and 257 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. Run 257 is at or above 80%, so a new consecutive pair needs run 258 at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 256 (see the quality report), which this run did not change.
