# teamai validation questions, run 321

Method: the candidate files were chosen with `random.Random(321).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216, and seed 320 reproduces run 320's eight files exactly, which confirms the sample size. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/codex-team-hooks.ts`, `src/folder-markers.ts`, `src/import-from-mr.ts`, `src/import.ts`, `src/instruction-targets.ts`, `src/mcp-git-exclude.ts`, `src/read-gates.ts`, `src/skill-recommend.ts`.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `reconcileCodexDispatchers`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `holdsMarker`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `resolveInstructionTargets`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `getRecommendations`, and what does it do? |
| 5 | 2 (call relationships) | Which module calls `runCodexDispatcher`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `holdsOnlyInstructionBlocks`, other than its own file? |
| 7 | 3 (allowed or refused) | Which inputs does `parseMaxFiles` refuse or allow, and what does it return for an allowed input? |
| 8 | 4 (where data is stored) | Where is `FOLDER_MARKERS` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `dispatchedCodexHooks` return when a project has no record in the index? |
| 10 | 5 (error or failure) | What does `setCodexDispatcherHooks` return when the index lock is still held after its 3-second deadline? |
| 11 | 6 (knowledge boundary) | Does the `claude-mcp-approval` verdict that `readGateVerdict` returns still hold for Claude Code releases newer than 2.1.316? |
| 12 | 6 (knowledge boundary) | How long does `findMcpGitExcludes` take when `dirs` covers 500 checkouts? |
