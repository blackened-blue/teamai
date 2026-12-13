# teamai validation questions, run 145

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/runtime-sandbox/src/deadline.ts`, when the deadline passes before the `work` promise settles, what does `by()` resolve to, and does it cancel or abort `work`? |
| 2 | 1 (component responsibility) | In `packages/runtime-sandbox/src/bounded-tail.ts`, for a stream whose total length is greater than `head + tail`, what does `text()` of `boundedEnds` return? Name the parts it keeps and what sits between them. |
| 3 | 1 (component responsibility) | In `packages/runtime-sandbox/src/warm.ts`, which directories does `removeLeftScratch` delete, and which conditions must all hold before one is deleted? |
| 4 | 2 (call relationships) | In `packages/runtime-sandbox/src/sweep.ts`, which helper bounds the `removeOrphans` work and with what deadline value? When that helper reports a late result, does `sweep` wait for `removeOrphans` to finish? |
| 5 | 2 (call relationships) | When `packages/runtime-tools/src/confined.ts` prepares a confined Claude run, what stdin does it pass, and which argument of which `packages/tool-launch/src/confined-launch.ts` function carries the prompt to Claude? |
| 6 | 3 (allowed or refused) | In `packages/runtime-sandbox/src/sweep.ts`, will sweep destroy a sandbox whose run and attempt ids pass the id format checks but whose attempt already has a place record in the journal? Name the check that decides this. |
| 7 | 3 (allowed or refused) | For a confined profile whose `env` lists only `FOO`, does the list returned by `confinedVariables` in `packages/tool-launch/src/confined-launch.ts` include `ANTHROPIC_API_KEY`? What does the list consist of? |
| 8 | 4 (where data is stored) | In `packages/runtime-sandbox/src/journal.ts`, when `saveExec` records an exec for handle H and op O, which files does it write under the journal root, and in what order? |
| 9 | 4 (where data is stored) | For `journal(root)` in `packages/runtime-sandbox/src/journal.ts`, where does the instances record live, and how is the journal's `owner` label derived from `root`? |
| 10 | 5 (error or failure) | If a place record file `places/<handle>.json` in a journal contains invalid JSON, and sweep examines a sandbox belonging to that handle, what does sweep do with the sandbox? Does the runtime's open fail because of it? |
| 11 | 5 (error or failure) | In `packages/runtime-sandbox/src/sweep.ts`, if one of an attempt's containers fails to destroy while another of its containers destroys successfully, does sweep still call `provider.release` for that attempt's network? What does the warning it prints carry? |
| 12 | 6 (knowledge boundary) | Measured in a real run on a Docker host with 20 orphaned sandboxes left behind by a killed runtime, how many seconds does the sweep take to finish removing them? |
