# teamai validation questions, run 188

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `installGitHook`, `removeGitHook` and `gitHookStatus`, and what does `gitHookStatus` report for a missing hook? |
| 2 | 1 (component responsibility) | Which module exports `COLD_PULL_WORST_CASE_MS` and `POST_PULL_BUDGET_SEC`, and which function uses them? |
| 3 | 1 (component responsibility) | Which module exports `recordCheckoutRole`, `clearCheckoutRole` and `withCheckoutRole`, and where does it keep its record? |
| 4 | 1 (component responsibility) | Which module exports `claimCopilotHookEvent`, and what problem does it solve? |
| 5 | 2 (call relationships) | Which function in `src/codex-project-trust.ts` builds the fix text for an untrusted project, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `holdsMarker`, and which module imports it? |
| 7 | 3 (allowed or refused) | Does `teamai git-hook install` overwrite a git hook file that teamai did not write? |
| 8 | 4 (where data is stored) | Where does `getMachineId` keep the machine ID, and does it create a file when none exists? |
| 9 | 4 (where data is stored) | Which function in `src/projects.ts` writes the projects manifest, and which file does it write? |
| 10 | 5 (error or failure) | What does `loadProjectsManifest` do when the manifest file is not valid? |
| 11 | 6 (knowledge boundary) | How long does `git commit` take with the git hook installed? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Codex refuses a project that is not trusted? |
