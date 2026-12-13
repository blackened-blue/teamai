# teamai validation questions, run 223

Method: the candidate files were chosen by a fixed seed (`random.seed(223)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 222.

Chosen files: `src/hooks.ts`, `src/import-mr.ts`, `src/mcp-cmd.ts`, `src/default-scorers.ts`, `src/instruction-targets.ts`, `src/project-agent-root.ts`, `src/save-session.ts`, `src/opencode-version.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `isCodexTrustGatedTool`, and what does it decide? |
| 2 | 1 (component responsibility) | Which module exports `parseLearningDraft`, and what does it parse? |
| 3 | 1 (component responsibility) | Which module exports `mcpInject`, and what does it write? |
| 4 | 1 (component responsibility) | Which module exports `DefaultScorers`, and what does it hold? |
| 5 | 2 (call relationships) | Which module calls `seedProjectAgentRoot`? |
| 6 | 2 (call relationships) | Which module calls `hookLimitProblem`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `deliversInstructionsByHook` be true for a tool that has no hook support? |
| 8 | 4 (where data is stored) | Where does `saveSession` write the session log? |
| 9 | 4 (where data is stored) | Where does `createProjectToolRoots` create the tool roots? |
| 10 | 5 (error or failure) | What does `opencodeMajorVersion` return when the OpenCode version cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai mcp list` take with 300 MCP servers configured? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an MCP server started by a member's tool actually connects? |
