# teamai validation questions, run 268

Method: the candidate files were chosen by a fixed seed (`random.seed(268)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 267.

Chosen files: `src/teamai-only-files.ts`, `src/project-agent-root.ts`, `src/read-gates.ts`, `src/hook-dispatch.ts`, `src/builtin-agents.ts`, `src/types.ts`, `src/local-agent.ts`, `src/workspace-children.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `describeUnknownTracking`, and what does it describe? |
| 2 | 1 (component responsibility) | Which module exports `seedInheritedCheckoutRoots`, and what does it seed? |
| 3 | 1 (component responsibility) | Which module exports `readGateVerdict`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `mergeHookOutputs`, and what does it merge? |
| 5 | 2 (call relationships) | Which module calls `builtinAgentsReplacedByTeam`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `readWorkspaceChildren`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `assertHttpEndpoint` accept a plain `http://` endpoint for a remote host? |
| 8 | 4 (where data is stored) | Where does `CURSOR_HOOK_CONTEXT_LIMIT` come from, and what value does it hold? |
| 9 | 4 (where data is stored) | Where does `loadLocalAgentConfig` read the local agent config from? |
| 10 | 5 (error or failure) | What does `mergeHookOutputs` return when a handler reply is not a valid object? |
| 11 | 6 (knowledge boundary) | How long does `teamai pull` take with 20 workspace children? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Cursor applied a hook's additional context to a session? |
