# teamai validation questions, run 132

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Besides saving the updated config to the scope it was loaded from, what second write does `saveScopeSelection` in `src/scope-selection.ts` make, and what does its doc comment say it never does? |
| 2 | 1 (component responsibility) | When `removeRecallAgentAndRule` in `src/recall-toggle.ts` runs, what value does it return, and what does it leave in place for a recall rule file that the team repository tracks? |
| 3 | 1 (component responsibility) | Under which two conditions does `spinner()` in `packages/shared/src/log.ts` return an ora instance that is disabled or silent, and how does each condition change the instance it returns? |
| 4 | 2 (call relationships) | Which function does `log.error` in `packages/shared/src/log.ts` call to print its text, and is that output affected by stderr-only mode when `TEAMAI_PROGRESS_STREAMS=1` is set? |
| 5 | 2 (call relationships) | Which source modules outside tests call `saveScopeSelection`, and how many call sites does the dashboard's distribution module contain? |
| 6 | 3 (allowed or refused) | A member's team repo is an HTTP source, and recall is off for the team. Which block reason does `teamai skill get share` report, and which check in the share gate decides it when both conditions hold? |
| 7 | 3 (allowed or refused) | When `filterHandlersForConfig` in `src/hook-handlers.ts` receives a null local config, does it drop a handler flagged `gitOnly`, and which handler flag does it drop instead? |
| 8 | 4 (where data is stored) | After `teamai recall disable` succeeds, which setting does it write, to which config (the scope's local config or the team repository's config), and under which key? |
| 9 | 4 (where data is stored) | When `teamai tags unsubscribe` removes a user-scope member's last subscribed tag, what value does `subscribedTags` take in the saved config, and which file does the save target? |
| 10 | 5 (error or failure) | A `tags.yaml` in the team repository exists but does not parse. What does `teamai tags remove skills <name> <tag>` do to that file, and what exit code does it set? |
| 11 | 5 (error or failure) | Cursor's merged hook reply is over `CURSOR_HOOK_CONTEXT_LIMIT`, and even without the output of handlers flagged `yieldsToContextLimit` it is still over. Does the dispatcher return the full merged output, or the output without the flagged handlers? |
| 12 | 6 (knowledge boundary) | Across 20 cold runs of teamai on macOS, what is the median wall-clock time in milliseconds that the first `spinner()` call adds to the process? |
