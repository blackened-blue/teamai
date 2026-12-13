# teamai validation questions, run 246

Method: the candidate files were chosen by a fixed seed (`random.seed(246)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 245.

Chosen files: `src/cache-cmd.ts`, `src/pi-hooks.ts`, `src/installations.ts`, `src/skill-recommend.ts`, `src/import-mr.ts`, `src/checkout-roles.ts`, `src/stats.ts`, `src/mcp-cmd.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `cacheCmd`, and what does it run? |
| 2 | 1 (component responsibility) | Which module exports `resolvePiProjectExtensionsDir`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `registerRunningInstallation`, and what does it register? |
| 4 | 1 (component responsibility) | Which module exports `parseLearningDraft`, and what does it parse? |
| 5 | 2 (call relationships) | Which module calls `withCheckoutRole`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `showStats`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `mcpInject` write an MCP entry into a file that teamai did not create? |
| 8 | 4 (where data is stored) | Where does `installationsPath` point? |
| 9 | 4 (where data is stored) | Where does `PI_HOOK_FILE` point? |
| 10 | 5 (error or failure) | What does `recordCheckoutRole` do when the checkout-roles file is unreadable? |
| 11 | 6 (knowledge boundary) | How long does `teamai stats` take for a team with 2 million usage events? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Pi extension was loaded by the Pi application on a member's machine? |
