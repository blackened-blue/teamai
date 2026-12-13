# K4 E2E validation, run 112

Scope: answers to `_review/k4-questions-run112.md` from the knowledge base alone. Routing started at `README.md`. Sections were located by text search inside the knowledge base documents. No file under the teamai-cli source repository was read. Code verification is left as "not checked" for every row.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (leave as 'not checked') | Result (leave as 'pending') |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md §6 (Dry-run preview allowlist); 13_CLI_Core_Design.md CF-01 | Answered: the list is `DRY_RUN_PREVIEW` in src/dry-run-guard.ts:14-105; the guard builds the key as the full command path from the command's parents (dry-run-guard.ts:199-201) and looks it up at :219, and a path not in the list is refused. | not checked | pending |
| 2 | 1 (component responsibility) | 13_CLI_Core_Design.md IF-01, BR-05, CF-02 and preAction section; 01_Shared_Utilities_Design.md (log.ts, `setVerbose`) | Answered: `-v, --verbose` is defined in src/global-options.ts:6-9; the root preAction hook (src/index.ts:133-206) calls `setVerbose(true)` at src/index.ts:151. | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md (tool-codex, src/definitions.ts:15); 40_Module_Detail_Scorers_Resources_Utils.md (src/resources/rules.ts, `inlineRulesLabelOf` :1802-1806); 04_Tool_Adapters_Design.md (ToolDescriptor, `rules` channel) | Partial: Codex keeps user rules inline in `~/.codex/AGENTS.md` (definitions.ts:15), and the helper for the inline-rules label is `inlineRulesLabelOf` (rules.ts:1802-1806), but the exact descriptor field name is not recorded and the link to doctor output was not traced. | not checked | pending |
| 4 | 2 (call relationships) | 13_CLI_Core_Design.md CF-01 and Environment section | Partial: `--dry-run` sets `TEAMAI_DRY_RUN=1` for child processes at src/index.ts:2720; the function that reads it to decide whether the running-installation record is written is not in the knowledge base. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md §7.1; 72_Deep_Branches_Round28.md §2c; 16_CLI_Command_Reference.md (`skill list` row) | Answered: `skill list --json` runs `skillList` (src/skill-cmd.ts:172-175), which prints `{ skills: catalog }` and returns before any team listing, so `list` in status.ts does not run on that path; without `--json` the team listing runs only when a team is configured. The two documents disagree on print order (see KB gaps). | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md §6; 17_CLI_Behaviour_Sync_and_Setup.md §1.4 and table row for `--dry-run` | Answered: refused. `init` is in `NO_DRY_RUN_PREVIEW` (dry-run-guard.ts:114), so the process exits 1 before init runs, with the text `teamai init has no --dry-run preview, nothing was run`. | not checked | pending |
| 7 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md §6; 73_Deep_Branches_Round29.md §2; 33_Module_Detail_Root_B.md (hooks remove, dry-run refusal) | Answered: refused. `hooks remove` is not in `DRY_RUN_PREVIEW`, so the process exits 1 with `teamai hooks remove has no --dry-run preview, nothing was run`; the reason map is `NO_DRY_RUN_PREVIEW` (dry-run-guard.ts:112-189, with the hooks remove entry at :112-120), and the printed message does not include the reason. | not checked | pending |
| 8 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md (debug-log.ts :24-42); 01_Shared_Utilities_Design.md (Flow 3, home resolution) | Answered: `log.debug` appends to `<getUserHome()>/.teamai/debug.log`, and `getUserHome()` returns the install home once `useInstallHome()` sets it, so the file is `/work/clone-home/.teamai/debug.log`; the path is cached at the first write. | not checked | pending |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`migrateSelfModeGitignoreContent`, init.ts:1369-1422); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (`.gitignore` self-heal row) | Partial: the knowledge base says the migration drops a bare `env` line and adds other ignore entries, and it does not list `env/` among them, so it does not establish that `.teamai/.gitignore` ignores `.teamai/env/`; the code's reason is not recorded. | not checked | pending |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (git-hook.ts:465-477, failure record); 10_Hooks_Design.md (git hook runs silent) | Partial: the failure record is `getDataHome(config)/git-hook-failure.json` (git-hook.ts:465-466); `recordGitHookFailure` logs a write error instead of throwing (git-hook.ts:474-477); the console output and log level of that message are not recorded. | not checked | pending |
| 11 | 5 (error or failure) | 34_Module_Detail_Root_C.md (roles.ts:145-162; resource-namespaces.ts:201-217); 64_Deep_Branches_Round20.md §1 (`roleDeclaration`, `unreadable`) | Partial: per the knowledge base an unparseable `manifest/roles.yaml` throws `Invalid roles manifest YAML` (roles.ts:162) and resource-namespaces.ts rethrows every error except a missing file, so no fallback role set is recorded; the roles the member holds and any warning file name are not covered. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (performance, load and latency figures) | Declined: the knowledge base holds no performance or latency figures; benchmarks are described, not measured, so there is no median wall-clock time for `teamai status` on a 200-skill repo. | not checked | pending |

## KB gaps

- **Q3:** the Codex descriptor field name for inline user rules is not recorded (only "User rules are inline in AGENTS.md"); whether `doctor` prints `inlineRulesLabelOf` was not traced.
- **Q4:** the reader of `TEAMAI_DRY_RUN` and the rule that decides whether the running-installation record is written are not documented; only the setter (src/index.ts:2720) is.
- **Q5, print order:** 17_CLI_Behaviour_Sync_and_Setup.md §7.1 places the built-in heading before the team listing and calls `list('skills', { source: 'all' })`; 72_Deep_Branches_Round28.md §2c says the team part prints first and calls `list('skills')`. The body of `list` in status.ts is not read in either document.
- **Q8, Data Model:** 01_Shared_Utilities_Design.md §Data Model shows `~/.teamai/debug.log` without the install-home override that 41_Module_Detail_Packages_Core.md records.
- **Q9:** no reason is recorded for dropping the bare `env` line, and the full content of the self-mode `.teamai/.gitignore` written at init (init.ts:1861) is not documented.
- **Q10:** the console output and log level for a failed write of the git-hook failure record are not recorded.
- **Q11:** no warning text or file name is recorded for an unparseable `roles.yaml` during resource delivery; multi-role assignments in `manifest/members.yaml` are not described.
- **Routing:** the README routing table has no row for the git-hook failure record, the self-mode `.gitignore` migration, or the roles manifest read during delivery; those answers were found by text search inside the knowledge base.
- **Declared boundary (not a gap):** Q12 falls under the README's "Explicitly not covered" performance area.

## Code verification (run 112, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `DRY_RUN_PREVIEW` starts at `src/dry-run-guard.ts:14`; the lookup is at `:219`. |
| 2 | CORRECT | `setVerbose(true)` runs at `src/index.ts:151` under `opts.verbose`. |
| 3 | PARTIAL | `inlineRulesLabelOf` and the Codex inline-rules path were named. The descriptor field name and the doctor link were not given. |
| 4 | PARTIAL | `TEAMAI_DRY_RUN = '1'` is set at `src/index.ts:2720`. The reader was declined. |
| 5 | CORRECT | `skill list --json` prints `{ skills: catalog }` and returns before any team listing (`src/skill-cmd.ts:172-175`). |
| 6 | CORRECT | `init` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:114`), and the message template is `teamai ${command} has no --dry-run preview, nothing was run` (`:193`). |
| 7 | CORRECT | `hooks remove` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:120`). The printed message has no reason, as the answer said. |
| 8 | PARTIAL | `debug.log` under `~/.teamai` is right (`packages/shared/src/debug-log.ts:9`). The install-home override that sends it to `/work/clone-home` was not verified. |
| 9 | NOT_IN_KB | Declined. The `env/` entry and its reason were not in the KB. |
| 10 | PARTIAL | The failure file `getDataHome(config)/git-hook-failure.json` (`src/git-hook.ts:465-466`) and the logged write error, not a throw (`:474-477`), are right. The console output was not recorded. |
| 11 | NOT_IN_KB | Declined. The roles parse errors (`src/roles.ts:80`, `:86`) exist, but the KB did not name the warning or the file. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 5/12 (Q1, Q2, Q5, Q6, Q7), PARTIAL 4/12 (Q3, Q4, Q8, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q9, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (5 + 1) / 12 = 50.0%.
