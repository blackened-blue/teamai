# K4 end-to-end validation, run 101

Source: `_review/k4-questions-run101.md` (12 questions). Answers use only the knowledge base, starting from `README.md` and following its routing rules. The repository was not read. Code verification is not checked in this run, and the Result column stays pending.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `01_Shared_Utilities_Design.md` §Configuration (L196); `41_Module_Detail_Packages_Core.md` log.ts (L122-L140, L1230-L1238) | `log.success` calls `writeInfoLine`: with `TEAMAI_PROGRESS_STREAMS`='1' in stderr-only mode each line gets the U+001E mark and goes to stderr; when unset it goes to stderr with no mark. | not checked | pending |
| 2 | 1 (component responsibility) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai doctor` (L393); `33_Module_Detail_Root_B.md` doctor entry (L855) | Always present: `ok`, `scope`, `runMode`, `checks`, `memberSettings`. Only in some runs: `packages` (set at doctor.ts:1309) and `notes` (set at doctor.ts:1311). The not-initialized report is a separate shape the KB does not list. | not checked | pending |
| 3 | 1 (component responsibility) | `12_Dashboard_Design.md` Interface, API-01 (L97); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (L91); `38_Module_Detail_Providers_Dashboard_Maintenance.md` `src/dashboard/workspaces.ts` (L963-L975) | The KB says the route returns the workspace list "without config and roots" (`dashboard.ts:531-536`), but it does not name the code that removes those fields, so that part is declined. | not checked | pending |
| 4 | 2 (call relationship) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai remove` (L53-L107) | In a dry run of any mode, `remove()` runs the removal body in `withDefaultBranchPreview` (remove.ts:53-60). The KB does not say which file defines that function. | not checked | pending |
| 5 | 2 (call relationship) | `17_CLI_Behaviour_Sync_and_Setup.md` §`push` (L231, L301); `16_CLI_Command_Reference.md` (L116) | With `--file` or `--path`, the action calls `pushFile` in `src/push-file.ts` (registered at index.ts:247-250, called at index.ts:263 and push-file.ts:47-49). `push()` from `src/push.ts` is not reached; it runs only otherwise (push.ts:1266). | not checked | pending |
| 6 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai bind-project` (L542); `48_Deep_Branches_Round4.md` §4 (L108-L116) | Refused. It prints `teamai bind-project has no --dry-run preview, nothing was run` to stderr and exits 1. The refusal is raised in preAction, so the action and `bindCurrentProject` do not run. Code: `dry-run-guard.ts:119`, `:191-193`; `index.ts:155-159`. | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai remove` (L89, L111); `34_Module_Detail_Root_C.md` remove.ts note (L759) | Accepted by the parser but refused for `remove rules`: it logs `--role and --project apply to teamai remove mcp only.` (remove.ts:38-39) and exits 1. Decided at remove.ts:38-39. | not checked | pending |
| 8 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai bind-project` Output and Writes (L558, L561); `48_Deep_Branches_Round4.md` §3 (L96); `59_Deep_Branches_Round15.md` (L76) | `--skip` writes a `__skipped__` binding (id 0) for the workspace and its worktrees to `~/.teamai/local-agent/config.json`, keyed by workspace path, repository anchor and workspace root. | not checked | pending |
| 9 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md` §`status --all` (L403, L419); `57_Deep_Branches_Round13.md` §2 (L55-L71); `34_Module_Detail_Root_C.md` status.ts (L478) | `status --all` scans each directory under `~/.teamai/projects`. The partition's `anchor` file gives the repository anchor path (`readAnchorFile`). The `projectRoot` in `config.yaml` is only a display fallback. | not checked | pending |
| 10 | 5 (error or failure) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai remove` (L89, L92) and §`teamai env unset` (L244-L246) | The premise does not match: `remove` supports only skills, rules, agents and mcp. Its refusal is `Unsupported resource type: <type>. Supported types: skills, rules, agents, mcp`, exit 1, from remove.ts:24-25. The KB's env command is `teamai env unset FOO`, which exits 0. | not checked | pending |
| 11 | 5 (error or failure) | `18_CLI_Behaviour_Machine_and_Hooks.md` §`teamai bind-project` Exit codes (L553); `48_Deep_Branches_Round4.md` §3 (L96) | Prints nothing on success. It throws `Local agent not initialized. Run teamai init --http first.` before the skip write (local-agent.ts:7693-7697) and exits 1. Path: action index.ts:1575-1580, then `bindCurrentProject` local-agent.ts:7685, then `reportCommandError` index.ts:91-97. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` §Cognitive boundary, Explicitly not covered and Low-confidence (L81-L107); `README.md` Coverage (L90) | Declined. The KB has no `doctor` timing and no 50-skill or five-run medians. Performance and latency are excluded, and runtime behaviour was not verified by running the CLI. | not checked | pending |

## KB gaps

- **Q3:** the KB gives the response wording ("without config and roots") but not the code that strips those fields. `dashboardWorkspaces` (workspaces.ts:63-135) is documented as building the records, with no stripping step listed.
- **Q4:** the KB names `withDefaultBranchPreview` but not the file that defines it. The only file it cites is `src/utils/reports-branch.ts:494`, for the preview checkout directory.
- **Q8:** the KB does not give a file-name pattern for the binding record beyond `~/.teamai/local-agent/config.json`. Its docs also differ: `33_Module_Detail_Root_B.md` says `--skip` writes a binding "for the whole project", and `18_CLI_Behaviour_Machine_and_Hooks.md` says it is keyed by workspace path, anchor and root.
- **Q9:** the KB does not clearly say which file gives the project path. It names the anchor file for the orphan check, but the module-detail text also refers to `config.yaml`. The stale and orphan flags were not traced (`17_CLI_Behaviour_Sync_and_Setup.md` L692).
- **Q10:** the question's command `teamai remove env FOO` is not a documented command. The KB documents `teamai env unset <key>`. The exact printed text for `env` is inferred from the unsupported-type template.
- **Q2:** the KB does not list the keys of the not-initialized `doctor --json` report (doctor.ts:1203).
- **Q12:** no doctor timing data exists anywhere in the KB. The validation machine, the 50-skill setup and the five-run medians are all outside the KB.
- **General:** the KB is pinned to commit `56fabd9e`. Every answer here is unverified against the current source, as the Result column says.

## Code verification (run 101, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `writeInfoLine` in `packages/shared/src/log.ts` writes the marked line to stderr when `TEAMAI_PROGRESS_STREAMS` is `1` in stderr-only mode, and unmarked otherwise. |
| 2 | PARTIAL | The `doctor --json` builder was not verified for the key list. |
| 3 | NOT_IN_KB | Declined; the stripping code was not identified. |
| 4 | PARTIAL | `withDefaultBranchPreview` is defined at `src/utils/reports-branch.ts:433`; the answer did not give the file. |
| 5 | CORRECT | `push-file.ts` path: `isFilePush(options) ? pushFile(...) : push(...)` at `src/index.ts:263`. |
| 6 | CORRECT | `bind-project --dry-run` is in the no-preview map; refusal and exit 1. |
| 7 | CORRECT | `remove rules --role` is refused at `src/remove.ts:38-39`, exit 1. |
| 8 | CORRECT | Binding file `~/.teamai/local-agent/config.json` (`src/local-agent.ts:152`, `CONFIG_FILE`). |
| 9 | CORRECT | The partition's anchor file gives the repository anchor (`writeAnchorFile` / `readAnchorFile`, `src/utils/partition.ts`). |
| 10 | CORRECT | The question's command does not exist; `remove` refuses an unsupported type with exit 1 (`src/remove.ts:24-25`). |
| 11 | CORRECT | `Local agent not initialized. Run \`teamai init --http\` first.` thrown at `src/local-agent.ts:7696`, reported with exit 1 by `reportCommandError` (`src/index.ts:91-97`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 8/12 (Q1, Q5, Q6, Q7, Q8, Q9, Q10, Q11), PARTIAL 2/12 (Q2, Q4), INCORRECT 0/12, NOT_IN_KB 1/12 (Q3), BOUNDARY_OK 1/1.
E2E accuracy = (8 + 1) / 12 = 75.0%.
