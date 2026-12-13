# teamai validation questions, run 266

Method: the candidate files were chosen by a fixed seed (`random.seed(266)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 265.

Chosen files: `src/claude-hook-host.ts`, `src/projects.ts`, `src/session-share.ts`, `src/session-outcomes.ts`, `src/codebase-extract.ts`, `src/mcp-reconcile.ts`, `src/status.ts`, `src/default-workflows.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `copilotRunsEntries`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `loadProjectsManifest`, and what does it load? |
| 3 | 1 (component responsibility) | Which module exports `SessionShare`, and what does it share? |
| 4 | 1 (component responsibility) | Which module exports `checkoutName`, and what does it name? |
| 5 | 2 (call relationships) | Which module calls `mcpManifestKey`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `extractCodebase`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `teamMcpRefusal` allow a team MCP server that the member's own config overrides? |
| 8 | 4 (where data is stored) | Where does `saveProjectsManifest` write the projects manifest? |
| 9 | 4 (where data is stored) | Where does `DefaultWorkflows` read the workflow files from? |
| 10 | 5 (error or failure) | What does `loadProjectsManifest` do when the projects manifest file does not parse? |
| 11 | 6 (knowledge boundary) | How long does `teamai status` take on a machine with 30 projects? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a shared session was read by a teammate? |
