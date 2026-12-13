# teamai validation questions, run 293

Method: the candidate files were chosen with `random.Random(293).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/namespace-resolver.ts`, `src/models-cmd.ts`, `src/codebase.ts`, `src/dry-run-guard.ts`, `src/opencode-version.ts`, `src/pid-monitor.ts`, `src/launch-registry.ts`, `src/codebase-wiki-lint.ts`.

This is the first of two rounds (293 and 294) run after run 292 (66.7%). Runs 292 and 293 are not a pair, because run 292 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `isActiveNamespace`, and what does it decide? |
| 2 | 1 (component responsibility) | Which module exports `resolveRootOverrides`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `gatherRepoContext`, and what does it gather? |
| 4 | 1 (component responsibility) | Which module exports `parseProcessTable`, and what does it parse? |
| 5 | 2 (call relationships) | Which module calls `resolveNamespacedItems`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `executablesOf`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `dryRunRefusal` refuse a command that is listed in `DRY_RUN_PREVIEW`? |
| 8 | 4 (where data is stored) | Where does `LAUNCH_ADAPTERS` keep the adapter for each launch id? |
| 9 | 5 (error or failure) | What does `opencodeMajorVersion` do when the `opencode` binary cannot be run? |
| 10 | 5 (error or failure) | What does `getParentPid` return when a process has no parent it can read? |
| 11 | 6 (knowledge boundary) | How many models can `modelsList` display in under one second for a team of 10,000? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `walkToNonShell` finds the right terminal for a member who runs a tool inside an IDE on Windows? |
