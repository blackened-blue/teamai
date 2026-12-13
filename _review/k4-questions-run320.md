# teamai validation questions, run 320

Method: the candidate files were chosen with `random.Random(320).sample` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count and the sample were checked by re-running them. The questions were written by a fresh subagent that did not read the knowledge base. It read the chosen source files (the large two, `src/mcp-reconcile.ts` and `src/pull.ts`, through their export listings and the regions around the cited functions).

Chosen files: `src/mcp-reconcile.ts`, `src/package-info.ts`, `src/save-session.ts`, `src/coauthor-reconcile.ts`, `src/mcp-cmd.ts`, `src/pull.ts`, `src/hook-fast-path.ts`, `src/codebase-freshness.ts`.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `packageRoot`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `saveSession`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `reconcileCoAuthorForConfig`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `annotateCodebaseSourceFreshness`, and what does it do? |
| 5 | 2 (call relationships) | Which module calls `mcpInject`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `runHookFastPath`, other than its own file? |
| 7 | 3 (allowed or refused) | Which team MCP servers does `teamMcpRefusal` refuse, and what does it return for a server it lets through? |
| 8 | 4 (where data is stored) | Where is `HTTP_ENDPOINT_ENVS` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `teamDelivery` return when the checkout that its `localConfig` delivers into has no record in state? |
| 10 | 5 (error or failure) | In project scope, what does `coAuthorLocalSettingsFiles` report for a `settings.local.json` whose state record says teamai wrote the strip value (`false`) but whose content is not valid JSON? |
| 11 | 6 (knowledge boundary) | How long does `annotateCodebaseSourceFreshness` take on a wiki with 10,000 source anchors? |
| 12 | 6 (knowledge boundary) | Does `writeCodexAtomic` give the written Codex `config.toml` the same effective file permissions on Windows as on macOS? |
