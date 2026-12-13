# K4 E2E validation, run 86

Answers come from the knowledge base alone, starting at `README.md` and following its routing rules. Baseline: `56fabd9e` (generated 2026-11-28; today is 2026-12-03, so code may have moved on, Rule 7). Code was not read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (session list); `39_Module_Detail_Session_Flow_Pkg.md` (`session-cmd.ts` listFinished, printFinished; `finished-sessions.ts` listIn; `session-work.ts` finished) | `printFinished` in `src/session-flow/session-cmd.ts` prints; `listFinished` in the same file calls `FinishedSessions.list` (`finished-sessions.ts`), which takes `SessionWork.finished` (`session-work.ts`) over `SessionCaptures.list`, filtered by the idle window (6h default, `captures.ts`). | not checked | pending |
| 2 | 1 (component responsibility) | `32_Module_Detail_Root_A.md` (`agy-hooks.ts`, `doctor.ts`); `21_Module_Index_Root_A.md`; `66_Deep_Branches_Round22.md` | The check is `hasAgyHooks` in `src/agy-hooks.ts`, which tests that `hooks.json` holds the teamai hook name; the path comes from `agyHookFile()` (`hookAdapterDir('agy-hooks')/hooks.json`). The doctor call site is `doctor.ts:513`; `buildChecks` (`doctor.ts:857`) builds the checks, but the Antigravity closure is not named. | not checked | pending |
| 3 | 1 (component responsibility) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (import, `--from-tools`); `16_CLI_Command_Reference.md` (`scan-rules`); `22_Module_Index_Root_B.md` (`import-local.ts`) | The rule-file collector is not identified (the `scan-rules` verb is at `src/index.ts:1744`; its body is not documented). `ImportLearnings.startRules` (`src/import-local.ts:299`) is reached from `importCmd`, and the default workflow `teamai-import-rules` is in `import-local.ts`; the call from `startRules` to the workflow start is not confirmed. | not checked | pending |
| 4 | 2 (call relationships) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (score options, refusals); `67_Deep_Branches_Round23.md` (subject format); `40_Module_Detail_Scorers_Resources_Utils.md` (`subject.ts`); `39_Module_Detail_Session_Flow_Pkg.md` (`scoring.ts` `pushedSession`) | `--author` is registered at `src/index.ts:1058` and validated with `--team-session` in `score-commands.ts:69-73`; the author travels in the subject string `team-session:<author>:<archive name>`, parsed by `src/scorers/subject.ts`, then `named-subject.ts:171` calls `pushedSession` (`scoring.ts:126`), which picks the pusher by author. The link from `score-commands.ts` into the subject string is not traced. | not checked | pending |
| 5 | 2 (call relationships) | `59_Deep_Branches_Round15.md` (`refreshTeamRepo`, `transitionTeamRepo`); `34_Module_Detail_Root_C.md` (`team-ref.ts`); `07_Resource_Sync_Design.md` | `refreshTeamRepo` in `src/pull.ts` (around line 251-253) passes the options, which carry the ref, to `transitionTeamRepo` (`src/team-ref.ts:94-97`); with a ref it runs `git fetch` (`team-ref.ts:108-109`). The function that turns the tag into a commit is not named: `resolveTeamRef` (`team-ref.ts:37-38`) is the only resolver named, and its body is not described. | not checked | pending |
| 6 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (`workflow start` refusals); `08_Workflow_Engine_Design.md` (reserved drivers) | Not a documented allowed case: a driver that is not `local`, `skill`, or a definition is refused with `unsupported_driver` (`Driver "<name>" is not available. Use --driver local or --driver skill.`) in `src/workflow-drive.ts:44-46`, applied at `src/workflow-commands.ts:609-615`; exit 1 (`workflow-commands.ts:58-72`). How team-repo and member-folder definitions are looked up is not traced. | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md` (`env add`); `15_Additional_Modules_Design.md` (section 2, secret store) | No. The command refuses a value with `--secret` (`A secret has no value in the team repo, so --secret takes none.`, `src/env-commands.ts:439-442`) and exits 1 via `fail()` (`env-commands.ts:414-417`). Secret values live on the member's machine (`secrets/machine.json`, `src/secret-store.ts:145-147`), not in the team repo. | not checked | pending |
| 8 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md` (`env add` writes); `33_Module_Detail_Root_B.md` (`namespaced-entries.ts`) | The variable is written to `env/ops/env.yaml` in the team clone (`env/<ns>/env.yaml` with `--role`), through `envHandler.writeEnvYaml` (`src/env-commands.ts:549`). The path is chosen by `entryLayout('env')`, called at `env-commands.ts:519` and defined in `src/namespaced-entries.ts`; the body of `entryLayout` is not described. | not checked | pending |
| 9 | 4 (where data is stored) | `teamai-cli-Deployment-Architecture.md` (tool table); `18_CLI_Behaviour_Machine_and_Hooks.md` (`hooks inject`); `33_Module_Detail_Root_B.md` | Claude Code's settings file is `~/.claude/settings.json`. `hooks inject` writes tool settings in `src/hooks-cmd.ts:191-199`, and `injectHooksToAllTools` is at `src/hooks.ts:4059`. The Claude-specific writer is not named, and the KB does not say whether a symlinked `~/.claude` is resolved before the write. | not checked | pending |
| 10 | 5 (error or failure case) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (`benchmark run`, refusals) | The check is in `benchmarkRun` (`src/workflow-commands.ts:2093-2099`), which refuses before the run starts because the team workflow lacks the `fail_on_regression` input for `--fail-on-regression` (`:2082`). The KB does not record the message text or the exit code for this refusal. | not checked | pending |
| 11 | 5 (error or failure case) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (`recall --check`); `15_Additional_Modules_Design.md` (section 1); `34_Module_Detail_Root_C.md` (`recall.ts`) | The verdict line is `NOT_RELEVANT score=<x.x> threshold=<y.y>`, with only those two fields and no title; the codebase threshold is 4.0 (`src/recall.ts:37`). It is printed in `src/recall.ts:1103-1134`, inside `recall()` (`recall.ts:1094`). The printing function's name is not recorded. Exit is 0 unless the config cannot be read. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` (cognitive boundary: performance and latency not covered; runtime not verified); `19_CLI_Behaviour_Workflows_and_Scoring.md` | Declined. The knowledge base has no timing for `session list --finished`, no hardware or OS record, and no run against a real home. The README excludes performance and latency figures, so no measured time is given. | not checked | pending |

## KB gaps

- **Q1:** `printFinished` is cited at `session-cmd.ts:181-184` (doc 19) and `:251-255` (doc 39). The first is the call site inside `listFinished`; the two documents do not say so.
- **Q2:** the Antigravity closure in `doctor.ts` is not named. Doc 32 lists `hasAgyHooks` as called from `doctor.ts:513`; doc 66 lists it as called from `hooks-cmd.ts:235`. The docs do not say which callers are current.
- **Q3:** the body of the `scan-rules` collector is not documented (doc 20 lists it as outside the section). The link from `ImportLearnings.startRules` to the `teamai-import-rules` start is not confirmed.
- **Q4:** the hop from `score-commands.ts` into the subject string is not traced end to end.
- **Q5:** the function that turns a tag into a commit is not identified. `resolveTeamRef` has no described body.
- **Q6:** the lookup order for team-repo and member-folder driver definitions, and the list of shipped drivers beyond `local` and `skill`, are not documented.
- **Q7:** how a member sets a machine-side secret value is not documented.
- **Q8:** the body of `entryLayout` is not described.
- **Q9:** the Claude Code settings writer is not named, and symlink handling for `~/.claude` is not documented.
- **Q10:** the text and exit code of the missing-input refusal for `--fail-on-regression` are not recorded.
- **Q11:** the name of the function that prints the verdict at `recall.ts:1103-1134` is not recorded.
- **Q12:** the KB has no timing, hardware or OS data for any command. This is out of scope by design.
- **Freshness:** the baseline is `56fabd9e`, generated 2026-11-28. Any answer about code changed since then is unverified (Rule 7).

## Code verification (run 86, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `printFinished` and `listFinished` are in `src/session-flow/session-cmd.ts`; the listing module was not verified. |
| 2 | PARTIAL | `hasAgyHooks` is called from `src/doctor.ts:513`, the Antigravity check. The closure name was not given. |
| 3 | PARTIAL | `ImportLearnings.startRules` is named; the rule-file collector and the workflow start call were not found. |
| 4 | PARTIAL | `--author` is validated with `--team-session` (`src/score-commands.ts:69-73`). The carry into the subject and the lookup were not traced. |
| 5 | PARTIAL | `transitionTeamRepo` (`src/team-ref.ts:94-97`) and `resolveTeamRef` (`:37-38`) are named; the tag-to-commit function was not identified. |
| 6 | PARTIAL | `unsupportedDriver` (`src/workflow-drive.ts:44-46`) and the refusal (`src/workflow-commands.ts:609-615`) are right. The answer said `skill` is allowed on this path; the code refuses any driver other than `local` here, and the skill and definition forms are handled earlier. |
| 7 | CORRECT | `A secret has no value in the team repo, so --secret takes none.` (`src/env-commands.ts:438-442`), via `fail()` with exit 1 (`:414-417`). |
| 8 | PARTIAL | `env/<ns>/env.yaml` and `writeEnvYaml` are right; `entryLayout` was not described. |
| 9 | PARTIAL | `injectHooksToAllTools` (`src/hooks.ts:4059`) and the settings path are right; the Claude-specific writer and symlink handling were not given. |
| 10 | PARTIAL | `benchmarkRun` is the probable location; the message and exit were not given. |
| 11 | PARTIAL | `isRelevantScore` decides the verdict (`src/recall.ts:1105`); the codebase threshold 4.0 is at `src/recall.ts:37`. The exact line fields were not verified. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q7), PARTIAL 10/12 (Q1, Q2, Q3, Q4, Q5, Q6, Q8, Q9, Q10, Q11), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7% (target at least 80%: NOT met).

Process note: the run 86 question writer ran `ls` on the knowledge `_review` folder while checking an output path. The rules forbid listing that folder. The writer says it opened nothing there. The questions do not appear to be shaped by KB content, but the run is not fully clean.

KB fix made after this run: doc 19 (the `unsupported_driver` refusal path at `src/workflow-commands.ts:609-615`).
