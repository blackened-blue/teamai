# teamai validation questions, run 176

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In src/autocompact-reconcile.ts, for a team auto-compact threshold of N tokens with no CLAUDE_CODE_AUTO_COMPACT_WINDOW override set, what value does the Claude-family translation write as autoCompactWindow, and for which values of N does it decline to write one? |
| 2 | 1 (component responsibility) | When saveApiKey in src/api-key.ts runs against a key file that already exists with mode 0644, what mode does the file have afterward, and what does the function do to make that happen? |
| 3 | 1 (component responsibility) | In src/agent-version.ts, which version detector does getAgentVersion use for the agent types 'workbuddy' and 'codebuddy-ide', and what does it return for 'codex' and why? |
| 4 | 2 (call relationships) | When reconcileAutoCompactLocked in src/autocompact-reconcile.ts runs, which functions does it call, in what order, and under what condition does it call saveAutoCompactRecord? |
| 5 | 2 (call relationships) | On the first call to getAgentVersion('claude') in src/agent-version.ts, which function receives the detector and the probe, and is the result written to VERSION_CACHE when that call throws? |
| 6 | 3 (allowed or refused) | A team sets an auto-compact threshold of 150000 tokens. A member's Codex config file already holds model_auto_compact_token_limit = 80000, which teamai never wrote, and no record exists for that file. Does reconcile overwrite the line, and what change entry does it report? |
| 7 | 3 (allowed or refused) | teamai has written autoCompactWindow into a Claude settings.json under the team threshold. The member then runs teamai pull with CLAUDE_CODE_AUTO_COMPACT_WINDOW set in that process environment. Does teamai keep its autoCompactWindow in settings.json, and what change entry does reconcile record for it? |
| 8 | 4 (where data is stored) | Where does teamai keep the record of the auto-compact value it last wrote to each config file, is that record scoped to a project or to a machine, and what is each record entry keyed by? |
| 9 | 4 (where data is stored) | Where does saveApiKey in src/api-key.ts save the API key, and which home directory does that path resolve against? |
| 10 | 5 (error or failure) | With no ~/.teamai/apikey file, a shell sets TEAMAI_API_TOKEN to three spaces and TEAMAI_API_KEY to a real key. What does resolveApiKey return, and does it read TEAMAI_API_KEY in that case? |
| 11 | 5 (error or failure) | A member's DeepSeek harness cordis.patch.yml contains invalid YAML. During reconcile, what happens to that file, which change entry is produced, and does the file's entry in the auto-compact record change? |
| 12 | 6 (knowledge boundary) | The comment in src/autocompact-reconcile.ts says Claude Code compacts at a fixed offset below autoCompactWindow. In a live Claude Code session started with autoCompactWindow set to 300000, after how many tokens of context does auto-compaction actually fire, and how would you measure that? |
