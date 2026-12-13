# K4 end-to-end validation, run 323

Purpose: the first set after the run 322 fixes. Run 323 is below 80%, so there is no pair. The next pair candidate is runs 324 and 325.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run323.md`). The population (216 files) and the sample were re-checked with `random.Random(323).sample(files, 8)`. Seeds 321, 322 and 323 reproduce the eight files of their runs. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, so it did not see the question file or the answer key. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, even when the wrong wording came from a knowledge-base line. An answer is CORRECT when its main claims are right; a correct answer that leaves out secondary branches is not marked down.

Chosen files: `src/builtin-skills.ts`, `src/codebase-wiki-lint.ts`, `src/command-shell.ts`, `src/hermes-hooks.ts`, `src/pull.ts`, `src/roles-cmd.ts`, `src/skill-use.ts`, `src/stats.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:40; 02_Default_Resources_Design.md:138 | Exported by `src/builtin-skills.ts` (line 272). Deploys the one shipped skill, the `teamai` stub, and prunes legacy skills. Returns the count. Called from `pull.ts`, `init.ts` and `recall-toggle.ts`. | `src/builtin-skills.ts:272`. `skills/` ships only `teamai`. The return is `deployed` (`:397`). The callers are `src/recall-toggle.ts:136`, `src/pull.ts:2413` and `:3087`, `src/init.ts:3024`, which is the three modules named. Skip rules and `toolsMissingSkills` are not in the answer; they are secondary. | CORRECT |
| 2 | 1 | 22_Module_Index_Root_B.md:98; 33_Module_Detail_Root_B.md:904; 14_Uncovered_Modules_Design.md:112 | Exported by `src/pull.ts`. Key from the managed-MCP workspace id, plus the `.git` inode and birth time when `.git` is a file (a linked worktree), or the inode when it is a directory. | `src/pull.ts:1059-1071` matches. The bare-id fallback when `stat` fails is not in the answer; it is secondary. | CORRECT |
| 3 | 1 | 21_Module_Index_Root_A.md:55; 32_Module_Detail_Root_A.md:463 | Exported by `src/codebase-wiki-lint.ts` (line 247). Says it "lists issues by severity and graph health". The `codebase` command prints it. | Module, line and caller are correct (`src/codebase-cmd.ts:301-311`). The code groups issues by category (`src/codebase-wiki-lint.ts:268-287`), tags each line with its severity, and totals by severity (`:289`). "By severity" is wrong. The KB phrase "issues by severity" (21:55, 32:463) produced the error. Fixed in 21 and 32 (Layout bullet). | INCORRECT |
| 4 | 1 | 22_Module_Index_Root_B.md:37; 33_Module_Detail_Root_B.md:263-270 | Exported by `src/hermes-hooks.ts` (line 451). Writes the status-report hook script, registers it in `config.yaml`, and writes and enables the `teamai-instructions` plugin only when teamai owns it. Called from `src/hooks.ts:4113-4114`. | `src/hermes-hooks.ts:451-491`: script (`:462`), registration (`:473`), plugin only when owned (`:477-486`). All three match. Not in the answer, as secondary effects: chmod, the allowlist (`:474`), the team-hook reconcile and the A2A control hook (`:488-489`). The second caller at `src/hooks.ts:4294-4295` is also not named. | CORRECT |
| 5 | 2 | 32_Module_Detail_Root_A.md:537-541; 35_Module_Detail_Workflow_Core.md:1009; 24_Module_Index_Workflow_Core.md:78 | `commandShell` is defined in `src/command-shell.ts`. Two other modules call it: `src/workflow/place/setup.ts` (line 169) and `src/workflow/shell-command.ts`. | `src/workflow/place/setup.ts:169`, `src/workflow/shell-command.ts:45` and `:117`. The module list is complete. | CORRECT |
| 6 | 2 | 34_Module_Detail_Root_C.md:518; 50_Deep_Branches_Round6.md:74-75 | Only `src/index.ts` (lines 1380-1387) calls `showStats` outside its own file, through the `stats` command. | `src/index.ts:1380` (`command('stats')`) and `:1386-1387` (the call). No other non-test caller in `src/`. | CORRECT |
| 7 | 3 | none | The knowledge base does not mention `claimSessionId`. | `src/skill-use.ts:515-519`: undefined when the id starts with `pid-`, otherwise the id. `claimTurnSlots` returns without a claim (`:545-547`). The knowledge base had no entry (fixed in 34, skill-use section). | NOT_IN_KB |
| 8 | 4 | 32_Module_Detail_Root_A.md:290 | `PACKAGED_SKILL_FILES` is defined in `src/builtin-skills.ts` at lines 54-55. It maps each skill name to its file list, built from `PACKAGED_SKILL_DIGESTS`. | `src/builtin-skills.ts:54-56`. Matches. The comment that excludes `teamai-wiki` (`:44-53`) is not in the answer; it is secondary. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:255 | Says the knowledge base does not document the return value. It covers only the log search. | `src/hermes-hooks.ts:61-81`: returns `{ kind: 'unseen' }` when no line matches, and also when the log cannot be read (`agentLog ?? ''`). The knowledge base had no return-kinds entry (fixed in 33:255). | NOT_IN_KB |
| 10 | 5 | none (side claim cites 40_Module_Detail_Scorers_Resources_Utils.md:724) | Says the knowledge base does not mention `keptStubLine`. Side claim: `pushSkillFile` throws when the local `SKILL.md` is missing. | `src/builtin-skills.ts:238-246`: null when the destination has no `SKILL.md` (`:241`). The knowledge base had no entry (fixed in 32, builtin-skills section). The side claim is true: `src/resources/skills.ts:1091`, and 40:724. | NOT_IN_KB |
| 11 | 6 | 33_Module_Detail_Root_B.md:240, :254, :261 | Declines: the knowledge base does not say whether Hermes renders the section. States the 4,000-character cap, and that `context_file_max_chars` (default 20,000) is the only budget documented. | The decline is right: the shared budget of 8,000 characters or 32 sections is in a code comment (`src/hermes-hooks.ts:49`), and Hermes applies it at runtime. The knowledge-base claims in the answer are accurate. The budget numbers were missing from the knowledge base (fixed in 33:255). | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:465; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:420 | Declines: no timing or complexity figures. Gives the entry signature (`cwd`, `wikiRoot`, `severity`) and the graph-missing check. | `src/codebase-wiki-lint.ts:54-57` (the signature). The code reads the whole graph file and parses it at once (`:84-85`); the source gives no timing. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q2, Q4, Q5, Q6, Q8)
PARTIAL:        0 / 12
INCORRECT:      1 / 12   (Q3)
NOT_IN_KB:      3 / 12   (Q7, Q9, Q10)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Scoring sensitivity: Q3 is the one judgment that moves the figure. If "lists issues by severity" were accepted as correct, the score would be 9 / 12 (75.0%). It is not accepted: the code groups by category, and the answer says the opposite. Either way the score is below 80%.

Fixes made in this run:
- `32_Module_Detail_Root_A.md`: builtin-skills section gets a Kept stub bullet (`keptStubLine`, `src/builtin-skills.ts:238-246`, and the skip at `:334-339`). The wiki-lint role line now says "issues with their severity". The formatter gets a Layout bullet (grouping by category, severity tags, totals, the graph line and the resource line).
- `21_Module_Index_Root_A.md`: the `codebase-wiki-lint.ts` index row says "issues with their severity".
- `33_Module_Detail_Root_B.md`: the `lastInstructionsSection` bullet lists the return kinds (`rendered`, `crowded-out`, `too-long`, `skipped`, `unseen`) and the shared budget of 8,000 characters or 32 sections (`src/hermes-hooks.ts:49`, `:62-81`).
- `34_Module_Detail_Root_C.md`: the skill-use section gets a Claims bullet (`claimSessionId`, `claimTurnSlots`, `src/skill-use.ts:515-519` and `:545-547`).

Not yet measured: these fixes. A new question set is needed to test them.

Link check (`validate_kb.py`): all links valid, 838 files checked, after the run 323 fixes. The overall score still comes from the `_review/` file count and does not measure document quality.

Stop rule: run 323 is 66.7%, below 80%, so there is no pair. The next pair candidate is runs 324 and 325.
