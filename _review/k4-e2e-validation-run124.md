# K4 E2E validation, run 124

Scope: answers from the knowledge base only. Routing started at `README.md`. No source repository was read. Questions: `_review/k4-questions-run124.md` (12 questions). Locating the module entries used a keyword search over the KB files, because the routing table gives no entry per function name (see KB gaps, item 10).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (src/global-options.ts row); 33_Module_Detail_Root_B.md §global-options.ts (lines 201-204); 34_Module_Detail_Root_C.md §recall-adoption.ts | Declined in part: the KB says GLOBAL_OPTIONS lists the two root options (`--dry-run`, `-v, --verbose`) and that recall adoption skips them when it looks for the subcommand; `rootOptionWords` and how `invokesRecall` uses its count are not recorded. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md §process-group.ts (Signal outcomes, line 236; `isSameProcess`, line 226) | `isSignallable` requires a safe integer above 1 (process-group.ts:499-501), so 0, 1, negative and non-integer pids are refused; what `process.kill` does with 0 or negative pids is Node/OS behaviour and is not recorded. | not checked | pending |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md §bundled-runtime.ts (lines 803-810); 21_Module_Index_Root_A.md (bundled-runtime.ts row); 81_Deep_Branches_Round37.md (line 63) | Partial: `bundledShellFor(tool)` returns the shell for the tool's base or null (bundled-runtime.ts:319-320); the two shell resolvers are WorkBuddy (sh.exe in PortableGit, Windows) and CodeBuddy (Git Bash on Windows, else null). The result for `hooks.shell === 'system'` is not recorded; 81 says `channelsOf` was not read. | not checked | pending |
| 4 | 2 (call relationships) | 34_Module_Detail_Root_C.md §recall-adoption.ts (Callers, line 70); 15_Additional_Modules_Design.md (adoption join, line 97); 23_Module_Index_Root_C.md (recall-adoption.ts row); 49_Deep_Branches_Round5.md (Writer, lines 164-166) | Declined in part: `creditAdoptedDocs` (recall-adoption.ts:346) joins the recall log at Stop and SubagentStop (hook-handlers.ts:812, :796); the KB names no inner function that does the credit work and no votes.ts function that writes adoption credits. The only votes.ts writer recorded is `incrementRecalled` (votes.ts:242-256), called from `autoUpvote` in recall.ts, not from the credit path. | not checked | pending |
| 5 | 2 (call relationships) | 41_Module_Detail_Packages_Core.md §cli-path.ts (Callers, line 71); 33_Module_Detail_Root_B.md §launch-registry.ts (lines 511-517) | Declined: `launchExecutableOf` does not appear in the KB. The KB records only that launch-registry.ts:247 calls `resolveCliPath` and `resolvePathCommand`, and it documents `launchAdapterOf`, `executableOf` and `executablesOf`; the rule that chooses between the two resolvers is not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | 40_Module_Detail_Scorers_Resources_Utils.md §src/utils/shell-command.ts (line 1355); 34_Module_Detail_Root_C.md §recall-adoption.ts; 40 (line 1461) | Declined: recall-adoption imports the shell-command types (ShellOperator, SimpleCommand, Redirect) and attributes subagent runs by caller `teamai-recall` (recall-adoption.ts:56, :385); the function that decides whether a shell string such as `codex exec "run teamai recall now"` counts as a recall call is not named. | not checked | pending |
| 7 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md §tool-hermes, src/definitions.ts (lines 596-617) | Partial: yes, a Hermes project-scope rule is delivered through the `hermes-plugin` channel with a 4,000 limit (definitions.ts:19); project skills resolve to the home folder (:13) and there is no project MCP (:27). The field that decides delivery is not identified; `projectFromHome: true` (:35) is the nearest field but its effect on rules is not stated. | not checked | pending |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md §builtin-hooks.ts (lines 247-254); 21_Module_Index_Root_A.md (builtin-hooks.ts row); 81_Deep_Branches_Round37.md (lines 33-34) | Partial: the POSIX wrapper is `teamai` in the `.teamai/bin` folder (TEAMAI_BIN_DIR and WRAPPER_NAME, builtin-hooks.ts:39-40), written to a temp file with mode 0755 and renamed over the wrapper (:177-184). No Windows file written by `ensureTeamaiWrapper` is recorded; `teamai.cmd` appears only in the env-exec.ts wrapper folder under os.tmpdir() (32, env-exec.ts section, line 884), which is another writer. | not checked | pending |
| 9 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md §process-group.ts (First write, line 231; Group records, line 230) | Partial: `recordGroup` writes `group-<pid>.json` in the caller's directory (process-group.ts:326-345) and also the legacy `group.json` (:323, :369); `recordedGroups` reads both names (:472-484). The KB has no entry for #1523 and does not say which file a pre-#1523 teamai reads. | not checked | pending |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md §recall-adoption.ts (Invalid input and failures, line 68; Reads, line 76); 49_Deep_Branches_Round5.md (lines 164-166) | Declined: `creditRoot` and `creditRecallAdoptions` are not in the KB, so the consumed marking and the `credited` return of `creditAdoptedDocs` are not recorded. The nearest rules are that `drainRecallLog` returns early on a failed pending-session credit so the next pull retries (recall-adoption.ts:684-689), and that a busy votes lock skips the write in `autoUpvote` (recall.ts:858-861), which is not the credit path. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md §process-group.ts (`stopRecordedGroup`, line 234) | `stopRecordedGroup` returns the pids it could not confirm (process-group.ts:468). A record of an unconfirmed group that found processes is rewritten with a `left` list and kept (:459); only an unparseable record is removed (:465). The KB does not say what happens to an unconfirmed record that found no processes. | not checked | pending |
| 12 | 6 (knowledge boundary) | 00 README.md §Explicitly not covered (performance row); 41_Module_Detail_Packages_Core.md §process-group.ts (Process reads, line 223) | Declined: the KB has no measured timing for `ps`. The only figure recorded is the 5,000 ms timeout cap (`PS_TIMEOUT_MS`, process-group.ts:19, :63), which is a limit, not a typical duration. | not checked | pending |

## KB gaps

1. `rootOptionWords` and the count that `invokesRecall` reads from it (Q1). The recall-adoption entries cover readers and writers, not the matcher.
2. The function that decides whether a shell command string counts as a `teamai recall` call, such as `codex exec "run teamai recall now"` (Q6).
3. `creditRoot`, `creditRecallAdoptions` and the votes.ts write path for adoption credits, including how a busy votes file is handled on that path and what marks evidence consumed (Q4, Q10).
4. `launchExecutableOf` (Q5). The name is absent from the KB. Either it is not documented or it was renamed; the KB documents `launchAdapterOf`, `executableOf` and `executablesOf`, and the rule that chooses between `resolvePathCommand` and `resolveCliPath` at launch-registry.ts:247.
5. The `bundledShellFor` result for `hooks.shell` values other than `'bundled'`, and the list of tools with each value. 81_Deep_Branches_Round37.md (line 63) notes that `channelsOf` was not read (Q3).
6. The field that gates project-scope Hermes rules, and how the `projectFromHome` field affects them (Q7).
7. Windows files written by `ensureTeamaiWrapper`. The KB records only the POSIX wrapper path and its write steps (Q8).
8. The change that #1523 made to group records, and which file name a pre-#1523 teamai read (Q9). The number does not appear in the KB.
9. Node and OS behaviour of `process.kill` for pids 0 and negative values (Q2). This is outside the KB by design (third-party and OS behaviour).
10. Routing: the README sends file-level questions to the module index (21-31) and module detail (32-43) "by module name", but gives no entry for function names. Finding `recall-adoption`, `process-group` and `launch-registry` took a keyword search across the KB. A function-name index would avoid this.
11. Timing of the `ps` process-table read on a real machine (Q12). Performance figures are outside the KB by design.

## Code verification (run 124, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. `rootOptionWords` (`src/recall-adoption.ts:66`) and its use in `invokesRecall` (`:89`, `:105`) are not in the KB. |
| 2 | PARTIAL | `isSignallable` is `Number.isSafeInteger(pid) && pid > 1` (`packages/shared/src/process-group.ts:499-501`), as the answer said. The `process.kill` behaviour for 0 or negative pids was declined. |
| 3 | PARTIAL | `bundledShellFor` is at `src/bundled-runtime.ts:319`. The `'system'` result was not recorded. |
| 4 | PARTIAL | `creditAdoptedDocs` and its Stop and SubagentStop callers are named. The inner credit function and the votes write were declined. |
| 5 | NOT_IN_KB | `launchExecutableOf` does exist (`src/launch-registry.ts:244`). The KB has no record of it, so the answer's "absent" is accurate for the KB but the function is real. The choice rule was not given. |
| 6 | NOT_IN_KB | Declined. |
| 7 | PARTIAL | The `hermes-plugin` channel is right. The field that gates project-scope rules was declined. |
| 8 | PARTIAL | `TEAMAI_BIN_DIR = '.teamai/bin'` and `WRAPPER_NAME = 'teamai'` (`src/builtin-hooks.ts:39-40`), written with mode `0o755` (`:183`), are right. The Windows files were declined. |
| 9 | PARTIAL | `group-<pid>.json` and the legacy `group.json` are right (`packages/shared/src/process-group.ts:323`, `:326`, `:329`). The pre-#1523 read was declined, though `:366` states it reads only `group.json`. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | `stopRecordedGroup` returns the pids it could not confirm (`process-group.ts:444`). The no-process case was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 7/12 (Q2, Q3, Q4, Q7, Q8, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q1, Q5, Q6, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
