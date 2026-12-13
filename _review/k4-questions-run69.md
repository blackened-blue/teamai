# teamai validation questions, run 69

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When pull delivers a team rule into one AI tool's rules directory, which module and function decide the bytes written there, and which function in `src/resources/rules.ts` calls it when it builds each copy? |
| 2 | 1 (component responsibility) | A team agent definition is delivered to each AI tool. Which module decides the file extension it is written with, which function in that module does so, and what extension does Codex receive? |
| 3 | 1 (component responsibility) | Which function keeps the CodeBuddy marketplace file `.codebuddy-plugin/marketplace.json` in step with the `skills/` folder, which module holds it, and which two CLI commands call it? |
| 4 | 2 (call relationships) | How does `trustCodexHooks` in `src/codex-trust.ts` find out which hooks Codex has loaded for a project, and under which configuration key does it write the trust state it grants? |
| 5 | 2 (call relationships) | When a session is pushed to the team archive, which function in `src/session-flow/archive.ts` does the teamai-reports write, which function in `src/utils/reports-branch.ts` does it hand the write to, and which function in the branch-worktree module does that one delegate to? |
| 6 | 3 (allowed or refused) | A member runs `teamai update`. The running copy is already the latest version, another registered global install is older, the update policy is `auto`, but `updateOtherInstallations` is not set to `true`. What does the update return, and what does it print? |
| 7 | 3 (allowed or refused) | A workspace follows a pinned team ref. Can `teamai promote-publish` publish a learning there, and which function stops it, with what message, and before or after the sync lock is taken? |
| 8 | 4 (where data is stored) | In a project-scope install, `sharing.docs.localDir` is set to `~/team-docs`. Under which directory does pull write the team docs bundle, and which function computes that path? |
| 9 | 4 (where data is stored) | Where on disk does a member's cached copy of a benchmark suite named `<name>` live when the install is not in self mode, what path segment does self mode add, and which functions compute these paths? |
| 10 | 5 (error or failure case) | When a member's usage report cannot reach `stats/<member>.yaml` on teamai-reports during `teamai score --drain`, does the command exit with failure? Name the function that decides the exit code and the function that prints the failure message. |
| 11 | 5 (error or failure case) | A team-owned instruction file has a teamai managed block with its start marker but no end marker. What does pull do to that file, what message does it give, and which function and module produce that message? |
| 12 | 6 (knowledge boundary) | On a checkout with 50,000 tracked files and 200 cited codebase sources, how many milliseconds does `annotateCodebaseSourceFreshness` take on a warm disk cache on a 2023 laptop? |
