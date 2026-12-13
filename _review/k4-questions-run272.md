# teamai validation questions, run 272

Method: the candidate files were chosen by a fixed seed (`random.seed(272)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 271.

Chosen files: `src/namespace-resolver.ts`, `src/import-mr.ts`, `src/checkout-roles.ts`, `src/script-commands.ts`, `src/opencode-hooks.ts`, `src/import-from-mr.ts`, `src/import-repo.ts`, `src/session-trends.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveNamespacedItems`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `formatMrThreads`, and what does it format? |
| 3 | 1 (component responsibility) | Which module exports `clearCheckoutRole`, and what does it clear? |
| 4 | 1 (component responsibility) | Which module exports `scriptRun`, and what does it run? |
| 5 | 2 (call relationships) | Which module calls `repoSourceOf`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `aggregateDailySessions`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `withCheckoutRole` apply a role to a copy that has no recorded role? |
| 8 | 4 (where data is stored) | Where does `opencodeMcpFile` point? |
| 9 | 4 (where data is stored) | Where does `recordRepoSync` store its record? |
| 10 | 5 (error or failure) | What does `repoSlugForUrl` do when the URL is not a recognised repository URL? |
| 11 | 6 (knowledge boundary) | How long does `teamai import --from-mr` take when the merge request has 500 files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenCode plugin loaded the hook file in a member's session? |
