# teamai validation questions, run 278

Method: the candidate files were chosen by a fixed seed (`random.seed(278)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 277 (66.7%). Runs 277 and 278 are not a pair. Run 278 starts a new pair candidate only if run 279 is also at or above 80%.

Chosen files: `src/global-options.ts`, `src/opencode-hooks.ts`, `src/git-exclude-delivered.ts`, `src/builtin-agents.ts`, `src/namespaced-entries.ts`, `src/scope-selection.ts`, `src/session-share.ts`, `src/models-cmd.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `GLOBAL_OPTIONS`, and what does it define? |
| 2 | 1 (component responsibility) | Which module exports `resolveOpencodePluginDir`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `deliveredOwnerElsewhere`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `entryFileAbsolutePath`, and what does it return? |
| 5 | 2 (call relationships) | Which module calls `saveScopeSelection`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `shippedAgentRender`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `modelsRemove` remove a model that is the active one? |
| 8 | 4 (where data is stored) | Where does `DELIVERED_FOLDERS_OWNER` record its owner? |
| 9 | 4 (where data is stored) | Where does `SessionShare` keep the shared session it prepares? |
| 10 | 5 (error or failure) | What does `buildPluginSource` do when the hook file cannot be written? |
| 11 | 6 (knowledge boundary) | How long does `teamai models add` take when the provider is slow to answer? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenCode plugin was loaded by a running OpenCode? |
