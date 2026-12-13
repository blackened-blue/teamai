# K4 end-to-end validation, run 345

Purpose: a fresh set after the run 344 fixes. Run 345 is 33.3% on the primary grade (4 of 12), below 80%. Runs 344 (58.3%) and 345 do not form a pair, so the next pair candidates are runs 346 and 347.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run345.md`), from `random.Random(345).sample(files, 8)`. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, taken after the run 344 fixes. Grading read the code in `src/`, the knowledge-base lines each answer cited, and the callers of each named function in `src/` (grep, non-test files).

Scoring rule: as in runs 343 and 344. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures.

Type 6 rule: as in run 343. A knowledge-boundary question is BOUNDARY_OK only when the code does not settle it. When the code settles part of it, the knowledge base's silence is NOT_IN_KB, and the writer key is recorded as wrong.

Chosen files: `src/tool-instances.ts`, `src/git-exclude-notices.ts`, `src/agent-skills.ts`, `src/dashboard-scope.ts`, `src/launch-context.ts`, `src/codebase-freshness.ts`, `src/default-scorers.ts`, `src/import-repo.ts`. Seven of the eight produced questions. `default-scorers.ts` did not.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 23_Module_Index_Root_C.md:82; 34_Module_Detail_Root_C.md:680 | `teamToolInstances(team)` is in `src/tool-instances.ts`. It reads the instances in the team repo's `tools/` folder. A `tools` path that is a link yields none, and an error is logged once. | `tool-instances.ts:305-310` (docstring): `tools/<namespace>/<name>.yaml` replaces the root file for each active namespace; a name in two active namespaces is a conflict and neither is used. The answer omits both. The link case (`:312-315`) and the logged error are right. | PARTIAL |
| 2 | 1 | 22_Module_Index_Root_B.md:31; 33_Module_Detail_Root_B.md:154, :160 | `sayGitExcludeNotices` is exported from `src/git-exclude-notices.ts`. It prints an unsaid failure with `log.warn`, then each saved notice through `warnOnce`. `pull` calls it. | `git-exclude-notices.ts:164-180`: `:166-168` and `:170` are right; `:172-178` marks the failure `said` and drops the printed notices; `:180` returns whether a failure is on record. The answer omits the state change and the return value. Callers at `pull.ts:4316`, `:4325` are right. | PARTIAL |
| 3 | 1 | 21_Module_Index_Root_A.md:28; 32_Module_Detail_Root_A.md:140, :146 | `classifySkill` is exported from `src/agent-skills.ts`. It returns a `SkillSource` that tags the origin as team, builtin, source, workflow or local-only. | `agent-skills.ts:109-129`: `classifySkill` returns builtin, team, source or local-only, in that order. It never returns `workflow`; `classifyInstalledSkill` (`:136-137`) does. The answer merged two KB bullets. | INCORRECT (false claim: `workflow` is not a `classifySkill` result) |
| 4 | 1 | 21_Module_Index_Root_A.md:69; 32_Module_Detail_Root_A.md:719, :723 | `filterEventsByScope` is exported from `src/dashboard-scope.ts`. It gives each run whole to the scope it started in, and with no scope config it returns the whole log. "Its caller is `src/stats.ts`." | The export, the no-config return and the whole-run decision are right (`dashboard-scope.ts:53`, `:110-119`). The caller claim is false: `team-push.ts` also calls it (`:226`, `:1116`). The KB's callers list (`32_:723`) gave only `stats.ts`. | INCORRECT (false singular caller; unasked detail; CORRECT if it is set aside) |
| 5 | 2 | 32_Module_Detail_Root_A.md:490; 57_Deep_Branches_Round13.md:30; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:238 | `src/recall.ts` calls `annotateCodebaseSourceFreshness` at about line 1507, with the import at line 17. The call runs after the `--check` early return, and a failed check marks sources `unknown`. | `recall.ts:17` (import) and `:1507` (call); the `.catch` at `:1507-1514` marks `unknown`; the function's docstring says call only after the `--check` return (`codebase-freshness.ts:340`). It is the only caller. | CORRECT |
| 6 | 2 | 33_Module_Detail_Root_B.md:588 | "The knowledge base names no caller of `launchHoldsCheckout` outside `src/launch-context.ts`." Its definition is at line 210 and returns `true` when the launched checkout holds one complete team delivery for that tool. | The KB does not name the caller, which is true. The code has it: `hook-handlers.ts:338` (import) and `:341` (call). The definition (`launch-context.ts:210-215`, `delivery.complete && delivery.key === launch.checkout`) is described right. | NOT_IN_KB (the caller is code-settled and was absent from the KB) |
| 7 | 3 | 46_Deep_Branches_Round2.md:259-267, :279-281; 34_Module_Detail_Root_C.md:661 | `acceptTeamCommand` returns ok when the trust file has the same kind and name at the subject's content hash. With no `ask`, it refuses as `unattended`. A missing or unparseable trust file counts as empty. An accepted subject at its current content returns ok without asking. The KB does not describe the "no" answer beyond the refusal result. | `tool-instances.ts:711` (ok check), `:743-745` (`unattended`), `:655-661` (`trustOf`: `{ accepted: [] }`), `:740` (`reason: answer === undefined ? 'unanswered' : 'declined'`). The answer gives `unattended` but not `declined` or `unanswered`. The KB is silent on those; the code settles them. | PARTIAL |
| 8 | 4 | 34_Module_Detail_Root_C.md:662 | `teamByRepo` is a module-level Map at `src/tool-instances.ts:357`, keyed by a team repo's real path. Each value holds `scope`, `instances` and `isForMember`. | `tool-instances.ts:357` (`const teamByRepo`, not exported); the keys are real paths (`withToolInstances`, `:602-606`); the fields match; the setter is at `:610`. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:150 | `readGitExcludeNotices` returns `{ lastFailure: null, notices: [] }` and does not throw. Content that is not valid JSON, or not a JSON object, reads as empty because `parseFile` catches the error. | `git-exclude-notices.ts:65-76` (`parseFile`: the catch returns `{}`; a non-object also returns `{}`), `:78-95` (`parse` of no fields gives `lastFailure: null` and `notices: []`), `:98-103` (`readGitExcludeNotices` returns that). | CORRECT |
| 10 | 5 | 32_Module_Detail_Root_A.md:138, :143 | The KB does not say what `scanAgentSkills` returns for an uninstalled agent. It says `scanInstalledAgents` returns one view per installed agent and skips an agent without `installed`, so that agent appears in no output. | `agent-skills.ts:164-170`: a non-installed agent, or one whose skills path is missing, returns `{ agent, skills: [] }` before listing any folder. The KB's "builds one view per agent" does not say so. The `scanInstalledAgents` claim is right (`:226-228`). | NOT_IN_KB (the empty result is code-settled and absent from the KB) |
| 11 | 6 | 33_Module_Detail_Root_B.md:465; 21_Module_Index_Root_A.md:48 | The KB gives no seconds for a first shallow clone. `fetchRepo` makes a depth-1 shallow clone by default and runs incrementally only when the cache holds `.git` and a last sync record exists. Whether an incremental fetch is faster is not stated. | `import-repo.ts:312` (depth `opts.depth ?? 1`), `:317` (`useIncremental` needs `opts.incremental`, `.git` in the cache and a last sync). The code gives no timing, so the silence on seconds is correct. The answer omits the `incremental` flag, which is not false. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:592, :310, :312; 34_Module_Detail_Root_C.md:268, :865; 18_CLI_Behaviour_Machine_and_Hooks.md:712 | The KB does not settle it. The warning goes to stderr, and `resolveRunMode`'s callers are `drainHere` and the workflow driver. A plain detached spawn is detached off Windows, and on Windows the WMI spawn was not traced. "Reading the Windows spawn code in `src/hook-dispatch-cli.ts` would settle it." | The code settles it. The plain spawn gives the child `stdio: ['pipe', 'ignore', 'ignore']` (`hook-dispatch-cli.ts:77`). The WMI child runs under `conhost --headless` (`:220-221`), a console hidden at creation (`:166-176`). On both paths the child's stderr does not reach the user's terminal. The answer was right that the spawn code settles it, but it did not read it. The writer key says the code does not settle it, which is wrong. | NOT_IN_KB (the spawn stdio is code-settled; the writer key is wrong) |

Scoreboard:

```
CORRECT:        3 / 12   (Q5, Q8, Q9)
PARTIAL:        3 / 12   (Q1, Q2, Q7)
INCORRECT:      2 / 12   (Q3, Q4)
NOT_IN_KB:      3 / 12   (Q6, Q10, Q12)
BOUNDARY_OK:    1 / 12   (Q11)
E2E accuracy = 4 / 12 = 33.3%
```

Sensitivity:
- Lenient: Q1 and Q2 count CORRECT (a correct answer that leaves out a secondary detail is not marked down), Q4 counts CORRECT (its unasked caller line is set aside), and Q12 counts BOUNDARY_OK, as the writer key labels it. The score is 8 / 12 = 66.7%.
- Q3 stays INCORRECT, and Q7 stays PARTIAL, on either reading: the attributed `workflow` value is a false claim, and the refusal reasons are the question's core.

Finding:
- Q1 PARTIAL: the KB's `teamToolInstances` bullet gave the `tools/` read and the link case, but not the namespace layer or the conflict rule. Fixed (`34_Module_Detail_Root_C.md`, teamToolInstances bullet, citing `:305-310` and `:323-327`).
- Q2 PARTIAL: the KB's `sayGitExcludeNotices` bullet did not give the mark-said and drop step, or the return value. Fixed (`33_Module_Detail_Root_B.md`, git-exclude section).
- Q3 INCORRECT: the answer listed `workflow` as a `classifySkill` result. The KB was right: `classifyInstalledSkill` returns `workflow` (`32_:146`). The answer merged two bullets. Fixed: the Origin tagging bullet now gives the precedence and says `workflow` is not a `classifySkill` result.
- Q4 INCORRECT: the answer repeated the KB's callers list (`32_:723`), which named only `stats.ts`, as a singular caller. `team-push.ts` also calls `filterEventsByScope`. Fixed: the callers now list both files, and the Filter bullet gives the decision inputs (owner, transcript origin, data-home key, cwd).
- Q6 NOT_IN_KB: the KB did not name `launchHoldsCheckout`'s caller. Fixed (`33_Module_Detail_Root_B.md`, launch-context bullet: `hook-handlers.ts:338` and `:341`).
- Q7 PARTIAL: the answer gave `unattended` but not `declined` or `unanswered`, and said the KB did not describe the "no" answer. That part of the KB was silent, and the code settles it (`tool-instances.ts:740`). Fixed (`46_Deep_Branches_Round2.md`, section 7).
- Q10 NOT_IN_KB: the KB said `scanAgentSkills` "builds one view per agent" and did not give the empty result for an uninstalled agent (`agent-skills.ts:164-170`). Fixed (`32_Module_Detail_Root_A.md`, agent-skills Entry bullet).
- Q12 NOT_IN_KB: the answer said the Windows spawn code would settle the question, and did not read it. The code does settle it. Fixed (`33_Module_Detail_Root_B.md`, hook-dispatch section: Windows stderr; `18_CLI_Behaviour_Machine_and_Hooks.md:712`, the Windows note now points there). The writer key's "does not settle" label is wrong.

Writer key notes:
- Q12's key is wrong. The writer read only the eight files, so it could not see the spawn code, which settles the stderr routing.
- Q11's key is right: the code gives no duration.

Name coverage: ten exports of the eight files had no knowledge-base mention before the fixes: `TeamCommand` (`tool-instances.ts:669`), `GitExcludeNotice` (`git-exclude-notices.ts:27`), `GitExcludeNotices` (`:32`), `GitExcludeNoticesHome` (`:47`), `AgentSkill` (`agent-skills.ts:29`), `truncate` (`:253`), `RunMode` (`launch-context.ts:22`), `RepoSource` (`import-repo.ts:220`), `RepoFetchOptions` (`:244`), `RepoFetched` (`:302`). They are named now, and every file has 0 unnamed exports after the fixes.

Fixes made in this run (after grading; run 346 started after them):
- `34_Module_Detail_Root_C.md`, teamToolInstances bullet: namespace layer and conflict rule (Q1).
- `33_Module_Detail_Root_B.md`, git-exclude section: `sayGitExcludeNotices`' mark-said and drop step and return value (Q2); types `GitExcludeNotice`, `GitExcludeNotices`, `GitExcludeNoticesHome`.
- `33_Module_Detail_Root_B.md`, launch-context section: `launchHoldsCheckout`'s caller (Q6); `RunMode` (`:22`).
- `33_Module_Detail_Root_B.md`, hook-dispatch section: Windows stderr through the plain spawn and the WMI headless console (Q12).
- `33_Module_Detail_Root_B.md`, import-repo section: `fetchRepo` needs the `incremental` flag (Q11, a precision fix); types `RepoSource`, `RepoFetchOptions`, `RepoFetched`.
- `32_Module_Detail_Root_A.md`, agent-skills section: `scanAgentSkills`' empty result (Q10); Origin tagging precedence and that `workflow` is not a `classifySkill` result (Q3); `AgentSkill` (`:29`) and `truncate` (`:253`).
- `32_Module_Detail_Root_A.md`, dashboard-scope section: the decision inputs of `filterEventsByScope` (Q4) and its `team-push.ts` callers (`:226`, `:1116`).
- `46_Deep_Branches_Round2.md`, section 7 (command acceptance): the `declined` and `unanswered` refusals (Q7); `TeamCommand` (`:669-671`).
- `18_CLI_Behaviour_Machine_and_Hooks.md:712`: the Windows note now points to `33_Module_Detail_Root_B.md`.

Link check: `validate_kb.py` reported all links valid (881 files checked, including `_review/`). The score of 60/100 is unchanged.

Stop rule: run 345 is 33.3% (4 of 12), below 80%. Runs 344 and 345 do not form a pair. The next pair candidates are runs 346 and 347.
