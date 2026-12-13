# teamai validation questions, run 267

Method: the candidate files were chosen by a fixed seed (`random.seed(267)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 266.

Chosen files: `src/digest-failures.ts`, `src/api-key.ts`, `src/mcp-git-exclude.ts`, `src/import-from-mr.ts`, `src/codebase-freshness.ts`, `src/agent-version.ts`, `src/push-namespaces.ts`, `src/models-cmd.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `DigestFailures`, and what does it collect? |
| 2 | 1 (component responsibility) | Which module exports `resolveApiKey`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `findMcpGitExcludes`, and what does it find? |
| 4 | 1 (component responsibility) | Which module exports `annotateCodebaseSourceFreshness`, and what does it annotate? |
| 5 | 2 (call relationships) | Which module calls `ensureExcludedFromGit`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `getAgentVersion`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isPlaceableType` accept a type that is not in `PLACEABLE_TYPES`? |
| 8 | 4 (where data is stored) | Where does `getApiKeyPath` point? |
| 9 | 4 (where data is stored) | Where does `modelsAdd` store the model it adds? |
| 10 | 5 (error or failure) | What does `resolveApiKey` do when no API key file exists? |
| 11 | 6 (knowledge boundary) | How long does `teamai models list` take with 50 models configured? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an imported merge request's learning was accepted by a reviewer? |
