# teamai validation questions, run 242

Method: the candidate files were chosen by a fixed seed (`random.seed(242)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 241.

Chosen files: `src/hooks.ts`, `src/bin.ts` (no named export; the question asks about the file), `src/opencode-hooks.ts`, `src/post-pull.ts`, `src/roles-cmd.ts`, `src/omp-hooks.ts`, `src/packaged-skill-digests.ts`, `src/skill-health.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `isCodexTrustGatedTool`, and what does it check? |
| 2 | 1 (component responsibility) | What does `src/bin.ts` do when the CLI starts? |
| 3 | 1 (component responsibility) | Which module exports `buildPluginSource`, and what does it build? |
| 4 | 1 (component responsibility) | Which module exports `runDeclaredPostPull`, and what does it run? |
| 5 | 2 (call relationships) | Which module calls `effectiveRoles`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `calculateTeamHealth`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `runPostPull` run a post-pull step that is still within the budget after a cold pull has taken longer than `COLD_PULL_WORST_CASE_MS`? |
| 8 | 4 (where data is stored) | Where does `OMP_HOOK_FILE` point? |
| 9 | 4 (where data is stored) | Where does `opencodeMcpFile` point? |
| 10 | 5 (error or failure) | What does `removeOmpHooks` do when the OMP hook file has no teamai hooks in it? |
| 11 | 6 (knowledge boundary) | How long does `teamai roles set` take on a team with 10,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenCode plugin loaded in a member's running editor? |
