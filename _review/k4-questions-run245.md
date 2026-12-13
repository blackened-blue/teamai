# teamai validation questions, run 245

Method: the candidate files were chosen by a fixed seed (`random.seed(245)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 244.

Chosen files: `src/codex-team-hooks.ts`, `src/git-exclude.ts`, `src/models-cmd.ts`, `src/claude-hook-host.ts`, `src/mcp-resolved-files.ts`, `src/hooks-cmd.ts`, `src/viz.ts`, `src/tags.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `isCodexTeamHookDispatcher`, and what does it check? |
| 2 | 1 (component responsibility) | Which module exports `encodeOwnerSegment`, and what does it encode? |
| 3 | 1 (component responsibility) | Which module exports `modelsSwitch`, and what does it switch? |
| 4 | 1 (component responsibility) | Which module exports `claudeHookUsesPowerShell`, and what does it decide? |
| 5 | 2 (call relationships) | Which module calls `resolveVizRoot`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `tagsSubscribe`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `untrackResolvedMcpFiles` remove a record that teamai never wrote? |
| 8 | 4 (where data is stored) | Where does `gitExcludeFile` point? |
| 9 | 4 (where data is stored) | Where does `MCP_EXCLUDE_START` mark its block? |
| 10 | 5 (error or failure) | What does `hooksRemove` do when the hooks file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai viz` take to render a team with 50,000 learnings? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Copilot hook ran in a member's editor? |
