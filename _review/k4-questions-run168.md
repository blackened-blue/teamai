# teamai validation questions, run 168

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/runtime-tools/src/headless.ts`, which function decides whether a headless child leads its own process group, and in which module is the logic that arms the `timeoutMs` and `idleTimeoutMs` timers? |
| 2 | 1 (component responsibility) | `src/exclude.ts` resets a state field after an exclude change, while `saveLocalConfigForScope` in `src/config.ts` writes the list. Does `saveLocalConfigForScope` itself set `lastPullRev`, and which function in `src/exclude.ts` does set it? |
| 3 | 1 (component responsibility) | Two functions check a hook's text against a character limit: `hookLimitProblem` in `src/instruction-targets.ts` and `hookDeliveryProblem` in `src/local-agent.ts`. Which of the two adds the member's team prompts to the measured length, and which call supplies that text? |
| 4 | 2 (call relationships) | When `teamai skill exclude add` saves a project-scope list, `saveLocalConfigForScope` makes one more call into `src/resources/env-loader.ts`. Name that function and the two conditions under which the call happens. |
| 5 | 2 (call relationships) | After `teamai skill exclude add` runs, which state field does the "Already synced" check in `pullForScope` in `src/pull.ts` compare against the current team revision, and what value does the exclude command leave in that field? |
| 6 | 3 (allowed or refused) | You run `teamai skill exclude add some-skill --dry-run` in a project where `some-skill` is not yet excluded. Does the saved exclude list change, and what does the command print? |
| 7 | 3 (allowed or refused) | You run `teamai hooks remove --dry-run`. Does the command remove any hooks? What is its exit status, and what message does it print? |
| 8 | 4 (where data is stored) | On a machine with no teamai environment variables set, where does `teamai skill exclude add` store a user-scope exclude list, and under which key? |
| 9 | 4 (where data is stored) | On a machine with ZCode installed, which file and which JSON path does teamai write its user-scope ZCode hook entries to, and what else does that file hold that teamai must not replace? |
| 10 | 5 (error or failure) | During a user-scope `teamai skill exclude add`, the config write succeeds but the following write of `state.json` throws, for example because the file is read-only. Does the command exit non-zero, and is the list still saved? |
| 11 | 5 (error or failure) | On Windows, a headless tool is a `.cmd` launcher and one of its arguments contains a newline. When `runTool` is called, does it throw or return a result, and does its timeout timer start? |
| 12 | 6 (knowledge boundary) | On a MacBook with 300 skills installed and a warm disk cache, how many milliseconds does `teamai skill exclude list` take from process start to exit? |
